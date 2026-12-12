#!/usr/bin/env python3
"""Assemble the RoboGames PR review reels from locked picture and dialogue."""
import argparse
import hashlib
import json
import math
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import ImageFont
from scipy import signal
from scipy.io import wavfile

ROOT = Path(__file__).resolve().parents[1]
RATE = 48000
FPS = 30
CREAM = "F8F4E8"


def load(path):
    return json.loads(path.read_text())


def ffmpeg(*args, capture=False):
    cmd = ["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "info" if capture else "error"]
    return subprocess.run([*cmd, *map(str, args)], cwd=ROOT, check=True, text=True, capture_output=capture)


def clock(seconds):
    cs = round(seconds * 100)
    return f"{cs // 360000}:{cs // 6000 % 60:02}:{cs // 100 % 60:02}.{cs % 100:02}"


def ass_color(rgb):
    return f"&H{rgb[4:6]}{rgb[2:4]}{rgb[0:2]}&"


def ass_event(events, layer, start, end, style, text):
    if clock(start) < clock(end):
        events.append(f"Dialogue: {layer},{clock(start)},{clock(end)},{style},,0,0,0,,{text}")


def wrap_words(words, font):
    def width(line):
        return font.getlength(" ".join(word[0] for word in line))

    if width(words) <= 778:
        return [words]
    candidates = [
        (abs(width(words[:i]) - width(words[i:])), i)
        for i in range(1, len(words))
        if max(width(words[:i]), width(words[i:])) <= 778
    ]
    if not candidates:
        raise ValueError(f"Caption exceeds two lines: {words}")
    split = min(candidates)[1]
    return [words[:split], words[split:]]


def make_captions(edit, output):
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 52)
    accent = ass_color(edit["accent"])
    events = []
    for cue in edit["dialogue"]:
        phrases = cue.get("captions", [])
        for i, words in enumerate(phrases):
            # Word timestamps are source-relative. A caption only spans this selected phrase.
            start = cue["at"] + words[0][1]
            stop = phrases[i + 1][0][1] if i + 1 < len(phrases) else cue["duration"] + 0.12
            end = cue["at"] + min(words[-1][2] + 0.18, stop)
            lines = wrap_words(words, font)
            for row, line in enumerate(lines):
                label = " ".join(x[0] for x in line)
                x, y = 510, 1458 + (row - len(lines) + 1) * 68
                width = math.ceil(font.getlength(label)) + 42
                # A low-opacity plate and outline keep type readable over either world.
                plate = r"{\an7\pos(%d,%d)\p1\bord0\shad0\1c&H171410&\1a&H36&\fad(80,90)}m 9 0 l %d 0 %d 9 %d 56 %d 65 9 65 0 56 0 9" % (
                    x - width // 2, y - 33, width - 9, width, width, width - 9,
                )
                ass_event(events, 0, start, end, "Caption", plate)
                position = r"{\an5\pos(%d,%d)}" % (x, y)
                boundaries = sorted({start, end, *(
                    cue["at"] + w[1] for w in words if start < cue["at"] + w[1] < end
                )})
                for a, b in zip(boundaries, boundaries[1:]):
                    active = max((w[1] for w in words if cue["at"] + w[1] <= a + 0.001), default=-1)
                    text = " ".join(
                        r"{\1c%s}%s{\1c%s}" % (accent, w[0], ass_color(CREAM))
                        if w[1] == active else w[0] for w in line
                    )
                    ass_event(events, 2, a, b, "Caption", position + text)
    duration = edit["frames"] / FPS
    ass_event(events, 2, duration - 1.9, duration - 0.28, "Brand",
              r"{\an5\pos(540,1360)\fad(260,270)\fsp4}RoboGames 2027")
    ass_event(events, 1, duration - 1.9, duration - 0.28, "Brand",
              r"{\an7\pos(510,1318)\p1\bord0\1c%s\fad(260,270)}m 0 0 l 60 0 60 3 0 3" % accent)
    output.write_text("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Caption,DejaVu Sans,52,&H00E8F4F8,&H00E8F4F8,&H00171410,&H80171410,-1,0,0,0,100,100,0,0,1,1.8,0,5,0,0,0,1
Style: Brand,DejaVu Sans,36,&H00E8F4F8,&H00E8F4F8,&H00171410,&H80171410,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(events) + "\n")


def seconds(length):
    return np.arange(round(length * RATE), dtype=np.float32) / RATE


def envelope(t, attack, release):
    return np.minimum(1, t / attack) * np.clip((t[-1] - t) / release, 0, 1)


def filtered(x, low, high):
    return signal.sosfilt(signal.butter(2, [low, high], btype="bandpass", fs=RATE, output="sos"), x).astype("f")


def add(bus, at, wave, level, pan=0):
    start = round(at * RATE)
    end = min(len(bus), start + len(wave))
    if end > start:
        gains = np.sqrt([(1 - pan) / 2, (1 + pan) / 2])
        bus[start:end] += wave[:end-start, None] * (gains * level)


def read_dialogue(cue, inventory):
    path = ROOT / inventory[cue["id"]]["files"]["wav"]["path"]
    rate, raw = wavfile.read(path)
    if rate != RATE or raw.ndim != 1:
        raise ValueError(f"Expected mono 48 kHz source: {path}")
    clean = raw.astype("f") / 2**31
    if abs(len(clean) / RATE - cue["duration"]) > 1 / RATE:
        raise ValueError(f"Duration mismatch: {path}")
    clean = filtered(clean, 85, 9600)
    profile = cue.get("profile", "dry")
    if profile in {"radio", "pa"}:
        lo, hi = (260, 4020) if profile == "radio" else (180, 5450)
        clean = .40 * clean + .65 * filtered(clean, lo, hi)
    rms = np.sqrt(np.mean(clean**2))
    clean *= min(.115 / rms, 4.5)
    clean = .61 * np.tanh(clean / .61)
    return clean


def lay_dialogue(edit, bus, inventory):
    intervals = np.zeros(len(bus), dtype="f")
    placed = []
    for cue in edit["dialogue"]:
        clean = read_dialogue(cue, inventory)
        placements = cue.get("slices", [[cue["at"], 0, cue["duration"]]])
        for at, lo, hi in placements:
            wave = clean[round(lo * RATE):round(hi * RATE)].copy()
            # A tiny taper prevents splice clicks without clipping consonants.
            wave *= envelope(seconds(len(wave) / RATE), .005, .016)
            start = round(at * RATE)
            stop = start + len(wave)
            if stop > len(bus) or (placed and start < placed[-1]):
                raise ValueError(f"Overlapping or out-of-range dialogue placement: {cue['id']}")
            placed.append(stop)
            add(bus, at, wave, 1)
            if cue.get("profile") == "pa":
                add(bus, at + .057, wave, .092, -.30)
                add(bus, at + .105, wave, .048, .32)
            elif cue.get("profile") == "radio":
                add(bus, at + .026, wave, .035, .24)
            lo = max(0, start - round(.12 * RATE))
            hi = min(len(bus), stop + round(.21 * RATE))
            ramp = seconds((hi - lo) / RATE)
            intervals[lo:hi] = np.maximum(intervals[lo:hi], envelope(ramp, .12, .21))
    return intervals


def tone(t, midi, harmonics):
    phase = 2 * np.pi * (440 * 2**((midi - 69) / 12)) * t
    return sum(level * np.sin(phase * harmonic) for harmonic, level in enumerate(harmonics, 1))


def score(edit, bus):
    pico = edit["world"] == "pico"
    chords = [[50, 57, 60, 65], [46, 53, 57, 60], [53, 60, 64, 67], [48, 55, 60, 62]]
    motif = [74, 69, 76] if pico else [62, 65, 69]
    for start, end, level, first in edit["score"]:
        span = seconds(end-start)
        shape = envelope(span, min(.95, (end-start)/3), min(1.25, (end-start)/3))
        section = np.zeros((len(span), 2), dtype="f")
        for bar in range(math.ceil((end-start)/4)):
            offset = bar * 4
            chord = chords[(first + bar) % len(chords)]
            t = seconds(min(4.65, end-start-offset))
            pad = envelope(t, min(.60, t[-1]/3), min(.95, t[-1]/3))
            for voice, note in enumerate(chord):
                w = tone(t, note, [1, .14 if pico else .36, .07, .04])
                w *= pad * (.91 + .09 * np.sin(2 * np.pi * .38 * t + voice))
                add(section, offset, w, .22 if voice else .27, (voice-1.5)*.20)
            spacing = .82 if pico else .60
            for i, note in enumerate(motif):
                at = offset + .22 + spacing * i
                if at >= end-start:
                    break
                t = seconds(1.35 if pico else .80)
                partials = tone(t, note + (chord[0] - 50), [1, .29, .10, .05])
                color = envelope(t, .015 if pico else .055, .22) * np.exp(-t * (2.2 if pico else 1.30))
                add(section, at, partials * color, .30, .18 if i % 2 else -.20)
            if not pico:
                for beat in [0, 1.19, 2.38, 2.97]:
                    t = seconds(.45)
                    drum = np.sin(2*np.pi*(52*t + 5*(1-np.exp(-22*t)))) * np.exp(-t*12)
                    add(section, offset+beat, drum * envelope(t, .013, .09), .29)
        lo = round(start*RATE)
        hi = lo+len(section)
        bus[lo:hi] += section * (shape * level)[:, None]


def ambience(edit, bus, rng):
    for start, end, name, level in edit["spaces"]:
        t = seconds(end-start)
        room = name in {"council", "studio", "locker"}
        crowd = name == "arena"
        band = (165, 2450) if crowd else (100, 640) if room else (155, 1700)
        color = filtered(rng.normal(0, 1, len(t)), *band)
        color *= (1 + .26*np.sin(2*np.pi*.39*t) + .13*np.sin(2*np.pi*.91*t))
        color += (0.075 if room else .025) * tone(t, 43 if crowd else 38, [1, .37])
        shape = envelope(t, min(.8, t[-1]/3), min(.8, t[-1]/3))
        add(bus, start, color * shape, level, -.22)
        add(bus, start + .022, color * shape, level*.64, .29)


def effect(name, t, rng):
    if name in {"signal", "reply"}:
        out = np.zeros_like(t)
        for offset, length, note in [(0, .12, 74), (.20, .12, 69), (.40, .25, 76)]:
            stamp = np.maximum(t-offset, 0)
            gate = (t >= offset) * np.minimum(1, stamp/.017) * np.clip((length-stamp)/.075, 0, 1)
            out += gate * tone(stamp, note, [1, .11 if name == "signal" else .31, .04])
        return out
    noise = rng.normal(0, 1, len(t)).astype("f")
    if name in {"foot", "impact", "firework", "latch", "snap"}:
        frequency = {"foot": 89, "impact": 52, "firework": 73, "latch": 210, "snap": 154}[name]
        decay = {"foot": 9, "impact": 2.7, "firework": 4.2, "latch": 16, "snap": 6}[name]
        low = np.sin(2*np.pi*(frequency*t+2.2*(1-np.exp(-21*t)))) * np.exp(-t*decay)
        high = filtered(noise, 285, 3100) * np.exp(-t*decay*.79)
        return (low*.60 + high*.97) * envelope(t, .007, .07)
    if name in {"tap", "relay", "warning"}:
        n = {"tap": 81, "relay": 75, "warning": 82}[name]
        return tone(t, n, [1, .24, .13]) * envelope(t, .018, t[-1]*.65) * np.exp(-t*2.2)
    if name in {"gateway", "aurora", "motor", "tension", "launch"}:
        hz, sweep = {"gateway": (104, 16), "aurora": (217, 8), "motor": (68, 15),
                     "tension": (53, -.9), "launch": (166, 132)}[name]
        phase = 2*np.pi*(hz*t + sweep*t*t/2 + .065*np.sin(2*np.pi*.7*t))
        harmonic = np.sin(phase)*.61 + np.sin(phase*1.5)*.23 + np.sin(phase*2.004)*.14
        wind = filtered(noise, 290, 1600) * .55
        return (harmonic + wind) * envelope(t, min(.50, t[-1]*.4), min(.80, t[-1]*.36))
    raise ValueError(f"Unknown effect: {name}")


def make_mix(edit, output, inventory):
    buses = [np.zeros((edit["frames"] * RATE//FPS, 2), dtype="f") for _ in range(4)]
    dx, music, air, fx = buses
    rng = np.random.default_rng(edit["seed"])
    duck = lay_dialogue(edit, dx, inventory)
    score(edit, music)
    ambience(edit, air, rng)
    for at, name, length, volume, pan in edit["effects"]:
        add(fx, at, effect(name, seconds(length), rng), volume, pan)
    music *= (1 - .52*duck[:, None])
    air *= (1 - .22*duck[:, None])
    fx *= (1 - .24*duck[:, None])
    fade = np.linspace(1, 0, round(.44*RATE), dtype="f")
    for name, bus in zip(["dialogue", "score", "ambience", "effects"], buses):
        bus[-len(fade):] *= fade[:, None]
        wavfile.write(output / f"{name}.wav", RATE, bus)
    mix = sum(buses)
    mix /= max(1, np.max(np.abs(mix))/.88)
    premaster = output / "premaster.wav"
    wavfile.write(premaster, RATE, mix)
    settings = "loudnorm=I=-15:LRA=9:TP=-2.2"
    scan = ffmpeg("-i", premaster, "-af", settings + ":print_format=json", "-f", "null", "-", capture=True)
    measured = json.loads(re.findall(r"\{[^{}]+\}", scan.stderr)[-1])
    suffix = "".join(f":measured_{k}={measured['input_' + k]}" for k in ("i", "tp", "lra", "thresh"))
    wav = output / "mix.wav"
    ffmpeg("-i", premaster, "-af", f"{settings}{suffix}:offset={measured['target_offset']}:linear=true",
           "-ar", RATE, "-c:a", "pcm_s24le", wav)
    return wav


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reel", choices=["R01", "R02", "R03", "R04"])
    parser.add_argument("picture", type=Path, help="Verified silent picture master from Drive")
    args = parser.parse_args()
    edit = load(ROOT / f"post/v1/{args.reel}.json")
    picture = args.picture.resolve(strict=True)
    if hashlib.sha256(picture.read_bytes()).hexdigest() != edit["picture_sha256"]:
        raise ValueError("Picture does not match the archived source SHA-256.")
    inventory = {c["id"]: c for c in load(ROOT / "audio/v1/voice-inventory.json")["recordings"]}
    if [c["id"] for c in edit["dialogue"]] != [c["id"] for c in inventory.values() if c["reel"] == args.reel]:
        raise ValueError("Edit must account for the entire reel dialogue inventory in cue order.")
    out = ROOT / "out" / "post-v1" / args.reel
    out.mkdir(parents=True, exist_ok=True)
    caps = out / "editorial.ass"
    make_captions(edit, caps)
    mix = make_mix(edit, out, inventory)
    dest = out / f"robogames-2027-{args.reel.lower()}-{edit['slug']}-pr-v1.mp4"
    end = edit["frames"] / FPS
    filtergraph = f"ass={caps.relative_to(ROOT)},fade=t=in:d=0.16,fade=t=out:st={end-.37:.6f}:d=0.37"
    ffmpeg("-threads", "2", "-i", picture, "-i", mix, "-map", "0:v:0", "-map", "1:a:0",
           "-filter_threads", "2", "-vf", filtergraph, "-frames:v", edit["frames"],
           "-c:v", "libx264", "-threads", "3", "-preset", "veryfast", "-crf", "19",
           "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-ar", RATE,
           "-movflags", "+faststart", "-metadata", f"title=RoboGames 2027 · {edit['title']}", dest)
    print(dest, flush=True)


if __name__ == "__main__":
    main()
