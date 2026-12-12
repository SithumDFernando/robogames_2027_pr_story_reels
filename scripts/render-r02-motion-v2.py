#!/usr/bin/env python3
"""Render the Reel 02 review retakes and assemble them with the v1 picture."""
import importlib.util
import json
import math
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("r02_motion", Path(__file__).with_name("render-r02-motion.py"))
motion = importlib.util.module_from_spec(spec)
spec.loader.exec_module(motion)
ROOT = motion.ROOT
VERSION = "r02-motion-v2"
OUT = ROOT / "out" / VERSION
LIBRARY = ROOT / "keyframes" / VERSION


def avenue():
    picture = motion.plate("S01-SH02")
    width, height = picture.size

    def render(t):
        scale = 1 + 0.105 * motion.ease(-0.27, 3.25, t)
        inverse = 1 / scale
        return picture.transform(picture.size, Image.Transform.AFFINE,
                                 (inverse, 0, 0.50*width*(1-inverse),
                                  0, inverse, 0.46*height*(1-inverse)), motion.BICUBIC)

    return render


def reply():
    # The closing plate gives the outgoing shot a clean sky. Retain its
    # corner echo only on the later editorial card.
    sky = motion.plate("END")
    corner = motion.region([(327, 33, 28, 22)], 7)
    patch = sky.crop(motion.scaled((289, 66, 360, 130)))
    sky.paste(patch, motion.scaled((289, 2)), corner.crop(motion.scaled((289, 2, 360, 66))))

    source = motion.plate("S06-SH01")
    bounds = motion.scaled((13, 98, 351, 428))
    pixels = np.asarray(source.crop(bounds), dtype=np.float32)
    red, _, blue = np.moveaxis(pixels, 2, 0)
    warm = np.clip((red-blue-12)/38, 0, 1)
    core = Image.new("L", warm.shape[::-1])
    ImageDraw.Draw(core).ellipse(motion.scaled((82, 138, 256, 239)), fill=255)
    soft_core = np.asarray(core.filter(ImageFilter.GaussianBlur(10)), dtype=np.float32) / 255
    orbit = Image.fromarray((pixels*warm[..., None]*(1-soft_core[..., None])).astype(np.uint8))

    def position(t):
        travel = min(1, max(0, (t-3.36)/4.18)) ** 1.23
        return 182 + 242*travel, 263 - 228*travel - 3*travel*travel

    def render(t):
        if t >= 7.52:
            return sky
        frame = sky.copy()
        x, y = position(t)
        gathering = motion.ease(0.30, 3.35, t)
        remaining_orbit = 1-motion.ease(0.88, 3.58, t)
        if remaining_orbit > 0:
            coil = orbit.rotate(15*t, motion.BICUBIC)
            size = tuple(round(dim*(1-0.69*gathering)) for dim in coil.size)
            coil = motion.gain(coil.resize(size, Image.Resampling.LANCZOS), 1.10*remaining_orbit)
            cx, cy = motion.scaled((182, 263))
            area = (cx-size[0]//2, cy-size[1]//2, cx-size[0]//2+size[0], cy-size[1]//2+size[1])
            frame.paste(ImageChops.add(frame.crop(area), coil), area[:2])

        sent = motion.ease(3.30, 6.95, t)
        ignition = motion.hit(t, 3.53, 0.27)
        radius = 1.9+1.25*gathering+1.2*ignition-1.5*sent
        strength = 0.84+0.15*motion.wave(t, 1.45)+0.65*ignition
        lines = motion.blank()
        draw = ImageDraw.Draw(lines)
        direction = (0.72, -0.69)
        normal = (0.69, 0.72)

        # Draw a single train of wavefronts behind the carrier. Each front
        # shares its direction of travel and drops in brightness with distance.
        broadcast = motion.ease(2.41, 3.57, t) * (1-motion.ease(6.73, 7.49, t))
        for i in range(3):
            lag = 0.23+0.18*i
            lx, ly = position(t-lag)
            breadth = (14+13*i)*(1-0.43*sent)
            depth = (8+7*i)*(1-0.38*sent)
            x0, y0 = lx-direction[0]*depth, ly-direction[1]*depth
            curve = []
            for k in range(25):
                angle = math.pi*(k/24-0.5)
                side = breadth*math.sin(angle)
                back = depth*math.cos(angle)
                curve.append((x0+side*normal[0]-back*direction[0], y0+side*normal[1]-back*direction[1]))
            amplitude = broadcast*(0.88-0.18*i)*(1-0.37*sent)*(0.87+0.13*motion.wave(t, 1.4, -i*0.15))
            draw.line(motion.points(curve), fill=motion.tint((255, 183, 69), amplitude), width=2)

        if -40 < x < 400 and -30 < y < 670:
            motion.colored_light(frame, (255, 140, 38), x, y, 10+4*ignition, 9+4*ignition, strength*0.55)
            draw.ellipse(motion.scaled((x-radius*2, y-radius*2, x+radius*2, y+radius*2)),
                         fill=motion.tint((255, 151, 42), 0.89*strength))
            draw.ellipse(motion.scaled((x-radius, y-radius, x+radius, y+radius)), fill=(255, 235, 166))
        return motion.composite_glow(frame, lines)

    return render


def end_card():
    manifest = json.loads((ROOT / "review" / "manifest.json").read_text())
    entry = next(shot for shot in manifest["shots"] if shot["shot_id"] == "R02-END")
    headline, question, note = entry["scene_overlay"].split(" / ")
    first, second = headline.rsplit(" ", 1)
    plate = motion.plate("END")
    ink = ImageDraw.Draw(plate)
    headline_font = ImageFont.truetype("DejaVuSans-Bold.ttf", 55)
    question_font = ImageFont.truetype("DejaVuSans-Bold.ttf", 33)
    note_font = ImageFont.truetype("DejaVuSans.ttf", 27)
    ink.multiline_text((360, 552), f"{first}\n{second}", anchor="mm", align="center",
                       spacing=9, fill=(247, 240, 224), font=headline_font)
    ink.text((360, 655), question, anchor="mm", font=question_font, fill=(244, 196, 119))
    ink.text((360, 709), note, anchor="mm", font=note_font, fill=(211, 218, 223))
    return lambda _t: plate


def main():
    base = json.loads((motion.LIBRARY / "shot-index.json").read_text())
    if any(not (motion.OUT / "shots" / shot["clip_file"]).is_file() for shot in base["shots"]):
        subprocess.run([sys.executable, str(Path(motion.__file__))], check=True)
    OUT.joinpath("shots").mkdir(parents=True, exist_ok=True)
    LIBRARY.mkdir(parents=True, exist_ok=True)
    send = reply()
    retakes = {
        "R02-S01-SH02": (avenue(), "Slow push in on the original avenue painting. Figures and props hold their source poses."),
        "R02-S06-SH01": (send, "Gold folds into a compact carrier, flares, and starts its departure."),
        "R02-S06-SH02": (lambda t: send(t+4), "The gold carrier and its wavefronts recede diagonally out of frame."),
        "R02-END": (end_card(), "The scripted invitation holds on the original closing artwork."),
    }
    shots = []
    clips = []
    for previous in base["shots"]:
        shot_id = previous["id"]
        if shot_id in retakes:
            draw_frame, beat = retakes[shot_id]
            shot = motion.render_shot(shot_id[4:], previous["start_frame"], previous["end_frame"],
                                      False, library=LIBRARY, output=OUT, draw_frame=draw_frame)
            shot["beat"] = beat
            if shot_id.startswith("R02-S06"):
                shot["source_plates"] = ["../R02-S06-SH01_v001.png", "../R02-END_v001.png"]
            clip = OUT / "shots" / shot["clip_file"]
        else:
            shot = previous
            for pose in shot["poses"]:
                pose["file"] = f"../{motion.VERSION}/{pose['file']}"
            clip = motion.OUT / "shots" / shot["clip_file"]
        shot["revised_in_v2"] = shot_id in retakes
        clips.append(os.path.relpath(clip, OUT))
        shots.append(shot)

    base.update(version=VERSION, shots=shots, editorial_end_card=True,
                pose_count=sum(len(shot["poses"]) for shot in shots))
    (LIBRARY / "shot-index.json").write_text(json.dumps(base, indent=2, ensure_ascii=False) + "\n")
    concat = OUT / "shots.txt"
    concat.write_text("".join(f"file '{clip}'\n" for clip in clips))
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", str(concat), "-c", "copy", "-movflags", "+faststart",
                    str(OUT / "reel-02-the-answer-motion-v2-silent.mp4")], check=True)


if __name__ == "__main__":
    main()
