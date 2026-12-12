# Animated reel workflow

The [production overview](../README.md#picture-checkpoints) lists all four current cut versions and archives. Use the [series bible](00_SERIES_MASTER_BIBLE.md), the reel screenplay, the [production manifest](../review/manifest.json), and the original artwork as production references. The manifest retains the slideshow cut and its caption wording. Each animated picture cut has its own shot index and frame timing.

## Build the picture first

1. Inspect the original plates, mascot art, slideshow, and any shot poses or motion tests. Compare the character silhouette, costume, props, lens, horizon, lighting, and layout before choosing frames. Reel 01 kept the clean local threat clips and used the watermarked tests for reference.
2. Map each story beat to a shot. Make the cause and effect readable on mute. For Reel 01, the outpost impact led to a visible antenna collapse and blackout, then to the map dropout Pico and the council saw. His choice and button press preceded the spire response and outward distress pulse.
3. Start around four usable poses per second as a planning average. Give fast actions, contact moments, and reactions more samples. Hold a pose when it already communicates the beat. Trim repeated frames, build a missing insert when a reaction needs context, and retime from the old edit as needed.
4. Save numbered poses under shot IDs in a versioned folder in `keyframes/`. Keep an index of shot order, new shots, source plates, absolute and shot-relative frame positions, and intervals to the next pose or cut. Use integer 30 fps frames with inclusive starts and exclusive ends. Reuse unchanged shots by referencing their earlier images in the new index.
5. Assemble standalone 9:16 silent clips, one per shot or a small group when shots share the same setup. Use holds, controlled in-betweens, and simple cuts. Review continuity and action on a phone before the caption pass. Keep audio and final branding as separate editorial decisions.

## Animate characters on fixed plates

- Build one stable background plate for the shot. Register alternative poses on room features or other fixed geometry. Use the alternatives to recover what a moving character exposes.
- Isolate the part that moves. Use the original painted head, arm, glove, and fingers where possible. Animate a head at the neck and a forearm at the elbow and wrist. Composite the mask back onto the fixed plate. Keep the wheel, room, horizon, and console independent of joint movement.
- Plan the action in order. Give the reach, press, and release their own anticipation, motion, contact, and settle poses. On Reel 01, adding five intermediate samples to each of those motions and replacing region-wide morphing fixed the visible arm and room distortion. Animate indicator lights under the hand and time illumination after contact.
- Review silhouettes and exposed edges at phone size and zoomed in. Look for duplicate limbs, residual outlines, changes to fixed objects, and contact without a shadow or a light responding before the cause.
- The Reel 01 passes used OpenCV for registering plates and warping isolated layers, Pillow for pose images and editorial cards, and FFmpeg for rendering and assembly. Check with the owner before paid generation or sending unpublished assets to a new service. The [Wan 2.2 notes](07_WAN_2_2_EC2_SETUP.md) describe a deferred option.

## Export and archive

1. Render the approved picture at 1080 × 1920, constant 30 fps, H.264 and YUV 4:2:0. Keep the render silent for the picture and caption deliverables. Use fast-start MP4 for phone review. Verify dimensions, frame count, duration, decodability, and the audio stream count with FFprobe and FFmpeg.
2. Keep a clean version with the original artwork through the closing hold. The historical Reel 01 static-captioned edition uses the exact cue wording in `review/manifest.json`, retimed against its cut in [the animated caption timing](../review/animated-captions.json), and retains editorial status text on the end card. Future captions will follow recorded speech as described in the [post-production handoff](../README.md#post-production). Reel 01's cut ends on the status card while the approved branded outro is pending.
3. Keep checkpoints in their archive folders. Place approved deliverables in the three sibling folders below. Upload each MP4 as a new file in its destination, verify its Drive metadata, and preserve the four baseline exports in `reels/current/`.
4. Commit the source poses, shot index, caption timing, and relevant production notes on the active production branch. Put local renders in `out/`. Use Drive links in the handoff for the movie files.

| Drive folder | Approved contents |
| --- | --- |
| [Animatics](https://drive.google.com/drive/folders/1RURlJ8uNJuaG1f3kgmmtPT10WdYyK-C5) | Original slideshow drafts for Reels 01–04 with captions and historical review checkpoints in subfolders |
| [Animated Reels - Clean](https://drive.google.com/drive/folders/17EbwauhonvoqzJlUyrp3Hh3kQ4-MybG9) | [The Last Hope v3 · Clean](https://drive.google.com/file/d/1aeXvTBi7XvlSSGh2oEfVcT5bUubWqiDX/view?usp=drivesdk) with the artwork-only closing hold |
| [Animated Reels - Captioned](https://drive.google.com/drive/folders/1bi_6yVI56rR9lZzCJpD3LYt4Kj4AZLU1) | [The Last Hope v3 · Captioned](https://drive.google.com/file/d/1vSS1X2VeV4ouEPzUejRHCT98fw5Rc7WX/view?usp=drivesdk) with the original eight caption cues retimed and the scripted status card |

The approved Reel 01 motion pass is [the v3 shot index](../keyframes/motion-v3/shot-index.json) and [archived picture master](https://drive.google.com/file/d/10Nzvwpq_jV3z7FTd6mmY0erAdKPUcCn1/view?usp=drivesdk). It runs 1,804 frames or 01:00:04 at 30 fps, with 18 shots and 257 story poses plus the end-card image. The v3 retakes replaced five Pico shots. The other 13 shots matched v2 frame for frame.

To reproduce both approved exports locally, save the picture master to an input path, then run the command below from the repository root with FFmpeg, FFprobe, Python, Pillow, and DejaVu Sans installed. The input is the silent 30 fps picture master with the status card. Compile each project's timing and choose its approved still before running the helper on a different reel.

```sh
python scripts/render-animated-versions.py R01 out/R01-picture-v3/reel-01-the-last-hope-picture-v3-silent.mp4
```

The helper writes `out/animated-delivery/clean/` and `out/animated-delivery/captioned/`. It retains the source picture up to the closing hold in the clean version and uses the original end artwork for the remaining frames.

## Reel 02 creative handoff · The Answer

Read [The Answer](02_REEL_THE_ANSWER.md) and reel-specific entries in the manifest. Use the [slideshow reference](https://drive.google.com/file/d/1Kj87gZZoM-VBZF4woKE0g4xkZ-yH6iwZ/view?usp=drivesdk) and the original `keyframes/R02-*_v001.png` plates. Establish Rave's bronze and graphite city before showing Pico's emerald signal arrive. Show the recognition and decision, the announcement of an open tournament, the golden gateway stabilizing, and the separate golden reply leaving frame. Keep the green plea, gold gateway, and gold reply visually distinct. The broadcast excerpt uses the same established wording. The champion selection and any crossing belong to later parts of the story.
