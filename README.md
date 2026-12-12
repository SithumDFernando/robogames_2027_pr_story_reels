# RoboGames 2027 — PR Story Reels

Four connected 9:16 promotional reels follow Pico's search for help and Rave's path through the championship tournament. The hybrid motion-comic style combines painted science-fiction worlds with restrained character animation and distinct visual motifs for the distress call, reply, and gateway.

The production checkpoint includes all four animated picture cuts and the verified English dialogue recordings. The first PR review mixes and selective-caption editions are tracked separately in the [Post-production V1 delivery](post/v1/README.md).

## Picture checkpoints

All current animated cuts are silent H.264 picture at 1080 × 1920 and 30 fps.

| Reel | Story | Latest picture | Sources | Drive |
| --- | --- | --- | --- | --- |
| R01 · The Last Hope | Pico sends a distress call from a world under threat. | Animated V3 · 1,804 frames (60 s + 4 frames) · clean and static-captioned editions | [Shot index](keyframes/motion-v3/shot-index.json) · [Caption timing](review/animated-captions.json) | [Picture master](https://drive.google.com/file/d/10Nzvwpq_jV3z7FTd6mmY0erAdKPUcCn1/view) · [Clean](https://drive.google.com/drive/folders/17EbwauhonvoqzJlUyrp3Hh3kQ4-MybG9) · [Static-captioned](https://drive.google.com/drive/folders/1bi_6yVI56rR9lZzCJpD3LYt4Kj4AZLU1) |
| R02 · The Answer | Rave's world opens a gateway and promises a champion. | Motion V2 · 1,650 frames (55 s) · dialogue captions off | [Shot index](keyframes/r02-motion-v2/shot-index.json) · [Renderer](scripts/render-r02-motion-v2.py) | [Silent picture review](https://drive.google.com/drive/folders/1zbcdsfFryaPf6xl6bOXfYMzMH7YKqadf) |
| R03 · The Uncharted Path | Pico follows the reply and prepares to track a distant signal. | Motion V1 · 1,650 frames (55 s) · dialogue captions off | [Shot index](keyframes/r03-motion-v1/shot-index.json) · [Renderer](scripts/render-r03-motion.py) | [Silent picture review](https://drive.google.com/drive/folders/1oeXo2XIggWj1K1hRj_MkubykgNkGbg6Q) |
| R04 · The First Challenge | Rave enters the championship tournament. | Motion V1 · 1,650 frames (55 s) · dialogue captions off | [Shot index](keyframes/r04-motion-v1/shot-index.json) · [Renderer](scripts/render-r04-motion.py) | [Silent picture review](https://drive.google.com/drive/folders/14XaYKf5gfLtOLRL73lCc91ci_p7JH47X) |

The original 57-second slideshow animatics, including their draft captions and temporary outro, are in [reels/current/](reels/current/) and the [Animatics archive](https://drive.google.com/drive/folders/1RURlJ8uNJuaG1f3kgmmtPT10WdYyK-C5). Git LFS tracks those four MP4s. The archive also holds earlier review checkpoints.

Original plates and versioned motion poses live in [keyframes/](keyframes/). The [mascot references](mascot%20imgs/) preserve the source designs for Pico and Rave. The [animated reel workflow](docs/08_ANIMATED_REEL_WORKFLOW.md) covers picture assembly, historical editions, and archival.

## Dialogue

The four reel folders contain 31 original Eleven v4 MP3 masters, 48 kHz/24-bit PCM WAV editing copies, and three broadcast excerpts in both formats. David — Deep Documentary Narrator — is the approved narrator. D01 is Pico's distress call and supplies D01X and D01Y. A01 is the Rave-world reply and supplies A01X. All 68 files were verified against the Drive archive by SHA-256. [Dialogue files](audio/v1/voices/) · [Inventory and checksums](audio/v1/VOICE_INVENTORY.md) · [Drive voice archive](https://drive.google.com/drive/folders/1d40CaejddhEfHgZ1h6R7xsdCAD6aXI2n)

The [cue manifest](audio/v1/cues.json) and [shot cue sheet](audio/v1/shot-cues.csv) identify all 34 scripted dialogue cues. Their speech placement is provisional until the recordings are synchronized to picture.

## Production documents

- [Series bible](docs/00_SERIES_MASTER_BIBLE.md) and screenplays for [R01](docs/01_REEL_THE_LAST_HOPE.md), [R02](docs/02_REEL_THE_ANSWER.md), [R03](docs/03_REEL_THE_UNCHARTED_PATH.md), and [R04](docs/04_REEL_THE_FIRST_CHALLENGE.md)
- [Image prompt library](docs/05_IMAGE_GENERATION_PROMPTS.md), [visual audit](review/README.md), and [original animatic manifest](review/manifest.json)
- [Work summary and review template](docs/06_WORK_SUMMARY.md), [agent handoff](AGENTS.md), and [Audio V1 plan](audio/v1/PLAN.md)

## Run the Film Studio

Install Node.js 22.12 or newer and Git LFS. In a fresh checkout, run:

```sh
git lfs install
git lfs pull
git lfs fsck --objects --pointers
npm ci
npm run validate
npm run build
npm run dev
```

Open http://localhost:3000. Choose a reel, then play, scrub, or select a shot. The React preview and Remotion compositions read `review/manifest.json` and reproduce the 57-second animatic timelines. Storyboard shows the plates and Cinematic applies draft camera motion. The asset step checks 58 original plate hashes and dimensions and stages their thumbnails under `public/`.

### Render the animatics

```sh
npm run render
npm run assets
npx remotion render src/remotion.tsx R02 out/reel-02-the-answer.mp4 --codec=h264 --pixel-format=yuv420p --concurrency=2
npx remotion render src/remotion.tsx R03 out/reel-03-the-uncharted-path.mp4 --codec=h264 --pixel-format=yuv420p --concurrency=2
npx remotion render src/remotion.tsx R04 out/reel-04-the-first-challenge.mp4 --codec=h264 --pixel-format=yuv420p --concurrency=2
```

Each animatic is 1,710 frames at 30 fps. Add `--browser-executable=/usr/bin/chromium` for an installed Chromium. To render a static, caption-free animatic, pass `--props='{"reelId":"R01","motion":false,"subtitles":false}'` with the matching composition ID. Pass Remotion flags to `npm run render` after `--`.

### Render the animated picture checkpoints

Use Python 3 with Pillow, NumPy, SciPy, and OpenCV, plus FFmpeg, FFprobe, and DejaVu Sans. The Reel 04 renderer expects the Linux DejaVu Sans font path. Save the archived Reel 01 picture master at the input path below or supply its actual path. The Reel 02 V2 renderer builds its V1 dependencies when needed.

```sh
python scripts/render-animated-versions.py R01 out/R01-picture-v3/reel-01-the-last-hope-picture-v3-silent.mp4
python scripts/render-r02-motion-v2.py
python scripts/render-r03-motion.py
python scripts/render-r04-motion.py
```

The R01 helper writes both editions to `out/animated-delivery/`. The other renderers write picture and shot clips to their versioned folders under `out/` and also write pose samples and indexes under `keyframes/`. Use a disposable checkout when verifying the renderers and keep the committed picture versions as reference. Verify exports with `ffprobe` for dimensions, frame rate, frame count and streams, and decode with `ffmpeg -v error -xerror -i INPUT.mp4 -f null -`.

## Post-production

Work on `post-production-v1` from the integrated `main`. Audition and synchronize dialogue, then build dynamic captions that follow actual speech and read clearly on phones. Preserve the Reel 01 static-captioned edition as a historical reference. Develop Foley, cinematic effects, ambience, score and recurring motifs, then finish picture transitions and polish. Confirm the energy-signal flyer and branded outro, mix audio, and deliver the final 9:16 promotional reels after owner review.
