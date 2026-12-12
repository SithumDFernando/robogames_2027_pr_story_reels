#!/usr/bin/env python3
"""Composite The Uncharted Path from its original plates at 30 fps."""

import argparse
from functools import lru_cache
import json
import math
from pathlib import Path
import subprocess

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
VERSION = "r03-motion-v1"
LIBRARY = ROOT / "keyframes" / VERSION
OUT = ROOT / "out" / VERSION
WIDTH, HEIGHT = 1080, 1920
FPS = 30
GOLD = (255, 183, 69)
CREAM = (255, 235, 166)
CYAN = (67, 220, 239)

cv2.setNumThreads(1)


def px(point):
    return tuple(round(2 * coordinate) for coordinate in point)


def ease(start, end, time):
    phase = min(1, max(0, (time - start) / (end - start)))
    return phase * phase * (3 - 2 * phase)


def pulse(time, center, width):
    return math.exp(-0.5 * ((time - center) / width) ** 2)


def blink(time, center):
    return 0.86 * pulse(time, center, 0.075)


def contour(shape, points):
    mask = np.zeros(shape[:2], np.uint8)
    cv2.fillPoly(mask, [np.array([px(point) for point in points])], 255)
    return mask


class Layer:
    """A cropped cutout and a local clean backing for small independent moves."""

    def __init__(self, source, boundary, padding=28, feather=1.3, backing=None):
        x, y, w, h = cv2.boundingRect(np.array([px(point) for point in boundary]))
        self.x, self.y = max(0, x - padding), max(0, y - padding)
        self.box = np.s_[self.y:min(HEIGHT, y + h + padding), self.x:min(WIDTH, x + w + padding)]
        self.pixels = source[self.box].copy()
        raw = contour(source.shape, boundary)[self.box].copy()
        self.alpha = cv2.GaussianBlur(raw, (0, 0), feather)
        if backing is None:
            # Reconstruct the exposed edge at the old silhouette. The
            # unchanged interior stays under the moving opaque layer.
            edge = cv2.dilate(raw, np.ones((7, 7), np.uint8))
            edge -= cv2.erode(raw, np.ones((49, 49), np.uint8))
            self.back = cv2.inpaint(self.pixels, edge, 5, cv2.INPAINT_TELEA)
        else:
            self.back = backing[self.box].copy()

    def apply(self, image, pivot, turn=0, dx=0, dy=0, scale=1, back_alpha=1):
        if turn == dx == dy == 0 and scale == 1:
            image[self.box] = self.pixels
            return
        center = (2 * pivot[0] - self.x, 2 * pivot[1] - self.y)
        affine = cv2.getRotationMatrix2D(center, turn, scale)
        affine[:, 2] += (2 * dx, 2 * dy)
        size = self.pixels.shape[1::-1]
        alpha = cv2.warpAffine(self.alpha, affine, size).astype(np.float32)[..., None] / 255
        moved = cv2.warpAffine(self.pixels, affine, size, borderMode=cv2.BORDER_REPLICATE)
        back = self.back if back_alpha == 1 else cv2.addWeighted(
            self.back, back_alpha, self.pixels, 1 - back_alpha, 0
        )
        image[self.box] = moved * alpha + back * (1 - alpha)


class Visor:
    """Move only the cyan emissive pixels, leaving the painted glass intact."""

    def __init__(self, source, eyes):
        self.eyes = []
        for x, y, rx, ry in eyes:
            bounds = np.s_[2*(y-ry-8):2*(y+ry+8), 2*(x-rx-12):2*(x+rx+12)]
            crop = source[bounds].copy()
            red, green, blue = np.moveaxis(crop.astype(np.float32), 2, 0)
            ellipse = np.zeros(red.shape, np.uint8)
            center = px((rx + 12, ry + 8))
            cv2.ellipse(ellipse, center, px((rx, ry)), 0, 0, 360, 1, -1)
            emissive = ((green - red > 45) & (blue - red > 48) & (green > 83) & (ellipse > 0))
            mask = cv2.dilate(emissive.astype(np.uint8) * 255, np.ones((9, 9), np.uint8))
            clean = cv2.inpaint(crop, mask, 6, cv2.INPAINT_NS)
            light = cv2.subtract(crop, clean)
            self.eyes.append((bounds, center, clean, light))

    def apply(self, image, dx=0, dy=0, open_y=1, gain=1, turn=0):
        for bounds, center, clean, light in self.eyes:
            affine = cv2.getRotationMatrix2D(center, turn, 1)
            affine[1, :2] *= open_y
            affine[1, 2] = center[1] * (1 - open_y) + affine[1, 2] * open_y
            affine[:, 2] += (2 * dx, 2 * dy)
            result = cv2.warpAffine(light, affine, light.shape[1::-1])
            image[bounds] = cv2.add(clean, cv2.convertScaleAbs(result, alpha=gain))


def with_visor(image, visor, helmet, pose, eye):
    # Cache the previous modified source when the visor and head settle.
    if getattr(helmet, "eye_pose", None) != eye:
        visor.apply(helmet.source, *eye)
        helmet.pixels = helmet.source[helmet.box].copy()
        helmet.eye_pose = eye
    helmet.apply(image, *pose)


def head(source, outline):
    layer = Layer(source, outline, padding=35)
    layer.source = source.copy()
    return layer


class PaintedLight:
    """Control a light already painted into the plate without moving its set."""

    def __init__(self, source, region, warm=True, threshold=15, remove_core=None):
        x, y, w, h = cv2.boundingRect(np.array([px(point) for point in region]))
        self.box = np.s_[y:y+h, x:x+w]
        self.paint = source[self.box].copy()
        red, green, blue = np.moveaxis(self.paint.astype(np.float32), 2, 0)
        chroma = red - blue if warm else np.minimum(green, blue) - red
        opacity = np.clip((chroma - threshold) / 75, 0, 1)
        area = contour(source.shape, region)[self.box]
        edge = cv2.GaussianBlur(cv2.erode(area, np.ones((9, 9), np.uint8)), (0, 0), 3) / 255
        strength = opacity * edge
        if warm:
            # Pull the amber bloom down into surrounding blue-green values.
            excess = np.maximum(0, red - blue)
            correction = np.stack((0.96 * excess, 0.50 * excess, -0.09 * excess), axis=2)
        else:
            excess = np.maximum(0, np.minimum(blue, green) - red)
            correction = np.stack((0.07 * excess, 0.88 * excess, 0.85 * excess), axis=2)
        self.clean = np.clip(self.paint - correction * strength[..., None], 0, 255).astype(np.uint8)
        if remove_core:
            core = np.zeros_like(area)
            for cx, cy, rx, ry in remove_core:
                cv2.ellipse(core, (2*cx-x, 2*cy-y), px((rx, ry)), 0, 0, 360, 255, -1)
            repaired = cv2.inpaint(self.clean, core, 5, cv2.INPAINT_TELEA)
            self.clean = repaired

    def apply(self, image, level):
        image[self.box] = cv2.addWeighted(self.clean, 1 - level, self.paint, level, 0)


def glow(image, center, radius, color, intensity, vertical=None):
    if intensity <= 0.002:
        return
    x, y = px(center)
    rx = max(1, 2 * radius)
    ry = max(1, 2 * (vertical if vertical is not None else radius))
    x0, x1 = max(0, int(x-3*rx)), min(WIDTH, int(x+3*rx+1))
    y0, y1 = max(0, int(y-3*ry)), min(HEIGHT, int(y+3*ry+1))
    if x1 <= x0 or y1 <= y0:
        return
    gx = np.exp(-0.5 * ((np.arange(x0, x1) - x) / rx) ** 2)
    gy = np.exp(-0.5 * ((np.arange(y0, y1) - y) / ry) ** 2)
    light = (gy[:, None] * gx * intensity * np.array(color)[:, None, None]).transpose(1, 2, 0)
    region = image[y0:y1, x0:x1]
    region[:] = np.minimum(255, region + light)


def luminous_lines(image, paths, color, intensity=1, width=1.1, blur=3):
    if not paths or intensity <= 0.002:
        return
    points = np.array([px(point) for line in paths for point in line], dtype=np.int32)
    x, y, w, h = cv2.boundingRect(points)
    margin = math.ceil(blur * 8)
    x0, y0 = max(0, x - margin), max(0, y - margin)
    x1, y1 = min(WIDTH, x + w + margin), min(HEIGHT, y + h + margin)
    if x1 <= x0 or y1 <= y0:
        return
    mask = np.zeros((y1-y0, x1-x0), np.uint8)
    for line in paths:
        points = np.array([px(point) for point in line], np.int32) - (x0, y0)
        cv2.polylines(mask, [points.astype(np.int32)], False, 255, max(1, round(width*2)), cv2.LINE_AA)
    halo = cv2.GaussianBlur(mask, (0, 0), blur * 2)
    light = np.array(color) * intensity / 255
    image[y0:y1, x0:x1] = np.minimum(
        255, image[y0:y1, x0:x1] + (mask * 0.61 + halo * 1.1)[..., None] * light
    )


def arc(center, rx, ry, start, end):
    cx, cy = center
    return [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in np.linspace(start, end, 33)]


def carrier(image, x, y, level, travel=0):
    """The Reel 02 reply motif: one warm carrier and three trailing fronts."""
    glow(image, (x, y), 13, GOLD, level * 0.45, 10)
    glow(image, (x, y), 4, CREAM, level * 1.25)
    for i in range(3):
        depth = 11 + i * 12
        center = (x - travel * depth, y + depth)
        front = arc(center, 36 + 20*i, 8 + 3*i, 0.10, math.pi - 0.10)
        luminous_lines(image, [front], GOLD, level * (1.05 - 0.17*i), 1.55)


def plate(shot):
    return np.array(Image.open(ROOT / "keyframes" / f"R03-{shot}_v001.png").convert("RGB"))


def reply_insert(source):
    light = PaintedLight(source, [(169, 483), (440, 484), (438, 583), (391, 613), (259, 626),
                                 (191, 601), (166, 576), (169, 536)], threshold=3)
    region = light.paint.astype(np.int16)
    red, _, blue = np.moveaxis(region, 2, 0)
    chroma = red - blue
    # Remove the painted flare cores as well as their color. Dimmed but
    # intact cores would give the reply three visible fronts before arrival.
    yy, xx = np.indices(chroma.shape)
    x, y = xx/2 + 166, yy/2 + 483
    reply_area = ((x-299)/139)**2 + ((y-556)/69)**2 < 1
    warm_core = reply_area & (chroma > 62) & (red > 118)
    mask = cv2.dilate(warm_core.astype(np.uint8)*255, np.ones((13, 15), np.uint8))
    light.clean = cv2.inpaint(light.clean, mask, 8, cv2.INPAINT_TELEA)
    visor_glint = PaintedLight(source, [(237, 196), (365, 188), (405, 223), (328, 266), (242, 254)])
    rim = PaintedLight(source, [(237, 369), (353, 383), (426, 439), (400, 460), (236, 410)])
    near_rim = PaintedLight(source, [(292, 697), (424, 681), (411, 738), (273, 773)])
    eye = Visor(source, [(288, 158, 26, 31), (385, 128, 26, 32)])

    def frame(t):
        image = source.copy()
        arrive = ease(0.39, 1.10, t)
        flare = pulse(t, 1.14, 0.13)
        strength = (1.04 + 0.16 * math.cos(6.2*t)) * ease(0.45, 0.63, t) + 0.39*flare
        light.apply(image, 0)
        for paint in (visor_glint, rim, near_rim):
            paint.apply(image, arrive * (0.72 + 0.20*flare))
        eye.apply(image, dx=-2*(1-arrive), dy=4*(1-arrive), open_y=0.84+0.23*arrive)
        carrier(image, 301 + (1-arrive)*125, 527 - (1-arrive)*50, strength, 1-arrive)
        return image

    return frame


def relief(source):
    helmet = head(source, [(156,295),(162,265),(182,223),(215,198),(265,187),(301,184),(344,199),
                           (372,224),(379,247),(402,251),(422,288),(425,328),(416,357),(392,380),
                           (365,390),(312,411),(269,430),(229,422),(202,401),(178,363)])
    eyes = Visor(source, [(228, 320, 20, 24), (298, 299, 24, 28)])
    reply = PaintedLight(source, [(133,632),(302,630),(313,680),(282,727),(143,724)])

    def frame(t):
        image = source.copy()
        lift = ease(0.20, 1.34, t)
        settle = ease(1.70, 2.60, t)
        look = ease(3.16, 3.84, t)
        reply.apply(image, 0.84 + 0.13*math.cos(4.1*t))
        with_visor(image, eyes, helmet, ((280, 412), -2.6 + 6.6*lift - 1.6*settle - 2.9*look,
                                       3*look, 5*(1-lift)-2*look, 1),
                   (-3 + 9*lift + 3*look, 6-11*lift, (0.74+0.27*lift-0.16*settle)*(1-blink(t, 2.33)),
                    0.91 + 0.17*lift, 0))
        return image

    return frame


def aurora_layer(source, wide=False):
    if wide:
        ribbon = [(176,299),(219,284),(252,266),(294,257),(345,257),(392,272),(437,286),(478,290),(519,284),
                  (537,310),(465,325),(407,316),(348,291),(304,286),(257,292),(215,315)]
        ridge = [(187,303),(227,285),(268,273),(304,269),(344,270),(381,281),(428,298),(467,304),(510,297)]
    else:
        ribbon = [(142,262),(174,246),(203,239),(228,245),(259,258),(285,262),(328,248),
                  (345,271),(291,286),(250,282),(212,270),(181,268),(153,277)]
        ridge = [(155,264),(186,254),(208,251),(226,254),(252,263),(278,270),(304,267),(333,260)]
    paint = PaintedLight(source, ribbon, threshold=6)

    def apply(image, t, level):
        paint.apply(image, level)
        filament = [(x, y - 4 + 2.6*math.sin(x/35 - t*2.0)) for x, y in ridge]
        luminous_lines(image, [filament], GOLD, 0.28*level*(0.88+0.12*math.sin(t*2.1)), width=0.75, blur=3)

    return apply


def window(source):
    aurora = aurora_layer(source)
    reply = PaintedLight(source, [(38,709),(117,704),(148,739),(148,772),(56,773),(30,755)])
    helmet = head(source, [(288,367),(295,336),(307,310),(336,296),(371,291),(409,295),(442,307),
                           (455,330),(457,364),(467,377),(463,407),(438,434),(413,448),(356,449),
                           (329,440),(306,425),(288,406)])

    def frame(t):
        image = source.copy()
        lift = ease(0.16, 1.16, t)
        return_to_console = ease(3.40, 3.99, t)
        aurora(image, t, 0.08 + 0.91*ease(0.80, 2.99, t))
        reply.apply(image, 0.90 - 0.56*ease(0.2, 2.5, t))
        helmet.apply(image, (376, 438), -2.7 + 5.0*lift - 2.5*return_to_console,
                     -1 - 3*lift + 4*return_to_console, 2 - 4*lift + 3*return_to_console)
        return image

    return frame


def horizon(source):
    aurora = aurora_layer(source, wide=True)

    def frame(t):
        image = source.copy()
        aurora(image, t, 0.90 + 0.14*math.sin(1.8*t))
        glow(image, (305+38*math.sin(t*0.9), 270), 43, GOLD, 0.07, 13)
        return image

    return frame


@lru_cache(maxsize=None)
def hud(lines):
    """Small status graphics, separate from the dialogue cues."""
    tile = Image.new("RGBA", (824, 73 + 43*len(lines)))
    draw = ImageDraw.Draw(tile)
    draw.rounded_rectangle((0, 0, tile.width-1, tile.height-1), radius=16,
                           fill=(4, 20, 28, 225), outline=(73, 164, 177, 122), width=2)
    draw.line((26, 30, 64, 30), width=3, fill=(240, 181, 86, 240))
    font = ImageFont.truetype("DejaVuSansMono.ttf", 34)
    for line_number, line in enumerate(lines):
        draw.text((26, 47 + line_number*43), line, fill=(217, 242, 240, 255), font=font)
    return np.array(tile)


def status(image, lines, t, y=177):
    level = ease(0, 0.31, t)
    if level <= 0:
        return
    tile = hud(tuple(lines))
    x, y = px((52, y + 6*(1-level)))
    height, width = tile.shape[:2]
    region = image[y:y+height, x:x+width]
    alpha = tile[..., 3, None] * (level / 255)
    region[:] = region*(1-alpha) + tile[..., :3]*alpha


def scan(source):
    marker = PaintedLight(source, [(163,613),(249,619),(263,683),(204,690),(154,666)],
                          remove_core=[(208,657,5,6)])
    fingers = Layer(source, [(79,551),(81,538),(95,525),(113,517),(143,506),(152,521),
                             (138,533),(126,555),(105,571),(88,566)], padding=34)
    visor = Visor(source, [(284, 330, 17, 17), (334, 313, 16, 17)])

    def frame(t):
        image = source.copy()
        reach = ease(0.28, 1.07, t)
        retract = ease(1.49, 2.13, t)
        amount = reach - retract
        fingers.apply(image, (140, 518), 8*amount, 4*amount, 5*amount)
        visor.apply(image, dx=-3*reach, dy=3*reach-3*ease(3.85,4.66,t),
                    open_y=0.92*(1-blink(t, 3.39)))
        show = ease(2.03, 2.79, t)
        marker.apply(image, show*(0.88+0.13*math.sin(6*t)))
        for delay in (0, 0.21):
            pass_time = (t - 1.10 - delay) / 1.48
            if 0 < pass_time < 1:
                x = 38+214*pass_time
                y = 632 + 20*math.sin(pass_time*math.pi)
                light = 0.9*math.sin(pass_time*math.pi)
                luminous_lines(image, [arc((x, y), 42, 23, 0.16, 2.9)], CYAN, light, 1.25)
        glow(image, (112, 568), 9, CYAN, 0.65*pulse(t, 1.10, 0.16), 5)
        glow(image, (208, 657), 13, GOLD, show*(0.15+0.22*pulse(t, 2.76, 0.22)), 8)
        status(image, ["ENERGY SIGNATURE DETECTED"], t - 2.64, 105)
        return image

    return frame


def resolve(source):
    helmet = head(source, [(136,317),(146,274),(166,246),(198,222),(240,211),(287,210),(333,218),
                           (358,241),(371,273),(379,319),(380,353),(362,375),(332,388),(277,410),
                           (221,413),(193,400),(177,380),(146,374)])
    visor = Visor(source, [(253, 313, 21, 16), (313, 290, 18, 16)])

    def frame(t):
        image = source.copy()
        look = ease(0.25, 1.28, t)
        nod = ease(1.63, 2.05, t) - ease(2.08, 2.61, t)
        with_visor(image, visor, helmet, ((273, 402), -2 + 4.4*look - 4.2*nod, -3*look, 5*nod, 1),
                   (-8*look, 5-9*look+4*nod, (0.78+0.14*look)*(1-blink(t, 1.68)), 0.95, 0))
        return image

    return frame


def dashed_route_cleanup(source, segments):
    """Suppress just the white dashes that falsely connect to the beacon."""
    selection = np.zeros(source.shape[:2], np.uint8)
    for path in segments:
        cv2.polylines(selection, [np.array([px(point) for point in path])], False, 255, 20)
    x, y, w, h = cv2.boundingRect(selection)
    region = np.s_[y-12:y+h+12, x-12:x+w+12]
    pixels = source[region]
    red, green, blue = np.moveaxis(pixels, 2, 0)
    marks = (selection[region] > 0) & (blue > 85) & (green > 96) & (red > 38)
    mask = cv2.dilate(marks.astype(np.uint8)*255, np.ones((11, 11), np.uint8))
    source[region] = cv2.inpaint(pixels, mask, 5, cv2.INPAINT_TELEA)


def mission(source):
    dashed_route_cleanup(source, [[(282,590),(302,575),(322,567),(344,562),(367,551),(376,550)],
                                  [(339,603),(357,594),(371,584),(384,568),(390,552)]])
    route = [(143,620),(167,626),(183,627),(202,610),(223,596),(241,595),(253,592),(271,592)]

    def frame(t):
        image = source.copy()
        route_time = ease(0.36, 2.17, t)
        last = 1 + int(route_time*(len(route)-1))
        progress = route[:last]
        if last < len(route):
            fraction = route_time*(len(route)-1) % 1
            progress = progress + [tuple(a + (b-a)*fraction for a, b in zip(route[last-1], route[last]))]
        luminous_lines(image, [progress], CYAN, 0.67*ease(0.36,0.47,t), 1.45)
        glow(image, progress[-1], 9, CYAN, 0.7*route_time, 5)
        glow(image, (388, 542), 17, GOLD, 0.20+0.17*pulse(t, 2.62, 0.37), 9)
        status(image, ["DESTINATION: UNKNOWN", "OBJECTIVE: LOCATE THE GATEWAY"], t-2.03, 100)
        return image

    return frame


def accept(source):
    dashed_route_cleanup(source, [[(194,840),(218,824),(241,811),(265,802),(282,795),(299,787)],
                                  [(260,858),(288,844),(312,827),(324,809),(329,790)]])
    helmet = head(source, [(181,391),(189,347),(209,303),(237,264),(273,241),(318,226),(354,224),
                           (404,235),(437,253),(462,283),(480,321),(485,366),(475,412),(452,445),
                           (414,468),(370,488),(345,510),(312,519),(266,492),(233,468),(205,439)])

    def frame(t):
        image = source.copy()
        nod = ease(0.20, 0.62, t) - ease(0.72, 1.33, t)
        ready = ease(1.28, 2.43, t)
        helmet.apply(image, (340, 491), 1.7 - 5.3*nod + 1.0*ready, -1.8*nod, 8*nod-1.7*ready)
        glow(image, (320, 774), 16, GOLD, 0.14 + 0.15*pulse(t, 1.10, 0.29), 10)
        status(image, ["DESTINATION: UNKNOWN", "OBJECTIVE: LOCATE THE GATEWAY"], 1, 100)
        return image

    return frame


def wheel(source):
    box = np.s_[340:1318, 429:1015]
    crop = source[box].copy()
    # The sidewall and floor stay locked. Rotate the elliptical hub in
    # its own plane, with the projected axle as the transform origin.
    center = (343, 500)
    mask = np.zeros(crop.shape[:2], np.uint8)
    cv2.ellipse(mask, center, (286, 478), 6, 0, 360, 255, -1)
    alpha = cv2.GaussianBlur(mask, (0, 0), 12)[..., None] / 255

    def frame(t):
        image = source.copy()
        turn = 5.1*ease(0.51, 1.26, t) + 1.4*ease(1.87, 2.50, t)
        angle = math.radians(turn)
        c, s = math.cos(angle), math.sin(angle)
        matrix = np.array([[c, 0.57*s], [-s/0.57, c]])
        affine = np.column_stack((matrix, center - matrix @ center))
        moved = cv2.warpAffine(crop, affine, crop.shape[1::-1], borderMode=cv2.BORDER_REPLICATE)
        image[box] = moved*alpha + crop*(1-alpha)
        glow(image, (25, 253), 28, CYAN, 0.16*pulse(t, 1.31, 0.35), 70)
        return image

    return frame


def socket(source):
    indicators = [(72, 101), (126, 81), (177, 61)]
    lights = [PaintedLight(source, [(x-27,y-27),(x+27,y-27),(x+27,y+27),(x-27,y+27)],
                           warm=False, threshold=9, remove_core=[(x, y, 9, 11)]) for x, y in indicators]

    def frame(t):
        image = source.copy()
        for i, (point, lamp) in enumerate(zip(indicators, lights)):
            start = 0.82 + i*0.36
            on = ease(start, start+0.13, t)
            lamp.apply(image, 0.08+0.92*on)
            glow(image, point, 11, CYAN, 0.4*pulse(t, start+0.12, 0.14))
        progress = ease(0.34, 1.71, t)
        rim = arc((156, 265), 135, 137, 2.38, 2.38+2.43*progress)
        luminous_lines(image, [rim], CYAN, 0.39*(1-ease(1.72,2.27,t))*progress, 2.4, 4)
        glow(image, (164, 265), 13, CYAN, 0.32*pulse(t, 1.77, 0.31))
        return image

    return frame


def online(source):
    helmet = head(source, [(160,228),(165,187),(181,164),(224,154),(272,151),(296,159),(318,165),
                           (338,186),(348,210),(350,253),(354,277),(337,302),(314,320),(270,328),
                           (229,329),(188,325),(164,307),(159,269)])
    visor = Visor(source, [(204, 248, 17, 20), (257, 242, 18, 20)])

    def frame(t):
        image = source.copy()
        wake = ease(0.21, 0.79, t)
        aim = ease(1.75, 2.83, t)
        with_visor(image, visor, helmet, ((255, 317), -1.8 + 2.5*wake + 1.3*aim, 1.5*aim, 4-6*wake, 1),
                   (7*aim, 3-7*wake, (0.77+0.19*wake)*(1-blink(t, 0.48)), 0.64+0.41*wake, 0))
        glow(image, (265, 398), 23, CYAN, 0.14*pulse(t, 0.96, 0.33), 13)
        status(image, ["NAVIGATION SYSTEMS ONLINE"], t-0.85, 64)
        return image

    return frame


def boundary(source):
    helmet = head(source, [(295,385),(301,356),(316,330),(340,322),(374,327),(407,337),(433,355),
                           (441,385),(439,416),(426,439),(402,453),(364,456),(338,445),(315,436),
                           (301,416)])
    eye = Visor(source, [(309, 375, 8, 13)])

    def frame(t):
        image = source.copy()
        check = ease(0.30, 1.55, t)
        forward = ease(2.15, 3.51, t)
        with_visor(image, eye, helmet, ((374, 447), -1.5 + 2.9*check - 2.0*forward,
                                        -3.7*check + 6.5*forward, -3.1*check, 1),
                   (1.8*forward-2.5*check, -2.3*check, (1-blink(t, 2.29))*(0.98-0.16*forward), 0.9, 0))
        glow(image, (321, 235), 50, GOLD, 0.07+0.035*math.sin(t*1.9), 9)
        glow(image, (413, 473), 11, GOLD, 0.22*ease(2.50, 3.48, t), 21)
        return image

    return frame


def departure(source):
    outline = [(318,544),(321,531),(328,521),(337,517),(350,518),(365,523),(378,529),(386,541),
               (388,555),(382,567),(373,574),(382,583),(389,597),(395,611),(407,616),(415,628),
               (420,644),(421,656),(417,668),(411,678),(398,682),(378,683),(365,674),(352,677),
               (343,684),(329,688),(313,685),(301,678),(290,677),(284,669),(280,650),(280,628),
               (285,616),(289,608),(299,601),(310,587),(320,581),(331,575),(323,565),(318,555)]
    # Rectify the shoulder before sampling clean road and foliage from
    # either side. This carries the curb and its cyan lights through the
    # area Pico occupied, without smearing the edge into the hillside.
    hide = contour(source.shape, outline)
    cv2.ellipse(hide, px((354, 687)), px((73, 16)), 4, 0, 360, 255, -1)
    hide = cv2.dilate(hide, np.ones((23, 23), np.uint8))
    area = np.s_[1000:1450, 475:945]
    yy, xx = np.mgrid[1000:1450, 475:945].astype(np.float32)
    shoulder_x = [200, 235, 255, 280, 324, 365, 420, 455, 495, 540]
    shoulder_y = [532, 550, 560, 568, 581, 593, 606, 614, 623, 634]
    shoulder = np.interp(xx/2, shoulder_x, shoulder_y)*2
    distance = yy - shoulder
    left_x = 415 + (xx-475)*0.24
    right_x = 843 + (xx-475)*0.46

    def sample(road_x):
        road_y = np.interp(road_x/2, shoulder_x, shoulder_y)*2 + distance
        return cv2.remap(source, road_x, road_y.astype(np.float32), cv2.INTER_LINEAR).astype(np.float32)

    right_weight = np.clip((xx-566)/260 + 0.10, 0, 1)[..., None]
    repaired = sample(left_x)*(1-right_weight) + sample(right_x)*right_weight
    soft = cv2.GaussianBlur(hide[area], (0,0), 8)[..., None]/255
    backing = source.copy()
    backing[area] = repaired*soft + source[area]*(1-soft)
    rover = Layer(source, outline, padding=180, feather=1.45, backing=backing)
    # Backing also covers the separate painted tire contact shadow.
    rover.back = backing[rover.box].copy()

    def frame(t):
        image = source.copy()
        motion = ease(0.28, 4.73, t)
        translate_x = -46*motion - 12*motion*motion
        translate_y = -53*motion
        scale = 1-0.29*motion
        rover.apply(image, (350, 684), turn=-2.2*motion,
                    dx=translate_x, dy=translate_y, scale=scale, back_alpha=ease(0,0.12,motion))
        shadow_x, shadow_y = px((350+translate_x, 683+translate_y))
        x0, y0 = shadow_x-110, shadow_y-12
        x1, y1 = shadow_x+112, shadow_y+37
        sy, sx = np.mgrid[y0:y1, x0:x1]
        shadow = np.exp(-0.5*(((sx-shadow_x)/(66*scale))**2 + ((sy-shadow_y-5)/(11*scale))**2))
        image[y0:y1, x0:x1] = image[y0:y1, x0:x1] * (1-0.49*motion*shadow[...,None])
        for offset in (-22, 21):
            glow(image, (350+translate_x+offset*scale, 695+translate_y), 4*scale, GOLD,
                 0.17*motion, 13*scale)
        glow(image, (332, 243), 40, GOLD, 0.05+0.03*math.sin(t*1.8), 9)
        return image

    return frame


def end_card(source, wording):
    headline, line = wording.split(" / ")
    card = Image.fromarray(source)
    dim = Image.new("RGB", card.size, (2, 17, 22))
    card = Image.blend(card, dim, 0.23)
    ink = ImageDraw.Draw(card)
    heading = ImageFont.truetype("DejaVuSans-Bold.ttf", 79)
    subhead = ImageFont.truetype("DejaVuSans.ttf", 47)
    ink.line((492, 806, 588, 806), fill=(225, 169, 77), width=4)
    ink.multiline_text((540, 965), headline.replace(" ", "\n", 1), font=heading, anchor="mm",
                       align="center", spacing=6, fill=(238, 246, 239))
    ink.text((540, 1129), line, font=subhead, anchor="mm", fill=(188, 222, 218))
    result = np.array(card)
    return lambda _t: result


SHOTS = {
    "S01-SH01": (reply_insert, "The gold carrier arrives in the cyan receiver and resolves into the three reply wavefronts."),
    "S01-SH02": (relief, "Pico lifts his gaze, widens his eyes, blinks into relief, then notices something off to the side."),
    "S02-SH01": (window, "Pico looks toward the ridge. A distant gold aurora strengthens as the console reply settles."),
    "S02-SH02": (horizon, "The separate aurora drifts above a remote ridge."),
    "S03-SH01": (scan, "Pico operates the scanner. Cyan sweeps resolve to a gold anomaly marker at the map edge."),
    "S03-SH02": (resolve, "Pico checks the off-screen official and gives a small, deliberate nod."),
    "S04-SH01": (mission, "The cyan route ends at a known waypoint short of the offset gold beacon."),
    "S04-SH02": (accept, "Pico nods his acceptance beside the mission status."),
    "S05-SH01": (wheel, "The road wheel engages around its fixed axle."),
    "S05-SH02": (socket, "The diagnostic indicators come online in sequence."),
    "S05-SH03": (online, "Pico's visor wakes. He raises his head and looks toward the road."),
    "S06-SH01": (boundary, "Pico pauses at the edge of the city and checks the ridge before setting off."),
    "S06-SH02": (departure, "Pico recedes into the first bend of the fixed road before the card."),
    "END": (None, "MISSION INITIATED / The unknown awaits."),
}


def timecode(frame):
    minutes, remainder = divmod(frame, 60*FPS)
    seconds, frames = divmod(remainder, FPS)
    return f"{minutes:02d}:{seconds:02d}:{frames:02d}"


def pose_offsets(total, static):
    if static:
        return [0]
    return list(range(0, total, 7))


def render_shot(entry, preview=False):
    shot_id = entry["shot_id"]
    key = shot_id[4:]
    start, end = (round(entry[field]*FPS) for field in ("start_s", "end_s"))
    frame_count = end - start
    renderer, beat = SHOTS[key]
    source = plate(key)
    draw_frame = end_card(source, entry["scene_overlay"]) if key == "END" else renderer(source)
    clip_path = OUT / "shots" / f"{shot_id}.mp4"
    if preview:
        times = [0, 0.5, 1, 1.6, 2.4, min(3.3, (frame_count-1)/FPS), (frame_count-1)/FPS]
        sheet = Image.new("RGB", (180*len(times), 320))
        for i, t in enumerate(times):
            shot = Image.fromarray(draw_frame(t))
            sheet.paste(shot.resize((180, 320), Image.Resampling.LANCZOS), (i*180,0))
        sheet.save(OUT / f"{shot_id}-preview.jpg", quality=91)
        return None
    directory = LIBRARY / shot_id
    directory.mkdir(parents=True, exist_ok=True)
    clip_path.parent.mkdir(parents=True, exist_ok=True)
    offsets = pose_offsets(frame_count, key == "END")
    next_sample = dict(zip(offsets, offsets[1:] + [frame_count]))
    ffmpeg = [
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "rgb24",
        "-video_size", f"{WIDTH}x{HEIGHT}", "-framerate", str(FPS), "-i", "pipe:",
        "-an", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "17",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(clip_path),
    ]
    poses = []
    proc = subprocess.Popen(ffmpeg, stdin=subprocess.PIPE)
    try:
        for frame in range(frame_count):
            picture = draw_frame(frame/FPS)
            if frame in next_sample:
                pose = directory / f"pose-{len(poses)+1:03d}.webp"
                Image.fromarray(picture).save(pose, quality=94, method=2)
                poses.append({
                    "file": pose.relative_to(LIBRARY).as_posix(),
                    "shot_frame": frame,
                    "reel_frame": start + frame,
                    "timecode": timecode(start + frame),
                    "frames_until_next_pose_or_cut": next_sample[frame] - frame,
                })
            proc.stdin.write(picture.tobytes())
    finally:
        proc.stdin.close()
        if proc.wait() != 0:
            raise subprocess.CalledProcessError(proc.returncode, ffmpeg)
    references = ["../" + Path(entry["image_path"]).name]
    if key == "S01-SH01":
        references.append("../R02-S06-SH02_v001.png")
    return {
        "id": shot_id,
        "title": entry["scene_title"],
        "start_frame": start, "end_frame": end,
        "start_timecode": timecode(start), "end_timecode": timecode(end),
        "new_shot": False,
        "beat": beat,
        "source_plates": references,
        "clip_file": clip_path.name,
        "poses": poses,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Write sampled contact sheets without encoding.")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((ROOT / "review" / "manifest.json").read_text())
    entries = [entry for entry in manifest["shots"] if entry["reel"] == "R03"]
    shots = []
    for entry in entries:
        print(entry["shot_id"], flush=True)
        shots.append(render_shot(entry, args.preview))
    if args.preview:
        return
    index = {
        "version": VERSION,
        "reel": "R03 · The Uncharted Path",
        "fps": FPS,
        "frame_size": [WIDTH, HEIGHT],
        "delivery_size": [WIDTH, HEIGHT],
        "frame_range_convention": "Start included, end excluded. Poses are samples from continuous local compositing.",
        "reference_slideshow": "../../reels/current/reel-03-the-uncharted-path.mp4",
        "pose_count": sum(len(shot["poses"]) for shot in shots),
        "frame_count": shots[-1]["end_frame"],
        "audio": False,
        "dialogue_captions": False,
        "editorial_end_card": True,
        "shots": shots,
    }
    (LIBRARY / "shot-index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")
    concat = OUT / "shots.txt"
    concat.write_text("".join(f"file 'shots/{shot['clip_file']}'\n" for shot in shots))
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "1", "-i", str(concat),
         "-map", "0:v:0", "-c", "copy", "-movflags", "+faststart",
         str(OUT / "RoboGames 2027 - Reel 03 - The Uncharted Path - Motion v1 - Silent.mp4")],
        check=True,
    )


if __name__ == "__main__":
    main()
