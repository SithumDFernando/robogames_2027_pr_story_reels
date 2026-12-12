# RoboGames 2027 — PR Story Reels

A cinematic, four-part PR story series introducing the journeys of **Pico** and **Rave** for RoboGames 2027.

## Reels

1. **The Last Hope** — Pico's world sends a call for help.
2. **The Answer** — Rave's world opens a gateway and promises a champion.
3. **The Uncharted Path** — Pico prepares to find the distant signal.
4. **The First Challenge** — Rave enters the championship tournament.

## Format

- **9:16 portrait** (1080 × 1920)
- Cinematic hybrid motion-comic style
- Four interconnected reels
- English draft narration and dialogue

## Project Files

- [`docs/00_SERIES_MASTER_BIBLE.md`](docs/00_SERIES_MASTER_BIBLE.md) — universe, characters, style and continuity
- [`docs/01_REEL_THE_LAST_HOPE.md`](docs/01_REEL_THE_LAST_HOPE.md) — Reel 01
- [`docs/02_REEL_THE_ANSWER.md`](docs/02_REEL_THE_ANSWER.md) — Reel 02
- [`docs/03_REEL_THE_UNCHARTED_PATH.md`](docs/03_REEL_THE_UNCHARTED_PATH.md) — Reel 03
- [`docs/04_REEL_THE_FIRST_CHALLENGE.md`](docs/04_REEL_THE_FIRST_CHALLENGE.md) — Reel 04
- [`docs/05_IMAGE_GENERATION_PROMPTS.md`](docs/05_IMAGE_GENERATION_PROMPTS.md) — visual prompt library

> Creative Draft V0.1 — pre-production documents, not final approved or released material.

## Current reels

The current checkpoint is the silent concept-art animatic pass with draft subtitles and a temporary outro.

| Reel | Current MP4 |
|---|---|
| 01 · The Last Hope | [Open MP4](reels/current/reel-01-the-last-hope.mp4) |
| 02 · The Answer | [Open MP4](reels/current/reel-02-the-answer.mp4) |
| 03 · The Uncharted Path | [Open MP4](reels/current/reel-03-the-uncharted-path.mp4) |
| 04 · The First Challenge | [Open MP4](reels/current/reel-04-the-first-challenge.mp4) |

The branch tip keeps one current export per reel under `reels/current/`. Install Git LFS and run `git lfs pull` to retrieve the MP4s if your checkout contains pointers.

Keep the four slideshow baselines in `reels/current/`. The approved clean and captioned animation exports have separate Drive folders. [Animated reel workflow and delivery locations](docs/08_ANIMATED_REEL_WORKFLOW.md)

## Film Studio · Phase 1

[Work summary and review template](docs/06_WORK_SUMMARY.md)

The studio uses `review/manifest.json` to drive the React preview, Remotion compositions, and shot inspector. Each reel is a 1080 × 1920, 30 fps draft timeline.

### Run locally

Use Node.js 22.12 or newer. From the repository root, on `film-studio-v01`:

```sh
npm ci
npm run dev
```

Open http://localhost:3000. Choose a reel, then play, scrub, or select a shot thumbnail. Switch between Storyboard and Cinematic to compare the original plate with its draft camera move. Timecodes use minutes, seconds, and frames.

`npm run assets` checks the original PNGs against the manifest hashes and dimensions, stages them in `public/`, and creates smaller thumbnails from the existing files. Development, builds, validation, and rendering all call this step automatically. Allow roughly 300 MB for staged plates and the production build if you keep both.

### Export Reel 01

```sh
npm run render
```

The command writes `out/reel-01-the-last-hope.mp4` using H.264 and YUV 4:2:0. It renders the cinematic version with draft subtitles. Remotion can download its own Chromium on first use. To use an installed Chromium on Linux:

```sh
npm run render -- --browser-executable=/usr/bin/chromium
```

For a static export with subtitles off, append `--props='{"reelId":"R01","motion":false,"subtitles":false}'`. Keep the prop reel ID the same as the selected composition.

To export the other three reels with the same settings, run these commands from the repository root:

```sh
npm run assets
npx remotion render src/remotion.tsx R02 out/reel-02-the-answer.mp4 --codec=h264 --pixel-format=yuv420p --concurrency=2
npx remotion render src/remotion.tsx R03 out/reel-03-the-uncharted-path.mp4 --codec=h264 --pixel-format=yuv420p --concurrency=2
npx remotion render src/remotion.tsx R04 out/reel-04-the-first-challenge.mp4 --codec=h264 --pixel-format=yuv420p --concurrency=2
```

With FFmpeg installed, inspect the export:

```sh
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_frames,duration \
  -of json out/reel-01-the-last-hope.mp4
```

Reel 01 should contain 1,710 frames over 57 seconds. The end card begins at frame 1,530 and the temporary outro at frame 1,650.

### Validate and extend

```sh
npm run validate
npm run build
```

`src/production.ts` converts manifest time ranges into contiguous frame ranges. `src/Animatic.tsx` renders the plates, editorial graphics and optional subtitles as separate layers. `src/camera.ts` approximates screenplay moves with subtle crop and scale on the still images. Future audio or clip layers can use the same frame ranges and the existing voice cues.

The draft is silent. Timing and subtitles follow the screenplay. The 55–57s placeholder reserves the missing official outro on each reel. Camera motion is a 2D treatment of each original still. Human review status comes directly from the manifest.

## Audio V1 and current cross-branch handoff

- Audio V1 includes 31 verified Eleven v4 speech-history masters and three excerpts. Original MP3s and 48 kHz, 24-bit PCM WAV editing copies are in [audio/v1/voices](audio/v1/voices). The [voice inventory](audio/v1/VOICE_INVENTORY.md) records durations, hashes, and source matches. All 68 audio files were verified by SHA-256 in the [Drive voice archive](https://drive.google.com/drive/folders/1d40CaejddhEfHgZ1h6R7xsdCAD6aXI2n).
- Audio changes belong on `audio-v1`. Reel 03 and 04 motion V1 source indexes reside on `reel-03-motion-v1` and `reel-04-motion-v1` respectively. Do not overwrite concurrent picture work. R01 v3 has clean and static-captioned versions; R02 v2, R03 v1 and R04 v1 are dialogue-caption-free. Next caption pass must be synchronized to recorded speech, with dynamic phrase/word highlighting reviewed by owner. Existing outro pending.
