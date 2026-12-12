#!/usr/bin/env python3
"""Composite the Reel 04 motion draft from the original production plates."""

import argparse
import json
import math
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import distance_transform_edt

ROOT = Path(__file__).resolve().parents[1]
VERSION = "r04-motion-v1"
POSES = ROOT / "keyframes" / VERSION
OUT = ROOT / "out" / VERSION
FPS = 30
SCALE = 3
SIZE = (1080, 1920)
EXPORT = "reel-04-the-first-challenge-motion-v1-silent.mp4"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
RGB = Image.Resampling.BICUBIC
GOLD = (255, 177, 73)
GREEN = (95, 247, 125)


def pixels(coords):
    return tuple(round(value * SCALE) for value in coords)


def ease(t, start, end):
    x = min(1, max(0, (t - start) / (end - start)))
    return x * x * (3 - 2 * x)


def bump(t, start, crest, end):
    return ease(t, start, crest) * (1 - ease(t, crest, end))


def track(t, keys):
    """Interpolate the authored staging poses with eased joint travel."""
    for (start, begin), (end, finish) in zip(keys, keys[1:]):
        if t <= end:
            mix = ease(t, start, end)
            return tuple(a + (b-a)*mix for a, b in zip(begin, finish))
    return keys[-1][1]


class Rig:
    """Warp only the outlined painted subject and expose a fixed backing plate."""

    def __init__(self, plate, outline, controls, anchor=None):
        xs, ys = zip(*outline)
        self.crop = (max(0, min(xs)-28), max(0, min(ys)-28),
                     min(360, max(xs)+28), min(640, max(ys)+28))
        x0, y0, x1, y1 = self.crop
        self.box = pixels(self.crop)
        self.anchor = anchor or ((min(xs)+max(xs))/2, max(ys))
        tile = plate.crop(self.box)
        hard = Image.new("L", tile.size)
        ImageDraw.Draw(hard).polygon([pixels((x-x0, y-y0)) for x, y in outline], fill=255)
        self.mask = hard.filter(ImageFilter.GaussianBlur(1.25))
        self.layer = tile.convert("RGBA")
        self.layer.putalpha(self.mask)
        # Recover the thin exposed strip from neighboring paint. All original
        # architecture outside the subject matte stays at the source pixels.
        cut = np.asarray(hard.filter(ImageFilter.MaxFilter(11))) > 0
        nearest = distance_transform_edt(cut, return_distances=False, return_indices=True)
        self.back = Image.fromarray(np.asarray(tile)[tuple(nearest)]).filter(
            ImageFilter.GaussianBlur(3.6)
        )
        self.cells = []
        xs = [*range(x0, x1, 7), x1]
        ys = [*range(y0, y1, 7), y1]
        for top, bottom in zip(ys, ys[1:]):
            for left, right in zip(xs, xs[1:]):
                self.cells.append((
                    pixels((left-x0, top-y0, right-x0, bottom-y0)),
                    [(x, y, [max(0.0, 1-((x-cx)/rx)**2-((y-cy)/ry)**2)**2
                             for cx, cy, rx, ry in controls])
                     for x, y in ((left, top), (left, bottom), (right, bottom), (right, top))]
                ))

    def recover_floor(self, plate, box, below):
        """Borrow adjacent painted floor for the exposed sole and shadow edge."""
        x, y, right, bottom = box
        patch = plate.crop(pixels((x, y+below, right, bottom+below)))
        patch = patch.filter(ImageFilter.GaussianBlur(3))
        mask = Image.new("L", patch.size)
        for row in range(patch.height):
            amount = ease(row, 0, 25) * (1-ease(row, patch.height-14, patch.height))
            mask.paste(round(255*amount), (0,row,patch.width,row+1))
        self.back.paste(patch, (x*SCALE-self.box[0], y*SCALE-self.box[1]), mask)

    def paint(self, picture, offsets, root=(0, 0, 1)):
        sx, sy, scale = root
        if root == (0, 0, 1) and not any(dx or dy for dx, dy in offsets):
            return
        x0, y0, _, _ = self.crop
        ax, ay = self.anchor
        mesh = []
        for box, points in self.cells:
            quad = []
            for x, y, weights in points:
                dx = sum(weight*offset[0] for weight, offset in zip(weights, offsets))
                dy = sum(weight*offset[1] for weight, offset in zip(weights, offsets))
                quad.extend(((ax + (x-ax-sx-dx)/scale - x0)*SCALE,
                             (ay + (y-ay-sy-dy)/scale - y0)*SCALE))
            mesh.append((box, quad))
        rgba = self.layer.transform(self.layer.size, Image.Transform.MESH, mesh, RGB)
        moved = rgba.getchannel("A")
        # The replacement is needed only where this pose uncovers the backing.
        exposed = ImageChops.subtract(self.mask, moved)
        picture.paste(self.back, self.box[:2], exposed)
        picture.paste(rgba, self.box[:2], moved)


@lru_cache(maxsize=96)
def soft_mask(rx, ry):
    return Image.fromarray(np.uint8(255*np.exp(-3.7*(
        np.linspace(-1, 1, 2*ry+1)[:, None]**2 + np.linspace(-1, 1, 2*rx+1)**2
    ))))


def light(picture, center, radius, color, amount, shade=False):
    x, y = pixels(center)
    rx, ry = pixels(radius)
    left, top = x-rx, y-ry
    box = (max(0, left), max(0, top), min(SIZE[0], x+rx+1), min(SIZE[1], y+ry+1))
    mask = soft_mask(rx, ry).crop((box[0]-left, box[1]-top, box[2]-left, box[3]-top))
    mask = mask.point([round(i * min(1, max(0, amount))) for i in range(256)])
    tile = picture.crop(box)
    if shade:
        target = Image.new("RGB", tile.size, color)
    else:
        target = ImageChops.screen(tile, Image.new("RGB", tile.size, color))
    picture.paste(target, box[:2], mask)


def reframe(picture, x, y, zoom):
    half_w, half_h = 180 / zoom, 320 / zoom
    box = pixels((x-half_w, y-half_h, x+half_w, y+half_h))
    return picture.transform(SIZE, Image.Transform.EXTENT, box, RGB)


def sparks(picture, t, x, y, start, radius, phase):
    age = t-start
    if age < 0 or age > 1.32:
        return
    progress = 1-math.exp(-3.2*age)
    fade = (1 - ease(age, .10, 1.32)) * ease(age, 0, .075)
    if fade <= 0:
        return
    light(picture, (x, y+3*age), (23, 22), GOLD, fade*.43)
    l, u = x-radius-5, y-radius-5
    tile = Image.new("RGB", pixels((2*radius+10, 2*radius+22)))
    draw = ImageDraw.Draw(tile)
    for i in range(30):
        theta = math.tau*i/30+phase+.035*math.sin(i*13)
        spread = radius*(.72+.26*math.sin(i*19.73)**2)*progress
        tail = max(0, spread-(2+8*fade))
        dx, dy = math.cos(theta), math.sin(theta)
        ox, oy = x-l, y-u+7*age*age
        color = tuple(round(c*fade*(.62+.38*math.sin(i*4+age*17)**2)) for c in GOLD)
        draw.line([pixels((ox+dx*tail, oy+dy*tail)), pixels((ox+dx*spread, oy+dy*spread))],
                  fill=color, width=max(1, round(2.4*fade)))
    x0, y0 = pixels((l, u))
    area = (max(0, x0), max(0, y0), min(SIZE[0], x0+tile.width), min(SIZE[1], y0+tile.height))
    tile = tile.crop((area[0]-x0, area[1]-y0, area[2]-x0, area[3]-y0))
    glow = tile.filter(ImageFilter.GaussianBlur(4))
    picture.paste(ImageChops.screen(picture.crop(area), ImageChops.add(tile, glow)), area[:2])


# Polygon and control coordinates are measured on a 360 × 640 reference
# of each original plate. A control is (center x/y, falloff radii x/y).
FIST = [(63,185),(119,183),(140,208),(150,227),(182,245),(216,273),(245,302),
        (246,323),(232,362),(200,383),(165,399),(126,397),(105,382),(91,365),
        (82,337),(92,304),(81,257),(70,225)]
BOOT = [(8,264),(92,285),(112,326),(123,353),(150,375),(184,399),(207,448),
        (209,487),(198,493),(122,495),(7,483),(0,461),(0,300)]
SEATED_A = [(70,269),(67,241),(69,210),(87,174),(119,155),(149,150),(181,160),
            (197,178),(207,209),(211,240),(199,267),(176,280),(111,279),
            (91,296),(78,297)]
SEATED_B = [(43,293),(39,273),(48,237),(40,219),(44,190),(62,157),(92,136),
            (121,127),(152,133),(186,148),(198,173),(218,209),(227,247),
            (215,268),(191,281),(94,285),(77,306),(53,313)]
RAVE_FIST = [(201,313),(212,295),(221,279),(222,268),(231,266),(245,269),
             (258,283),(263,295),(257,319),(236,339),(217,343),(205,337)]
RAVE_UP = [(74,278),(70,249),(70,220),(80,183),(102,161),(133,149),(160,150),
           (185,158),(199,181),(204,211),(210,246),(201,269),(181,285),
           (198,301),(224,284),(228,262),(246,257),(261,274),(264,293),
           (251,319),(232,332),(209,331),(194,317),(187,342),(200,363),
           (222,376),(232,397),(234,420),(248,426),(267,445),(278,466),
           (271,480),(234,484),(188,480),(177,467),(182,441),(188,416),
           (184,394),(163,381),(147,375),(140,402),(136,428),(122,443),
           (150,468),(160,483),(154,495),(105,500),(70,494),(66,478),
           (75,441),(90,421),(99,388),(106,346),(101,335),(95,353),(93,376),
           (85,398),(71,397),(61,385),(60,361),(70,334),(80,302),(91,287)]
LEAD = [(54,342),(82,332),(112,343),(131,360),(134,386),(121,407),(125,430),
        (114,455),(96,471),(84,471),(80,453),(80,432),(69,419),(56,400)]
FRONT_FOOT = [(148,307),(195,310),(206,344),(224,359),(225,385),(213,411),
              (228,428),(241,460),(252,462),(259,474),(260,487),
              (256,494),(241,502),(225,505),(203,506),(172,509),
              (150,507),(142,503),(142,491),(143,478),(150,473),
              (149,464),(143,457),(142,446),(146,432),(143,417),
              (143,388),(132,373),(132,353)]
REAR = [(130,220),(141,208),(155,200),(161,192),(176,189),(193,189),
        (201,193),(209,200),(219,207),(227,217),(231,226),(236,232),
        (239,242),(240,254),(238,263),(240,285),(242,303),(241,312),
        (237,315),(229,310),(225,300),(222,284),(215,290),(200,297),
        (209,308),(221,313),(234,332),(245,348),(254,369),(250,384),(240,390),
        (222,386),(215,370),(213,354),(211,376),(217,393),(214,416),(222,450),
        (224,474),(228,504),(225,513),(163,516),(154,507),(153,482),(127,478),
        (122,465),(123,438),(126,413),(134,394),(132,362),(143,337),(132,327),
        (119,342),(110,359),(101,366),(103,384),(98,399),(87,405),(76,401),
        (74,389),(78,366),(84,350),(102,320),(119,308),(127,296),(133,288),
        (136,280),(133,275),(125,296),(114,309),(109,309),(103,305),
        (104,297),(110,282),(118,263),(117,253),(117,244),(120,235),
        (129,229)]
THRESHOLD = [(150,339),(160,323),(179,315),(194,320),(207,329),(211,348),
             (216,375),(207,379),(215,396),(219,410),(218,418),(210,422),
             (204,417),(198,417),(202,437),(202,451),(207,473),(207,484),
             (200,490),(179,487),(173,481),(171,469),(160,470),(155,464),
             (157,442),(163,419),(155,414),(148,427),(136,431),(129,424),
             (130,410),(134,397),(146,388),(151,376),(145,375),(146,354)]
WIDE = [(73,313),(82,300),(103,295),(116,299),(128,311),(130,330),(137,349),
        (143,356),(154,363),(161,375),(155,386),(143,390),(131,382),(132,392),
        (146,406),(151,420),(154,433),(151,440),(128,442),(117,436),(117,429),
        (125,414),(116,401),(105,395),(96,395),(89,407),(84,422),(72,432),
        (54,433),(45,426),(50,414),(61,403),(68,388),(80,376),(74,370),
        (64,382),(56,380),(51,371),(55,359),(68,351),(77,343)]
READY = [(47,263),(58,228),(71,203),(94,173),(125,163),(152,166),(176,179),
         (191,203),(197,225),(195,250),(185,270),(176,294),(165,305),(168,322),
         (186,328),(205,333),(221,339),(222,352),(216,369),(204,378),(190,376),
         (184,389),(197,408),(204,429),(209,446),(219,454),(239,470),(246,482),
         (240,491),(198,495),(164,493),(140,491),(134,481),(139,464),(149,450),
         (144,424),(142,405),(132,406),(118,421),(100,435),(93,469),(104,487),
         (113,509),(118,524),(112,535),(82,542),(44,541),(16,535),(6,525),
         (7,508),(17,485),(24,452),(37,431),(49,416),(63,392),(68,376),
         (47,369),(32,355),(21,342),(19,327),(24,314),(40,304),(57,296),
         (68,279),(72,267),(60,278),(47,284),(36,284),(31,278)]

# Each performance specifies the pose values at its anticipation, plant,
# weight transfer and recovery. Foot offsets are held at zero while planted.
GAIT = [
    (0, (0, 0, 0, 0, 0)),
    (.25, (-2, 0, 2, 0, 0)),
    (.56, (-4, -4, 3, 3, -1)),
    (.86, (3, -10, -2, 6, -2)),
    (1.13, (6, 0, -5, 9, 2)),
    (1.28, (3, 1, -4, 4, 4)),
    (1.55, (0, 0, 0, 0, 0)),
    (1.83, (-4, 1, 3, -4, 2)),
    (2.11, (-5, 2, 5, -11, -1)),
    (2.44, (-2, 0, 1, -5, -2)),
    (2.73, (0, 0, 0, 0, 3)),
    (2.91, (0, 0, 0, 0, 4)),
    (3.28, (0, 0, 0, 0, 0)),
]


def boot_contact(picture, t, center, timing, radius):
    strength = bump(t, timing-.09, timing, timing+.32)
    light(picture, center, radius, (30, 15, 12), .52*strength, shade=True)


def make_renderer(shot, plate):
    if shot == "S01-SH01":
        def render(picture, t):
            for x, y, start, size, phase in ((149,109,.04,30,.2), (78,72,.70,44,.37),
                                             (305,56,1.72,37,.2), (197,51,2.97,63,.44)):
                sparks(picture, t, x, y, start, size, phase)
            light(picture, (162,258), (138,56), GOLD, .13*bump(t, 2.96, 3.31, 3.95))
            return reframe(picture, 180, 320, 1+.027*ease(t, 0, 4))
    elif shot == "S01-SH02":
        crowd = Rig(plate, [(36,432),(38,414),(44,408),(52,406),(55,394),(62,390),
                            (68,394),(70,406),(79,409),(84,427),(86,450),(83,465),
                            (78,464),(76,481),(69,499),(66,516),(54,516),(51,501),
                            (48,488),(46,467),(41,463),(35,456)], [(59,478,25,38),
                                                                  (57,416,34,53)])
        def render(picture, t):
            step = math.sin(math.tau*.83*t)
            crowd.paint(picture, [(1.8*step, -3.4*max(0,step)), (1.8*step, 1.8*abs(step))],
                        (0, 4*ease(t,0,3), 1+.035*ease(t,0,3)))
            light(picture, (179+45*math.sin(t*1.3), 387), (130,72), GOLD,
                  .12+.09*math.sin(t*2)**2)
            sparks(picture, t, 188, 47, 2.47, 61, .11)
            return picture
    elif shot == "S02-SH01":
        hand = Rig(plate, FIST, [(166,301,78,99), (159,371,88,56)])
        def render(picture, t):
            clench = ease(t,.35,1.05)
            seat = bump(t,.98,1.11,1.45)
            hand.paint(picture, [(4*(1-clench), 3*(1-clench)),
                                 (-6*(1-clench), 12*(1-clench)-1.8*seat)])
            light(picture, (206,306), (47,51), GOLD, .16*seat)
            return picture
    elif shot == "S02-SH02":
        boot = Rig(plate, BOOT, [(123,430,165,130), (72,353,124,89)])
        def render(picture, t):
            lift = bump(t,0,.32,.97)
            load = bump(t,.92,1.06,1.43)
            boot_contact(picture, t, (109,493), .97, (107,21))
            boot.paint(picture, [(12*lift, -23*lift), (-5*lift, 3*load)])
            return reframe(picture, 180, 330, 1.04+.025*ease(t,0,2))
    elif shot == "S02-SH03":
        shoulder = Rig(plate, [(241,211),(251,193),(269,191),(287,205),(292,223),
                               (282,245),(280,259),(292,267),(319,264),(324,275),
                               (340,278),(340,287),(310,293),(281,289),(261,273),
                               (244,256),(234,235)], [(260,218,38,50), (310,277,46,30)])
        def render(picture, t):
            shift = bump(t,.38,1.08,1.83)
            shoulder.paint(picture, [(2*shift, -4*shift), (8*shift, -4*shift)])
            light(picture, (72+200*ease(t,.2,2.8),280), (96,99), GOLD, .14)
            return picture
    elif shot in ("S03-SH01", "S03-SH02"):
        wide = shot.endswith("01")
        head = Rig(plate, SEATED_A if wide else SEATED_B,
                   [(138,209,96,111)] if wide else [(127,195,110,137)])
        center = (250,219) if wide else (263,155)
        def render(picture, t):
            if wide:
                notice = ease(t,3.35,4.6)
                head.paint(picture, [(-2+4*notice, 5-9*notice)])
                pulse = .13+.39*bump(t,2.85,3.30,4.28)+.28*bump(t,4.15,4.52,5)
            else:
                notice = ease(t,.18,1.45)
                head.paint(picture, [(4*notice, -6*notice)])
                pulse = .12+.49*bump(t,0,.72,1.72)+.20*bump(t,2.4,2.8,3.8)
                light(picture, (204,190), (40,45), GREEN, pulse*.35)
            light(picture, center, (28,35), GREEN, pulse)
            if wide:
                return picture
            return reframe(picture, 166, 224, 1.78+.06*ease(t,0,4))
    elif shot == "S04-SH01":
        hand = Rig(plate, RAVE_FIST, [(240,284,36,38),(231,317,38,39)])
        def render(picture, t):
            close = ease(t,.45,1.77)
            load = bump(t,1.68,1.84,2.16)
            hand.paint(picture, [(5*(1-close), 14*(1-close)-2*load),
                                 (-4*(1-close)+2*load, 8*(1-close))])
            return reframe(picture, 202, 335-8*ease(t,1.8,4), 1.85)
    elif shot == "S04-SH02":
        hero = Rig(plate, RAVE_UP, [(154,235,102,133),(151,337,109,126),(241,286,38,54)])
        def render(picture, t):
            rise = ease(t,.05,1.18)
            turn = ease(t,1.52,2.84)
            hero.paint(picture, [(6*turn, 11*(1-rise)-3*turn),
                                 (4*turn, 8*(1-rise)), (-11*turn, 4*turn)])
            light(picture, (335,343), (85,145), GOLD, .22*ease(t,1.38,3.35))
            return picture
    elif shot == "S05-SH01":
        front = Rig(plate, FRONT_FOOT, [(199,476,87,81),(179,400,49,76)])
        back = Rig(plate, LEAD, [(97,445,49,54)])
        front.recover_floor(plate, (136,472,268,515), 31)
        back.recover_floor(plate, (72,447,124,478), 21)
        def render(picture, t):
            travel = bump(t,.11,.68,1.18)
            swap = bump(t,1.52,2.09,2.66)
            load = bump(t,1.16,1.28,1.50)
            boot_contact(picture, t, (202,505), 1.18, (73,19))
            boot_contact(picture, t, (100,465), 2.66, (43,17))
            back.paint(picture, [(10*swap, -19*swap)])
            front.paint(picture, [(11*travel, -23*travel), (-4*travel, 4*load)])
            return reframe(picture, 174+9*ease(t,.1,3.7), 433-6*ease(t,.1,3.7), 1.62)
    elif shot in ("S05-SH02", "S05-SH03"):
        rear = shot.endswith("02")
        if rear:
            hero = Rig(plate, REAR, [(191,489,43,69), (138,460,32,61), (165,283,93,134),
                                    (94,369,32,56), (236,365,32,56)], (176,503))
        else:
            hero = Rig(plate, THRESHOLD, [(187,475,25,42), (164,451,19,43),
                                         (176,354,43,61), (140,410,21,32),
                                         (210,408,21,31)], (178,484))
        if rear:
            hero.recover_floor(plate, (116,477,231,522), 20)
        else:
            hero.recover_floor(plate, (147,455,214,495), 30)

        def render(picture, t):
            fx, fy, bx, by, weight = track(t, GAIT)
            # Advance during the two swing phases, with a short pause on
            # each plant. This keeps the entry from reading as a slow slide.
            move = .50*ease(t,.45,1.13)+.50*ease(t,1.83,2.73)
            if rear:
                boot_contact(picture, t, (185,512-8*move), 1.13, (51,17))
                boot_contact(picture, t, (136,478-8*move), 2.73, (39,14))
                hero.paint(picture, [(fx,fy), (bx,by), (fx*.55, weight),
                                     (-fx*.6,-fy*.55), (-bx*.6,-by*.55)],
                           (3*move, -7*move, 1.012-.055*move))
                light(picture, (193+3*move, 518-7*move), (34,14),
                      (25,13,8), .28*move, shade=True)
            else:
                finish = ease(t,2.72,3.74)
                boot_contact(picture, t, (187,487-14*move), 1.13, (32,11))
                boot_contact(picture, t, (160,470-14*move), 2.73, (23,10))
                hero.paint(picture, [(fx*.7,fy*.78), (bx*.65,by*.74), (fx*.36,weight*.8),
                                     (-fx*.47,-fy*.35), (-bx*.46,-by*.36)],
                           (4*move, -12*move-3*finish, 1.04-.125*move))
                light(picture, (190+4*move, 492-12*move-3*finish), (19,14),
                      (42,22,15), .36*move, shade=True)
                light(picture, (183,377), (153,125), GOLD,
                      .15*ease(t,.45,2.15)+.46*ease(t,3.6,4))
            return picture
    elif shot == "S06-SH01":
        hero = Rig(plate, WIDE, [(104,336,63,67),(134,371,37,37),(60,359,25,37)])
        other = Rig(plate, [(166,275),(171,268),(177,259),(185,258),(191,263),
                            (193,270),(200,279),(198,291),(193,291),(188,284),
                            (191,293),(199,304),(193,307),(187,303),(182,291),
                            (178,291),(175,304),(169,307),(164,305),(167,297),
                            (171,288),(166,292),(162,287)], [(180,278,24,28)])
        def render(picture, t):
            assess = ease(t,.35,1.21)
            brace = ease(t,1.40,2.48)
            hero.paint(picture, [(-3*(1-assess)+3*brace, -5*(1-brace)),
                                 (-4*(1-brace), 4*(1-brace)), (1.8*assess,-2*brace)])
            other.paint(picture, [(2*ease(t,1.06,1.58), -2+3.2*ease(t,1.28,2.10))])
            return picture
    elif shot == "S06-SH02":
        hero = Rig(plate, READY, [(135,242,99,122), (112,329,112,123),
                                 (55,502,62,64),(194,473,61,47),
                                 (64,340,52,61), (192,355,47,50)])
        def render(picture, t):
            dx, hip, foot, lift, arms = track(t, [
                (0, (-4,-10,15,0,-7)), (.38, (-6,-12,15,0,-9)),
                (.73, (-7,-13,12,-12,-10)), (1.10, (0,1,0,0,3)),
                (1.28, (4,7,0,0,2)), (1.63, (1,2,0,0,-1)),
                (2.01, (0,0,0,0,0)), (3, (0,0,0,0,0)),
            ])
            boot_contact(picture, t, (58,534), 1.10, (73,19))
            hero.paint(picture, [(dx,hip), (dx*.8,hip*.8), (foot,lift),
                                 (0,0), (arms,hip*.3), (-arms*.55,hip*.33)])
            return picture
    elif shot == "S06-SH03":
        def render(picture, t):
            seconds = min(2, int(t))
            strike = bump(t-seconds, -.04, .04, .42)
            light(picture, (234,187), (64,23), GOLD, .44*strike)
            draw = ImageDraw.Draw(picture)
            draw.text(pixels((180,478)), str(3-seconds), anchor="mm",
                      font=card_font(57), fill=(255, 239, 216))
            return picture
    else:
        def render(picture, t):
            draw = ImageDraw.Draw(picture)
            for y, text in ((305,"THE CHALLENGE"), (338,"BEGINS")):
                draw.text(pixels((180,y)), text, anchor="mm",
                          font=card_font(26), fill=(255, 240, 222))
            return picture
    return lambda t: render(plate.copy(), t)


@lru_cache(maxsize=4)
def card_font(size):
    return ImageFont.truetype(FONT, size*SCALE)


# Relative frame numbers name the poses most useful to inspect at each cut.
# The intermediate samples are recorded in the same frame timebase.
BEATS = {
    "S01-SH01": ("The tournament opens over the bronze city.", {3:"first burst", 99:"final burst"}),
    "S01-SH02": ("Spectators move toward the open stadium.", {30:"foreground step", 81:"firework out"}),
    "S02-SH01": ("An anonymous competitor closes a graphite fist.", {11:"anticipation", 32:"knuckles close", 43:"settle"}),
    "S02-SH02": ("Graphite boot lifts, plants and takes weight.", {10:"heel lift", 29:"contact", 34:"compression", 46:"settle"}),
    "S02-SH03": ("Anonymous competitors make final preparations.", {33:"reach at rack"}),
    "S03-SH01": ("Rave sits quietly. The green distress display brightens before he looks up.", {88:"distress display", 129:"looks up"}),
    "S03-SH02": ("The green reflection catches Rave’s visor as he focuses.", {22:"reflection crest", 45:"focused hold"}),
    "S04-SH01": ("Rave’s hand closes, making the decision visible.", {14:"relaxed fingers", 53:"fist closes", 62:"settle"}),
    "S04-SH02": ("Rave finishes rising and turns toward the lit tunnel.", {36:"rise complete", 65:"turn toward door", 87:"ready to leave"}),
    "S05-SH01": ("Low insert ties Rave’s forward motion to two distinct boot plants.", {4:"weight back", 20:"lead boot swing", 35:"lead contact", 39:"weight transfer", 63:"trail boot swing", 80:"trail contact", 94:"settle"}),
    "S05-SH02": ("Rear view carries the walk toward the arena along the tunnel axis.", {8:"anticipation", 26:"lead swing", 34:"lead contact", 39:"load", 63:"trail swing", 82:"trail contact", 88:"load", 107:"approach hold"}),
    "S05-SH03": ("Rave clears the threshold and gold light rises before the arena reverse.", {26:"lead swing", 34:"threshold contact", 39:"load", 63:"trail swing", 82:"crossing contact", 88:"load", 115:"light transition"}),
    "S06-SH01": ("The reverse reveals the distance to the anonymous opponent. Both adjust stance.", {35:"Rave assesses", 56:"opponent responds", 76:"wide brace"}),
    "S06-SH02": ("Rave draws his weight back, plants his boot and loads into a ready stance.", {11:"weight back", 22:"boot lifts", 33:"boot contact", 38:"compression", 49:"recovery", 61:"ready hold"}),
    "S06-SH03": ("Editorial 3, 2 and 1 over the visor. Cut away before the first strike.", {0:"3",30:"2",60:"1"}),
    "END": ("Scripted title on the original closing artwork.", {0:"THE CHALLENGE BEGINS"}),
}


def encode(path):
    return subprocess.Popen([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
        "-pixel_format", "rgb24", "-video_size", "1080x1920", "-framerate", str(FPS),
        "-i", "-", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-threads", "4", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-vf",
        "scale=out_color_matrix=bt709", str(path),
    ], stdin=subprocess.PIPE)


def render_shot(shot, poses_only):
    shot_id = shot["shot_id"]
    name = shot_id.removeprefix("R04-")
    start = round(shot["start_s"]*FPS)
    end = round(shot["end_s"]*FPS)
    count = end-start
    beat, events = BEATS[name]
    step = 8 if name.startswith(("S05","S06-SH02")) else 18
    samples = sorted({0, *range(0,count,step), *events}) if name != "END" else [0]
    folder = POSES / shot_id
    folder.mkdir(parents=True, exist_ok=True)
    plate = Image.open(ROOT / shot["image_path"]).convert("RGB")
    render = make_renderer(name, plate)
    clip = f"{shot_id}.mp4"
    encoder = None if poses_only else encode(OUT / clip)
    poses = []
    try:
        for frame in samples if poses_only else range(count):
            picture = render(frame/FPS)
            if encoder:
                encoder.stdin.write(picture.tobytes())
            if frame in samples:
                path = folder / f"pose-{len(poses)+1:03d}.webp"
                picture.resize((540,960), Image.Resampling.LANCZOS).save(path, quality=89)
                following = (samples+[count])[len(poses)+1]
                pose = {
                    "file": str(path.relative_to(POSES)),
                    "absolute_frame": start+frame,
                    "shot_frame": frame,
                    "frames_until_next_pose_or_cut": following-frame,
                }
                if frame in events:
                    pose["action"] = events[frame]
                poses.append(pose)
    finally:
        if encoder:
            encoder.stdin.close()
            if encoder.wait():
                raise RuntimeError(f"FFmpeg failed for {shot_id}")
    print(f"{shot_id} · frames {start}–{end} · {len(poses)} poses", flush=True)
    return {
        "shot_id": shot_id, "start_frame": start, "end_frame": end, "beat": beat,
        "source_plates": [shot["image_path"]], "poses": poses,
        "clip_file": clip,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--poses-only", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    original = json.loads((ROOT / "review/manifest.json").read_text())
    shots = [render_shot(shot, args.poses_only) for shot in original["shots"]
             if shot["reel"] == "R04"]
    assert shots[0]["start_frame"] == 0
    assert all(left["end_frame"] == right["start_frame"] for left, right in zip(shots, shots[1:]))
    assert shots[-1]["end_frame"] == 1650
    index = {
        "version": VERSION, "reel": "R04", "fps": FPS, "size": list(SIZE),
        "frame_convention": "Zero-based. Starts inclusive, ends exclusive.",
        "frame_count": shots[-1]["end_frame"], "duration_seconds": 55,
        "dialogue_captions": False, "has_audio": False,
        "picture_file": EXPORT, "pose_size": [540,960],
        "pose_count": sum(len(shot["poses"]) for shot in shots),
        "reference_art": [
            "mascot imgs/Rave/Face.png", "mascot imgs/Rave/1st.png",
            "mascot imgs/Rave/symmetrical front facing.png",
            "keyframes/R02-S04-SH01_v001.png", "keyframes/R02-S04-SH02_v001.png",
            "reels/current/reel-04-the-first-challenge.mp4",
        ],
        "ending": "3 / 2 / 1 at frames 1470 / 1500 / 1530. Scripted card from 1560. Approved outro unavailable at this checkpoint.",
        "shots": shots,
    }
    (POSES / "shot-index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False)+"\n")
    if not args.poses_only:
        listing = OUT / "concat.txt"
        listing.write_text("".join(f"file '{shot['clip_file']}'\n" for shot in shots))
        subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat",
                        "-i",str(listing),"-c","copy","-movflags","+faststart",
                        str(OUT / EXPORT)], check=True)


if __name__ == "__main__":
    main()
