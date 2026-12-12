"""Render clean and captioned MP4s from an approved silent picture cut."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
STUDIO_MANIFEST = ROOT / 'review/manifest.json'
CAPTION_TIMING = ROOT / 'review/animated-captions.json'
SIZE = (1080, 1920)
FPS = 30
CAPTION_LEFT = 115
CAPTION_WIDTH = SIZE[0] - CAPTION_LEFT - 145
CAPTION_BOTTOM = 180
FFMPEG = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y']
ENCODE = [
    '-c:v', 'libx264', '-threads', '2', '-preset', 'veryfast', '-crf', '17',
    '-profile:v', 'high', '-level', '4.1', '-bf', '0', '-pix_fmt', 'yuv420p',
    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
]
MP4 = ['-an', '-video_track_timescale', str(FPS), '-movie_timescale', '30000', '-movflags', '+faststart']


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def run(argv, cwd=None):
    subprocess.run([str(v) for v in argv], check=True, cwd=cwd)


def video_settings(path, frame_count):
    probe = subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(path),
    ])
    streams = json.loads(probe)['streams']
    if len(streams) != 1:
        raise ValueError(f'Expected one silent picture stream in {path}')
    stream = streams[0]
    if (stream['codec_type'] != 'video'
            or stream['codec_name'] != 'h264'
            or (stream['width'], stream['height']) != SIZE
            or Fraction(stream['avg_frame_rate']) != FPS
            or Fraction(stream['r_frame_rate']) != FPS
            or int(stream['nb_frames']) != frame_count
            or Fraction(stream['time_base']) != Fraction(1, FPS)
            or int(stream['duration_ts']) != frame_count
            or stream['has_b_frames'] != 0
            or int(stream['start_pts']) != 0
            or stream['sample_aspect_ratio'] != '1:1'
            or stream['pix_fmt'] != 'yuv420p'):
        raise ValueError(
            f'{path} must be {frame_count} frames of silent 1080 × 1920 H.264 at 30 fps '
            'with square pixels, yuv420p, a 1/30 track timebase and no B-frames.'
        )


def wrap_text(text, font, width):
    result = []
    line = ''
    for word in text.split():
        candidate = f'{line} {word}' if line else word
        if line and font.getlength(candidate) > width:
            result.append(line)
            line = word
        else:
            line = candidate
    return [*result, line]


def caption_plate(text, target):
    font = ImageFont.truetype('DejaVuSans-Bold.ttf', 44)
    padding_x = 29
    padding_y = 19
    line_height = 56
    lines = wrap_text(text, font, CAPTION_WIDTH - 2 * padding_x)
    height = 2 * padding_y + line_height * len(lines)
    card = Image.new('RGBA', (CAPTION_WIDTH, height))
    draw = ImageDraw.Draw(card)
    draw.rounded_rectangle(
        (0, 0, CAPTION_WIDTH - 1, height - 1),
        radius=16,
        fill=(9, 14, 23, 232),
    )
    for i, line in enumerate(lines):
        draw.text(
            (CAPTION_WIDTH / 2, padding_y + (i + .5) * line_height),
            line, fill='white', font=font, anchor='mm',
        )
    card.save(target)
    return height


def timed_captions(reel, cue_timing, manifest, end_frame):
    voices = {id: cue['text'] for id, cue in manifest['voices'].items() if cue['reel'] == reel}
    result = []
    previous_end = 0
    for cue in cue_timing:
        start, end, id = cue['start_frame'], cue['end_frame'], cue['id']
        if not previous_end <= start < end <= end_frame:
            raise ValueError(f'Invalid or overlapping interval for caption {id}')
        result.append((id, start, end, voices[id]))
        previous_end = end
    if len(result) != len(voices) or {id for id, *_ in result} != set(voices):
        raise ValueError(f'Caption timing must reference every {reel} cue exactly once')
    return result


def render_clean(source, target, end_plate, end_start, duration, work):
    run([*FFMPEG, '-i', source, '-map', '0:v:0', '-frames:v', end_start,
         '-c:v', 'copy', *MP4, work / 'picture.mp4'])
    run([*FFMPEG, '-loop', '1', '-framerate', FPS, '-i', end_plate,
         '-vf', 'scale=1080:1920:flags=lanczos,setsar=1', '-frames:v', duration - end_start,
         *ENCODE, *MP4, work / 'ending.mp4'])
    playlist = work / 'clean.ffconcat'
    playlist.write_text("ffconcat version 1.0\nfile 'picture.mp4'\nfile 'ending.mp4'\n", encoding='utf-8')
    run([*FFMPEG, '-f', 'concat', '-i', playlist, '-map', '0:v:0', '-c:v', 'copy', *MP4, target])


def render_captioned(source, target, captions, work):
    inputs = ['-i', str(source)]
    overlays = []
    previous = '0:v'
    for index, (id, start, end, text) in enumerate(captions, 1):
        plate = work / f'{id}.png'
        height = caption_plate(text, plate)
        inputs.extend(['-framerate', str(FPS), '-i', plate.name])
        out = f'caption{index}'
        top = SIZE[1] - CAPTION_BOTTOM - height
        overlays.append(
            f"[{previous}][{index}:v]overlay={CAPTION_LEFT}:{top}:"
            f"enable='between(n,{start},{end - 1})'[{out}]"
        )
        previous = out
    run([
        *FFMPEG, '-filter_complex_threads', '1', *inputs, '-filter_complex', ';'.join(overlays),
        '-map', f'[{previous}]', *ENCODE, *MP4, target,
    ], cwd=work)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reel', help='Reel ID, such as R01')
    parser.add_argument('source', type=Path, help='Approved silent picture MP4 with the editorial end card')
    parser.add_argument('--out', type=Path, default=ROOT / 'out/animated-delivery')
    args = parser.parse_args()
    config = read_json(CAPTION_TIMING)[args.reel]
    manifest = read_json(STUDIO_MANIFEST)
    index = read_json(ROOT / config['shot_index'])
    end_id = f'{args.reel}-END'
    end_shot = index['shots'][-1]
    duration = index['frame_count']
    if index['fps'] != FPS or end_shot['id'] != end_id or end_shot['end_frame'] != duration:
        raise ValueError(f'{args.reel} needs a final indexed end plate on the 30 fps picture timeline')
    end_start = end_shot['start_frame']
    end_art = next(item for item in manifest['shots'] if item['shot_id'] == end_id)['image_path']
    source = args.source.resolve(strict=True)
    video_settings(source, duration)
    captions = timed_captions(args.reel, config['cues'], manifest, end_start)

    output = args.out.resolve()
    clean = output / 'clean' / f"{config['file_stem']}-clean.mp4"
    captioned = output / 'captioned' / f"{config['file_stem']}-captioned.mp4"
    for target in (clean, captioned):
        target.parent.mkdir(parents=True, exist_ok=True)
        if target == source:
            raise ValueError('Output must use a different filename than the approved input')
    with TemporaryDirectory(dir=output) as tmp:
        work = Path(tmp)
        clean_render = work / clean.name
        captioned_render = work / captioned.name
        render_clean(source, clean_render, ROOT / end_art, end_start, duration, work)
        render_captioned(source, captioned_render, captions, work)
        outputs = [(clean_render, clean), (captioned_render, captioned)]
        for result, _ in outputs:
            video_settings(result, duration)
        for result, target in outputs:
            result.replace(target)
            print(target)


if __name__ == '__main__':
    main()
