#!/usr/bin/env python3
"""Render the first clean Reel 02 motion cut and its pose library."""
import argparse
import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[1]
VERSION = "r02-motion-v1"
LIBRARY = ROOT / "keyframes" / VERSION
OUT = ROOT / "out" / VERSION
FPS = 30
SCALE = 2
SIZE = (360 * SCALE, 640 * SCALE)
DELIVERY = (1080, 1920)
GOLD = (255, 160, 45)
GREEN = (78, 255, 128)
BICUBIC = Image.Resampling.BICUBIC

# Baseline cut points are read from the manifest. Each row describes the motion
# to review against the matching source plate.
BEATS = {
    "S01-SH01": ("A city built around the arena", "Transports pass through the fixed bronze skyline."),
    "S01-SH02": ("On the avenue", "Banners flex and anonymous machines make their way toward the public arena."),
    "S02-SH01": ("An incoming distress call", "The emerald carrier arrives on an idle amber monitor in three uneven bursts."),
    "S02-SH02": ("The official notices", "The official turns toward the monitor as the green signal continues to reflect off the console."),
    "S03-SH01": ("Contact between worlds", "The scientist gestures as a green path connects the two fields and confirms contact."),
    "S03-SH02": ("The order to answer", "The leader's hand settles on the console. Its answer is an amber tournament bracket with open entry slots."),
    "S04-SH01": ("The arena awakens", "The empty arena lights in order from the ring to the upper stands."),
    "S04-SH02": ("The arena opens to challengers", "The entrance and opposite sides light in succession, then the empty ring holds."),
    "S05-SH01": ("Powering the gateway", "Two counter-rotating traces build around the chamber's dark aperture."),
    "S05-SH02": ("The gateway holds", "A luminous gold field fills and stabilizes inside the fixed mechanical ring."),
    "S06-SH01": ("The reply takes shape", "The outer gold arcs draw inward around a compact transmission against fixed stars."),
    "S06-SH02": ("The reply departs", "The compact carrier travels up and right, shrinking as gold wavefronts trail behind it."),
    "END": ("Closing hold", "The small distant echo in the original closing artwork holds the final image."),
}


def scaled(values):
    return tuple(round(value * SCALE) for value in values)


def points(values):
    return [scaled(pair) for pair in values]


def ease(start, end, t):
    pos = min(1.0, max(0.0, (t - start) / (end - start)))
    return pos * pos * (3.0 - 2.0 * pos)


def hit(t, time, width):
    return math.exp(-((t - time) / width) ** 2)


def wave(t, rate, phase=0.0):
    return math.sin(math.tau * (rate * t + phase))


def blank(mode="RGB"):
    return Image.new(mode, SIZE)


def gain(image, level):
    lookup = [min(255, max(0, round(i * level))) for i in range(256)]
    return image.point(lookup * len(image.getbands()))


def plate(shot):
    path = ROOT / "keyframes" / f"R02-{shot}_v001.png"
    with Image.open(path) as image:
        return image.convert("RGB").resize(SIZE, Image.Resampling.LANCZOS)


def region(ellipses, blur):
    mask = blank("L")
    draw = ImageDraw.Draw(mask)
    for x, y, rx, ry in ellipses:
        draw.ellipse(scaled((x-rx, y-ry, x+rx, y+ry)), fill=255)
    return mask.filter(ImageFilter.GaussianBlur(blur * SCALE))


def colored_light(picture, color, x, y, rx, ry, strength):
    area = scaled((x-rx*2, y-ry*2, x+rx*2, y+ry*2))
    width, height = area[2]-area[0], area[3]-area[1]
    mask = Image.new("L", (width, height))
    ImageDraw.Draw(mask).ellipse(scaled((rx, ry, 3*rx, 3*ry)), fill=255)
    mask = gain(mask.filter(ImageFilter.GaussianBlur(min(rx, ry)*SCALE*0.55)), strength)
    light = Image.new("RGB", mask.size, color)
    tile = picture.crop(area)
    picture.paste(ImageChops.screen(tile, light), area[:2], mask)


def composite_glow(picture, lines, level=1.0):
    bbox = lines.getbbox()
    if bbox is None:
        return picture
    x1, y1, x2, y2 = bbox
    area = (max(0, x1-18), max(0, y1-18), min(SIZE[0], x2+18), min(SIZE[1], y2+18))
    core = lines.crop(area)
    halo = core.filter(ImageFilter.GaussianBlur(2.7 * SCALE))
    light = ImageChops.add(gain(halo, 1.5 * level), gain(core, level))
    picture.paste(ImageChops.screen(picture.crop(area), light), area[:2])
    return picture


def tint(color, level):
    return tuple(round(value * min(1, max(0, level))) for value in color)


class Articulation:
    """Isolate painted material and recover the short strip swept by the layer."""

    def __init__(self, picture, outline, pivot, margin=14):
        xs, ys = zip(*outline)
        self.origin = (max(0, min(xs)-margin), max(0, min(ys)-margin))
        self.box = scaled((*self.origin, min(360, max(xs)+margin), min(640, max(ys)+margin)))
        crop = picture.crop(self.box)
        x0, y0 = self.origin
        self.pivot = scaled((pivot[0]-x0, pivot[1]-y0))
        hard = Image.new("L", crop.size)
        ImageDraw.Draw(hard).polygon(points([(x-x0, y-y0) for x, y in outline]), fill=255)
        self.mask = hard.filter(ImageFilter.GaussianBlur(0.65 * SCALE))
        self.layer = crop.copy()
        self.layer.putalpha(self.mask)
        # Fill from adjacent art. Only the newly exposed edge of this patch
        # appears in the frame. Keep the original wall or table outside it.
        expanded = np.asarray(hard.filter(ImageFilter.MaxFilter(7))) > 0
        nearest = ndimage.distance_transform_edt(expanded, return_distances=False, return_indices=True)
        samples = np.asarray(crop)
        recovered = Image.fromarray(samples[tuple(nearest)])
        self.fill = recovered.filter(ImageFilter.GaussianBlur(1.2 * SCALE))

    def paint(self, picture, angle=0.0, dx=0.0, dy=0.0):
        if max(abs(angle), abs(dx), abs(dy)) < 0.01:
            return
        # Rotate around the joint. Affine sampling preserves subpixel motion.
        rad = math.radians(angle)
        c, s = math.cos(rad), math.sin(rad)
        px, py = self.pivot
        affine = (c, -s, px - c*(px+dx*SCALE) + s*(py+dy*SCALE),
                  s, c, py - s*(px+dx*SCALE) - c*(py+dy*SCALE))
        moving = self.layer.transform(self.layer.size, Image.Transform.AFFINE, affine, BICUBIC)
        exposed = ImageChops.subtract(self.mask, moving.getchannel("A"))
        picture.paste(self.fill, self.box[:2], exposed)
        picture.paste(moving, self.box[:2], moving)


def city(picture):
    vehicles = [
        Articulation(picture, [(317, 96), (328, 96), (330, 99), (325, 101), (317, 100)], (323, 99), 12),
        Articulation(picture, [(141, 120), (151, 119), (154, 121), (150, 124), (140, 124)], (148, 122), 17),
    ]

    def render(t):
        frame = picture.copy()
        vehicles[0].paint(frame, dx=-13*ease(0, 4, t), dy=2*ease(0, 4, t))
        vehicles[1].paint(frame, dx=15*ease(0, 4, t), dy=-ease(0, 4, t))
        colored_light(frame, (255, 177, 89), 314-22*t, 446+7*t, 3, 2, 0.26)
        colored_light(frame, (255, 222, 151), 190+21*t, 490-6*t, 2, 1, 0.36)
        return frame

    return render


def avenue(picture):
    left_flag = Articulation(picture, [(28, 237), (62, 239), (64, 304), (59, 333), (48, 356), (32, 317)], (46, 240))
    right_flag = Articulation(picture, [(314, 265), (343, 263), (345, 317), (341, 348), (329, 364), (317, 341)], (331, 265))
    rover = Articulation(picture, [(47, 428), (61, 427), (88, 432), (95, 442), (93, 456),
                                  (84, 463), (75, 465), (67, 471), (49, 471), (48, 462), (42, 452)], (74, 458))
    walker = Articulation(picture, [(263, 400), (275, 401), (283, 415), (282, 430), (279, 450),
                                    (272, 453), (264, 444), (263, 430), (258, 423), (260, 411)], (271, 435))

    def render(t):
        frame = picture.copy()
        left_flag.paint(frame, angle=1.65*wave(t, 0.76))
        right_flag.paint(frame, angle=1.25*wave(t, 0.63, 0.62))
        rover.paint(frame, angle=1.35*wave(t, 1.55), dx=9*ease(0.0, 2.9, t), dy=6*ease(0.0, 2.9, t))
        walker.paint(frame, angle=2.2*wave(t, 1.30), dx=-2.6*t, dy=t + 0.9*wave(t, 2.60))
        return frame

    return render


def green_light(picture):
    # The original art supplies the receiver display, its falloff and reflection.
    pixels = np.asarray(picture).astype(np.float32)
    red, green, blue = np.moveaxis(pixels, 2, 0)
    surplus = np.maximum(0, green - np.maximum(red, blue) - 4)
    selection = np.minimum(1, surplus / 28)
    reduction = np.stack((surplus*0.13, surplus*0.97, surplus*0.27), axis=-1)
    dark = np.clip(pixels - selection[..., None] * (reduction + pixels*0.29), 0, 255)
    idle = Image.fromarray(dark.astype(np.uint8))
    return idle, ImageChops.subtract(picture, idle)


def receiver(picture, reaction):
    idle, light = green_light(picture)
    if reaction:
        head = Articulation(picture, [(0, 221), (12, 217), (28, 211), (49, 211), (72, 217), (97, 228),
                                      (120, 244), (155, 278), (150, 280), (136, 297), (125, 320),
                                      (116, 342), (104, 331), (83, 304), (58, 296), (41, 306),
                                      (22, 301), (10, 281), (0, 263)], (65, 300))

    def render(t):
        if reaction:
            level = 0.77 + 0.13*wave(t, 1.7) + 0.29*hit(t, 0.74, 0.13) + 0.19*hit(t, 2.18, 0.28)
        else:
            level = ease(0.29, 0.60, t) * (0.48 + 0.16*wave(t, 1.62)
                    + 0.45*hit(t, 0.66, 0.15) + 0.66*hit(t, 1.52, 0.24)
                    + 0.62*hit(t, 2.57, 0.28) + 0.17*ease(2.8, 3.7, t))
        frame = ImageChops.add(idle, gain(light, level))
        if reaction:
            angle = -7.8*ease(0.24, 0.93, t) + 1.85*ease(0.91, 1.46, t) - 2.15*ease(2.16, 2.68, t)
            head.paint(frame, angle=angle, dx=1.6*ease(0.23, 0.95, t))
            colored_light(frame, GREEN, 149, 280, 4, 7, 0.25*level)
        else:
            sweep = (t - 0.52) % 1.26 / 1.26
            colored_light(frame, GREEN, 80+240*sweep, 325-6*sweep, 7, 9,
                          0.30*ease(0.46, 0.72, t)*math.sin(math.pi*sweep))
        return frame

    return render


def council(picture, leader):
    idle, light = green_light(picture)
    if leader:
        arm = Articulation(picture, [(126, 367), (152, 365), (187, 364), (204, 364), (226, 357),
                                     (246, 354), (263, 358), (283, 365), (298, 380), (288, 389),
                                     (263, 386), (248, 390), (219, 392), (180, 402), (138, 402)], (133, 387))
    else:
        arm = Articulation(picture, [(205, 251), (216, 237), (231, 226), (240, 218), (249, 214),
                                     (250, 220), (242, 229), (246, 234), (255, 232), (266, 224),
                                     (274, 223), (275, 228), (268, 236), (256, 243), (236, 247),
                                     (220, 256), (209, 265)], (213, 251))

    def render(t):
        if leader:
            level = (0.86 - 0.73*ease(0.98, 1.66, t)) * (0.91 + 0.12*wave(t, 0.73))
        else:
            level = 0.55 + 0.35*ease(0.62, 1.64, t) + 0.22*hit(t, 2.56, 0.24)
        frame = ImageChops.add(idle, gain(light, level))
        if leader:
            gesture = 5.2*(ease(0.19, 0.63, t) - ease(0.68, 1.24, t))
            arm.paint(frame, angle=gesture, dx=1.0*ease(0.41, 1.18, t))
            contact = hit(t, 1.24, 0.10)
            colored_light(frame, GOLD, 278, 385, 12, 5, 0.70*contact + 0.12*ease(1.25, 1.58, t))
            return bracket(frame, t)
        arm.paint(frame, angle=6.0*(ease(0.34, 0.94, t) - ease(2.18, 3.20, t)))
        transit = ease(0.91, 2.52, t)
        colored_light(frame, GREEN, 154+146*transit, 312-9*transit, 6, 6,
                      0.87*(ease(0.86, 1.15, t) - ease(2.46, 2.78, t)))
        return frame

    return render


def bracket(frame, t):
    lines = blank()
    draw = ImageDraw.Draw(lines)
    # Empty slots light from the outside in. Their junction is an oval that
    # match-cuts to the ring. Keep every slot anonymous.
    for i, y in enumerate((279, 291, 310, 322)):
        target_y = 289 if i < 2 else 312
        slots = ease(1.36+i*0.08, 1.62+i*0.08, t)
        paths = ease(1.68+i*0.06, 2.18+i*0.06, t)
        for side in (-1, 1):
            x = 249+61*side
            ink = tint((255, 194, 94), 0.84*slots)
            draw.ellipse(scaled((x-3, y-2.5, x+3, y+2.5)), outline=ink, width=2)
            draw.line(points([(x-4*side, y), (249+44*side, y), (249+44*side, target_y),
                              (249+29*side, target_y), (249+29*side, 300), (249+16*side, 300)]),
                      fill=tint(GOLD, 0.73*paths), width=2)
    level = ease(2.14, 2.59, t)
    draw.ellipse(scaled((235, 291, 263, 309)), outline=tint((255, 216, 126), 0.92*level), width=3)
    return composite_glow(frame, lines, 0.92 + 0.095*wave(t, 1.1))


def lit_plate(picture, ellipses):
    mask = region(ellipses, 4.2)
    warm = np.asarray(picture).astype(np.float32)
    red, green, blue = np.moveaxis(warm, 2, 0)
    amber = np.clip((red - blue - 19) / 78, 0, 1) * np.clip((green - 32) / 85, 0, 1)
    luminance_mask = Image.fromarray((amber*255).astype(np.uint8))
    return Image.composite(gain(picture, 0.24), blank(), ImageChops.multiply(mask, luminance_mask))


def arena(picture, ground):
    if ground:
        banks = [[(180, 559, 77, 20), (179, 467, 33, 29), (180, 367, 78, 16)],
                 [(25, 337, 20, 26), (87, 338, 27, 14), (180, 318, 30, 22),
                  (264, 338, 24, 16), (336, 338, 21, 26)],
                 [(14, 261, 19, 11), (84, 263, 14, 9), (121, 262, 14, 11), (179, 264, 18, 8),
                  (239, 264, 12, 8), (270, 265, 16, 10), (341, 258, 18, 10)]]
    else:
        banks = [[(179, 330, 135, 28), (180, 405, 47, 18), (181, 527, 52, 76)],
                 [(26, 358, 24, 42), (53, 324, 44, 26), (301, 323, 40, 26), (342, 345, 22, 26)],
                 [(35, 274, 29, 13), (109, 268, 35, 13), (170, 270, 34, 15),
                  (235, 266, 35, 13), (297, 268, 30, 13), (341, 279, 19, 17)]]
    light = [lit_plate(picture, bank) for bank in banks]
    idle = picture
    for item in light:
        idle = ImageChops.subtract(idle, gain(item, 2.85))

    def render(t):
        frame = idle
        for i, item in enumerate(light):
            start = 0.20 + i*0.71
            level = 3.45*ease(start, start+0.42, t) + 0.21*hit(t, start+0.43, 0.14)
            frame = ImageChops.add(frame, gain(item, level))
        if ground:
            colored_light(frame, GOLD, 180, 304, 18, 7, 0.56*ease(1.04, 1.66, t))
            colored_light(frame, (255, 201, 108), 180, 358, 27, 6, 0.16*ease(1.60, 2.42, t))
        return frame

    return render


def portal_ring(frame, t, level):
    lines = blank()
    draw = ImageDraw.Draw(lines)
    for i, rx in enumerate((110, 104)):
        ry = rx + 1
        angle = (t*(94 if i == 0 else -67)+41*i) % 360
        for opposite in (0, 180):
            start = angle+opposite
            draw.arc(scaled((186-rx, 270-ry, 186+rx, 270+ry)), start, start+34+i*14,
                     fill=tint((255, 188, 79), level*(0.89-i*0.2)), width=2+i)
    return composite_glow(frame, lines)


def gateway(dark, active, opening):
    center = (186, 271)
    x, y = center
    size = 116
    bounds = scaled((x-size, y-size, x+size, y+size))
    field = active.crop(bounds)
    mask = Image.new("L", field.size)
    ImageDraw.Draw(mask).ellipse(scaled((13, 12, size*2-13, size*2-12)), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(3.6*SCALE))
    bounce = lit_plate(active, [(187, 431, 113, 35), (181, 482, 115, 32)])

    def render(t):
        if not opening:
            level = ease(0.35, 3.72, t)
            frame = dark.copy()
            colored_light(frame, GOLD, x, y, 9, 12, 0.62*ease(3.92, 4.92, t))
            return portal_ring(frame, t, 0.17 + 0.77*level)
        level = 0.02 + 0.98*ease(0, 1.24, t)
        frame = ImageChops.add(dark, gain(bounce, 1.31*level + 0.06*wave(t, 0.71)*level))
        angle = -t*32
        rotated = field.rotate(angle, BICUBIC)
        original = frame.crop(bounds)
        frame.paste(Image.composite(rotated, original, gain(mask, level)), bounds[:2])
        colored_light(frame, (255, 194, 64), x, y, 35, 42, 0.34*hit(t, 1.09, 0.17))
        return portal_ring(frame, t+5, 0.67 - 0.20*ease(1.4, 2.8, t))

    return render


def reply_background(wide, close):
    # Both source paintings use the same nebula. Recover covered detail from
    # the other angle where its gold shapes leave the sky exposed.
    def clean_weight(image):
        pixels = np.asarray(image, dtype=np.float32)
        red, _, blue = np.moveaxis(pixels, 2, 0)
        warm = np.clip((red-blue-0.5)/5, 0, 1)
        warm = ndimage.maximum_filter(warm, size=9)
        return 1 - ndimage.gaussian_filter(warm, sigma=2.4)

    wide_pixels = np.asarray(wide, dtype=np.float32)
    close_pixels = np.asarray(close, dtype=np.float32)
    wide_clear = clean_weight(wide)
    close_clear = (1-wide_clear)*clean_weight(close)
    valid = wide_clear+close_clear
    visible = wide_pixels*wide_clear[..., None] + close_pixels*close_clear[..., None]
    # Behind both signals, extend the nearby nebula colors under the matte.
    neighbors = ndimage.gaussian_filter(valid, sigma=22)
    fill = ndimage.gaussian_filter(visible, sigma=(22, 22, 0))/np.maximum(0.001, neighbors[..., None])
    merged = visible+fill*(1-valid[..., None])
    return Image.fromarray(np.clip(merged, 0, 255).astype(np.uint8))


def reply(picture, background, departure):
    pixels = np.asarray(picture, dtype=np.float32)
    red, _, blue = np.moveaxis(pixels, 2, 0)
    amber = Image.fromarray((np.clip((red-blue-1)/9, 0, 1)*255).astype(np.uint8))
    emission = Image.composite(ImageChops.subtract(picture, background), blank(), amber)
    center = (181, 205) if departure else (182, 263)
    pad_x, pad_y = (112, 103) if departure else (168, 164)
    crop = emission.crop(scaled((center[0]-pad_x, center[1]-pad_y, center[0]+pad_x, center[1]+pad_y)))
    if not departure:
        inner = Image.new("L", crop.size)
        ImageDraw.Draw(inner).ellipse(scaled((pad_x-103, pad_y-21, pad_x+103, pad_y+81)), fill=255)
        inner = inner.filter(ImageFilter.GaussianBlur(5*SCALE))
        outer = Image.composite(crop, Image.new("RGB", crop.size), ImageChops.invert(inner))
        crop = Image.composite(crop, Image.new("RGB", crop.size), inner)

    def place(frame, layer, x, y, scale, strength, rotate=0.0):
        width, height = layer.size
        if rotate:
            layer = layer.rotate(rotate, BICUBIC)
        resize = (max(1, round(width*scale)), max(1, round(height*scale)))
        light = gain(layer.resize(resize, Image.Resampling.LANCZOS), strength)
        px, py = scaled((x, y))
        area = (px-resize[0]//2, py-resize[1]//2, px-resize[0]//2+resize[0], py-resize[1]//2+resize[1])
        frame.paste(ImageChops.add(frame.crop(area), light), area[:2])

    def render(t):
        frame = background.copy()
        if departure:
            travel = ease(-0.45, 3.99, t)
            x = center[0] + 147*travel
            y = center[1] - 173*travel
            scale = 0.95 - 0.84*travel
            strength = (0.94 + 0.19*hit(t, 0.63, 0.28) + 0.10*wave(t, 1.07))*(1 - 0.38*ease(2.6, 3.93, t))
            place(frame, crop, x, y, scale, strength)
            lines = blank()
            draw = ImageDraw.Draw(lines)
            for i in range(3):
                after_launch = t - 0.31 - i*0.56
                alpha = (ease(0.0, 0.22, after_launch) - ease(0.71, 1.52, after_launch))*0.48
                if alpha > 0:
                    lag = ease(-0.45, 3.99, t-0.29-i*0.07)
                    lx, ly = center[0]+147*lag, center[1]-173*lag
                    rx = 24 + 42*after_launch
                    ry = 5 + 13*after_launch
                    draw.arc(scaled((lx-rx, ly-ry+6, lx+rx, ly+ry+6)), 27, 158,
                             fill=tint(GOLD, alpha), width=2)
            return composite_glow(frame, lines)
        close = ease(0.28, 3.06, t)
        x = center[0] + 2.3*wave(t, 0.28)*(1-close)
        y = center[1] - 56*ease(1.96, 3.99, t)
        place(frame, outer, x, y, 1.04-0.78*close, 1.0-0.92*close, rotate=t*28)
        place(frame, crop, x, y, 0.97 + 0.08*hit(t, 2.31, 0.22), 0.91 + 0.11*wave(t, 1.04))
        return frame

    return render


def renderer(shot):
    if shot.startswith("S05"):
        return gateway(plate("S05-SH01"), plate("S05-SH02"), shot.endswith("02"))
    if shot.startswith("S06"):
        close, wide = plate("S06-SH01"), plate("S06-SH02")
        departure = shot.endswith("02")
        return reply(wide if departure else close, reply_background(wide, close), departure)
    picture = plate(shot)
    if shot == "END":
        return lambda _t: picture
    if shot.startswith("S01"):
        return city(picture) if shot.endswith("01") else avenue(picture)
    scenes = {"S02": receiver, "S03": council, "S04": arena}
    return scenes[shot[:3]](picture, shot.endswith("02"))


def studio_cuts():
    manifest = json.loads((ROOT / "review" / "manifest.json").read_text())
    cuts = []
    for shot in manifest["shots"]:
        if shot["reel"] == "R02":
            start, end = (round(shot[f"{field}_s"]*FPS) for field in ("start", "end"))
            cuts.append((shot["shot_id"][4:], start, end))
    return sorted(cuts, key=lambda cut: cut[1])


def stamp(frame):
    return f"{frame//(FPS*60):02d}:{frame//FPS%60:02d}:{frame%FPS:02d}"


def start_encoder(path, width, height):
    command = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-filter_threads", "2",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-video_size", f"{width}x{height}",
        "-framerate", str(FPS), "-i", "pipe:0", "-an", "-vf", "scale=1080:1920:flags=lanczos",
        "-c:v", "libx264", "-threads", "3", "-preset", "fast", "-crf", "17",
        "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-colorspace", "bt709", "-movflags", "+faststart", str(path)
    ]
    return subprocess.Popen(command, stdin=subprocess.PIPE)


def render_shot(shot, start, end, poses_only, *, library=LIBRARY, output=OUT, draw_frame=None):
    title, action = BEATS[shot]
    shot_id = f"R02-{shot}"
    count = end-start
    static = shot == "END"
    samples = {0} if static else {round(step*FPS/4) for step in range(math.ceil(4*count/FPS))}
    # Denser reference poses through recognition, contact, portal opening and
    # reply formation. The renderer still calculates every 30 fps frame.
    fast_ranges = {"S02-SH01": (8, 20), "S02-SH02": (6, 32), "S03-SH02": (19, 43),
                   "S05-SH02": (0, 49), "S06-SH01": (62, 88)}
    if shot in fast_ranges:
        lo, hi = fast_ranges[shot]
        samples.update(range(lo, hi, 4))
    samples = sorted(frame for frame in samples if frame < count)
    intervals = dict(zip(samples, samples[1:] + [count]))
    folder = library / shot_id
    sources = [f"../{shot_id}_v001.png"]
    if shot.startswith(("S05", "S06")):
        sources = [f"../R02-{shot[:3]}-SH0{angle}_v001.png" for angle in (1, 2)]
    clip = output / "shots" / f"{shot_id}.mp4"
    original_hold = static and draw_frame is None
    if draw_frame is None:
        draw_frame = renderer(shot)
    poses = []
    process = None
    if not poses_only:
        process = start_encoder(clip, *SIZE)
    try:
        static_frame = draw_frame(0) if static else None
        for frame in samples if poses_only else range(count):
            image = static_frame if static else draw_frame(frame/FPS)
            if frame in intervals:
                if original_hold:
                    file = sources[0]
                else:
                    folder.mkdir(parents=True, exist_ok=True)
                    file = f"{shot_id}/pose-{len(poses)+1:03d}.webp"
                    image.save(library / file, quality=87, method=3)
                poses.append({
                    "file": file, "shot_frame": frame, "reel_frame": start+frame,
                    "timecode": stamp(start+frame),
                    "frames_until_next_pose_or_cut": intervals[frame]-frame,
                })
            if process:
                process.stdin.write(image.tobytes())
    finally:
        if process:
            process.stdin.close()
            returncode = process.wait()
            if returncode:
                raise subprocess.CalledProcessError(returncode, process.args)
    print(f"{shot_id} {stamp(start)}–{stamp(end)} · {len(poses)} poses", flush=True)
    return {
        "id": shot_id, "title": title, "start_frame": start, "end_frame": end,
        "start_timecode": stamp(start), "end_timecode": stamp(end), "new_shot": False,
        "beat": action, "source_plates": sources, "clip_file": clip.name, "poses": poses,
    }


def assemble(shots, poses_only):
    index = {
        "version": VERSION, "reel": "R02 · The Answer", "fps": FPS,
        "frame_size": list(SIZE), "delivery_size": list(DELIVERY),
        "frame_range_convention": "Start included, end excluded. Pose intervals include in-betweens and holds.",
        "reference_slideshow": "../../reels/current/reel-02-the-answer.mp4",
        "pose_count": sum(len(shot["poses"]) for shot in shots),
        "frame_count": shots[-1]["end_frame"], "audio": False, "captions": False,
        "shots": shots,
    }
    (LIBRARY / "shot-index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")
    if not poses_only:
        concat = OUT / "shots.txt"
        concat.write_text("".join(f"file 'shots/{shot['clip_file']}'\n" for shot in shots))
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                        "-i", str(concat), "-c", "copy", "-movflags", "+faststart",
                        str(OUT / "reel-02-the-answer-motion-v1-clean-silent.mp4")], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--poses-only", action="store_true", help="Write review poses and the shot index without encoding")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "shots").mkdir(exist_ok=True)
    LIBRARY.mkdir(parents=True, exist_ok=True)
    shots = [render_shot(shot, start, end, args.poses_only) for shot, start, end in studio_cuts()]
    assemble(shots, args.poses_only)


if __name__ == "__main__":
    main()
