# RoboGames 2027 PR Story Reels

## Start here

- Continue on `film-studio-v01` unless the user requests a different branch.
- Read [README.md](README.md) for studio and rendering commands. Read the [work summary and review template](docs/06_WORK_SUMMARY.md) for project history.
- Read the [deferred AWS EC2 and Wan 2.2 setup](docs/07_WAN_2_2_EC2_SETUP.md) when resuming the watermark-free motion workflow.
- Use [review/manifest.json](review/manifest.json) for reel timing, shot IDs, and cues. It drives the Remotion compositions in `src/`. Preserve the original keyframes and creative documents unless the work calls for an explicit revision.

## Current exports and checkpoints

- The branch tip has one current MP4 per reel in [reels/current/](reels/current/). These files use Git LFS. Run `git lfs pull` if the checkout has pointers.
- The current baseline is four silent concept-art animatics with draft subtitles and a temporary outro. Planned checkpoints include motion within the keyframes and then voice. Additional revisions can become checkpoints as the project evolves.
- Keep historical exports in the [Google Drive Animatics archive](https://drive.google.com/drive/folders/1RURlJ8uNJuaG1f3kgmmtPT10WdYyK-C5). The original animatics are already in the archive root. Use a new, versioned subfolder for each future checkpoint, such as `02-motion-v1` or `03-voice-v1`.
- For each checkpoint, render and verify the revised reels. Archive those renders in Drive, check that the uploads are present, then replace the corresponding MP4s at their existing paths in `reels/current/`. Keep earlier Drive copies and keep each reel's filename stable in Git. Put temporary renders in `out/`.
- Record the checkpoint and any review notes in the work summary. Commit and push the current exports and related changes together on the working branch.
