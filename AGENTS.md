# RoboGames 2027 PR Story Reels

## Start here

- Continue on `film-studio-v01` unless the user requests a different branch.
- Read [README.md](README.md) for studio commands, the [work summary](docs/06_WORK_SUMMARY.md) for project history, and the [animated reel workflow](docs/08_ANIMATED_REEL_WORKFLOW.md) for the production decisions and Reel 02 handoff.
- Use [review/manifest.json](review/manifest.json) for the original animatic shot IDs, captions, and cues. It drives the Remotion compositions in `src/`. Record animated picture timing in a versioned shot index. Preserve original keyframes and creative documents unless the task calls for a revision.
- Use local tools for the established picture workflow. Read the [deferred Wan 2.2 setup](docs/07_WAN_2_2_EC2_SETUP.md) when considering that option. Get approval before paid generation or sharing unpublished artwork with a new service.

## Current exports and checkpoints

- The four slideshow baselines live in [reels/current/](reels/current/). They use Git LFS. Run `git lfs pull` if the checkout has pointers, or use the original files in [Animatics](https://drive.google.com/drive/folders/1RURlJ8uNJuaG1f3kgmmtPT10WdYyK-C5).
- Use versioned archive subfolders for review checkpoints. Use the sibling [clean](https://drive.google.com/drive/folders/17EbwauhonvoqzJlUyrp3Hh3kQ4-MybG9) and [captioned](https://drive.google.com/drive/folders/1bi_6yVI56rR9lZzCJpD3LYt4Kj4AZLU1) folders for approved animated exports. The workflow doc lists the reference picture master and how to reproduce both versions.
- Verify each local render and its uploaded Drive file. Put temporary renders in `out/`. Record the checkpoint and review notes in the work summary. Commit and push the source assets, timeline, caption timing, and production notes on the working branch.

## Audio V1 and current cross-branch handoff

- Audio V1 includes 31 verified Eleven v4 speech-history masters and three excerpts. Original MP3s and 48 kHz, 24-bit PCM WAV editing copies are in [audio/v1/voices](audio/v1/voices). The [voice inventory](audio/v1/VOICE_INVENTORY.md) records durations, hashes, and source matches. All 68 audio files were verified by SHA-256 in the [Drive voice archive](https://drive.google.com/drive/folders/1d40CaejddhEfHgZ1h6R7xsdCAD6aXI2n).
- Audio changes belong on `audio-v1`. Reel 03 and 04 motion V1 source indexes reside on `reel-03-motion-v1` and `reel-04-motion-v1` respectively. Do not overwrite concurrent picture work. R01 v3 has clean and static-captioned versions; R02 v2, R03 v1 and R04 v1 are dialogue-caption-free. Next caption pass must be synchronized to recorded speech, with dynamic phrase/word highlighting reviewed by owner. Existing outro pending.
