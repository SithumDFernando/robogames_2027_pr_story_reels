# RoboGames 2027 production handoff

## Start here

- Read the [project overview](README.md), [work summary](docs/06_WORK_SUMMARY.md), and [animated reel workflow](docs/08_ANIMATED_REEL_WORKFLOW.md). Start new post-production work on `post-production-v1`, based on the integrated `main`. Use focused branches and pull requests for parallel work. Preserve earlier branch history and review checkpoints.
- Use the [series bible](docs/00_SERIES_MASTER_BIBLE.md) and reel screenplays for story, exact wording, visual continuity, and character decisions. Keep original plates in `keyframes/` and character references in `mascot imgs/`. Confirm ambiguous creative changes with the owner and retain reviewable versions.
- Use [review/manifest.json](review/manifest.json) for original animatic shots, draft captions, and the Film Studio in `src/`. Keep the four slideshow MP4s under `reels/current/` in Git LFS. Use the versioned animation indexes for post-production picture timing.

## Picture and audio

- Current picture references are [R01 Animated V3](keyframes/motion-v3/shot-index.json) at 1,804 frames and [R02 Motion V2](keyframes/r02-motion-v2/shot-index.json), [R03 Motion V1](keyframes/r03-motion-v1/shot-index.json), and [R04 Motion V1](keyframes/r04-motion-v1/shot-index.json) at 1,650 frames each. These cuts are 30 fps. The README links the matching Drive editions and render instructions.
- Keep reel and shot IDs such as `R03-S01-SH01` and sequential pose names such as `pose-001.webp` in versioned folders under `keyframes/`. Record picture frame ranges with inclusive starts and exclusive ends. Reference existing poses where appropriate and preserve the earlier version.
- Keep original MP3s and 48 kHz/24-bit PCM WAV editing copies in [audio/v1/voices/](audio/v1/voices/), using `<reel>-<two-digit-order>-<cue>.<ext>`. Use the [voice inventory](audio/v1/voice-inventory.json), [cue manifest](audio/v1/cues.json), and [shot cue sheet](audio/v1/shot-cues.csv) for provenance, exact text, cue mappings, and provisional placement. Preserve David — Deep Documentary Narrator — and the approved cast. D01X and D01Y come from D01. A01X comes from A01.
- Retain the historical static-captioned R01 edition. The next caption pass must follow actual recorded speech with polished dynamic highlighting readable on phones. Preserve the clean picture masters and keep dialogue sync, caption timing, mix, and branding versioned.

## Review and archive

- Put local renders in `out/`. Verify dimensions, frame rate, frame count, streams, and decode with FFprobe and FFmpeg. Verify audio file metadata and hashes against the inventory. Run `npm ci`, `npm run validate`, and `npm run build` for Film Studio changes. Check Git LFS pointers and objects with `git lfs fsck --objects --pointers`.
- Use the existing Drive locations in the README. Upload each new checkpoint into a versioned review folder and keep clean, captioned, audio, and final deliveries identifiable. Verify the uploaded file and record its version and link in the work summary. Preserve the archive's permissions.
- Inspect the staged diff and run `git diff --cached --check` before committing. Keep secrets, tokens, signed URLs, and temporary renders out of Git. Use local tools for established production work. Get owner approval before paid generation or sharing unpublished artwork with a new service. The [Wan 2.2 notes](docs/07_WAN_2_2_EC2_SETUP.md) record the deferred option.
