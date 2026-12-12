# RoboGames 2027 · Work summary

## Creative development, visual review, and the Film Studio

- Developed the series bible, screenplays for all four reels, and the shot prompt library for the Pico and Rave motion-comic story. [Project files](../README.md#production-documents)
- Generated 58 portrait keyframes. The visual audit checked asset integrity, frame size, and continuity, then recorded shot timings, cues, and review notes in a production manifest. [Audit](../review/README.md) · [Manifest](../review/manifest.json)
- Built the Film Studio on `film-studio-v01`. It reads the manifest for the four reel timelines, and provides playback, shot selection, an inspector, and optional draft subtitles.
- Rendered **The Last Hope** first and shared it in Google Drive for mobile review. Rendered the remaining three reels using the same settings so the full story can be reviewed together in the project’s Animatics folder.
- Each first pass is a silent 57-second portrait MP4 at 1080 × 1920 and 30 fps. It uses the current keyframes, provisional screenplay timing, subtle camera movement, draft subtitles, and a temporary outro.
- The next pass begins with feedback on all four reels. Human approval remains pending.

## First motion test · The Last Hope

- **R01-S02-SH01 (00:06–00:09 in the animatic).** Generated a standalone clip from the original Pico console keyframe. Pico tilts his head and the cyan map light shifts while the composition stays steady.
- The review export is a silent H.264 MP4 at 480 × 854 and 24 fps, about five seconds long. The free HeyGen export includes a visible watermark. Review Pico’s design continuity and how clearly the movement reads at phone size before cutting the shot into the reel.
- [Repository clip](../reels/clips/R01-S02-SH01-pico-console-motion-v1.mp4) · [Drive checkpoint](https://drive.google.com/drive/folders/1wIYLeipt2gICKSXDI1vCLY7Z9dR9oZo3)

## Silent motion review · The Last Hope

- The 57-second review cut uses three generated shots at the original edit points. The city opener plays from 00:00–00:03, Pico at the console from 00:06–00:09, and the transmission tower from 00:39–00:44. The opener runs faster than the source clip to fit its three-second slot.
- The other shots use the Film Studio keyframes and camera moves. The draft has no narration, music, sound effects, or subtitles. It includes the end card and temporary outro. All three generated shots have the free HeyGen watermark. The four baseline exports are still the current reel files.
- [City opener clip](../reels/clips/R01-S01-SH01-city-opening-motion-v1.mp4) · [Transmission tower clip](../reels/clips/R01-S06-SH01-transmission-tower-motion-v1.mp4) · [Drive review checkpoint](https://drive.google.com/drive/folders/17cv4y_oL3W7pQUKnTbCbiT_X-OIoAMFk)

## Standalone threat sequence · The Last Hope

- Built the seven-second scene from the original three threat keyframes with local layer animation. It is a silent portrait review at 720 × 1280 and 30 fps.
- **00:12–00:14.** The red optic activates in the mist as the outpost comes into view. [Outpost warning](../reels/clips/R01-S03-SH01-outpost-warning-v1.mp4)
- **00:14–00:16.** The mechanical foot drops into the foreground, sending dust and debris across the shot. [Ground impact](../reels/clips/R01-S03-SH02-ground-impact-v1.mp4)
- **00:16–00:19.** The antenna buckles and the outpost light fades as the threat’s optic brightens through the haze. [Antenna collapse](../reels/clips/R01-S03-SH03-antenna-collapse-v1.mp4)
- Review whether the antenna collapse reads as the consequence of the impact on a phone. The sequence is available separately for review before insertion into the reel. [Drive sequence and individual clips](https://drive.google.com/drive/folders/1Mr4el5PGdN1x-q-CPlN-IoWn-rE2ESJ5)

## Motion keyframe trial · The Last Hope

- Created four portrait motion poses for each of the three shots previously tested in HeyGen. Each set was generated from its original clean plate. The twelve numbered PNGs are 468 × 832 review frames. [Pose sheets and PNG bundle](https://drive.google.com/drive/folders/1trlPml8JPWn_95ajTiqGD-V_SoMS0G34)
- **R01-S01-SH01.** The foreground transport progresses along the curved roadway. [City opener poses](../keyframes/motion-v1/R01-S01-SH01)
- **R01-S02-SH01.** Pico tilts toward the map, reacts as it brightens, then starts to settle. [Console poses](../keyframes/motion-v1/R01-S02-SH01)
- **R01-S06-SH01.** The signal brightens, fires, and fades. [Transmission poses](../keyframes/motion-v1/R01-S06-SH01)
- Use the four poses per shot as a starting point for the timing test. Check for background shifts or changes in the character and vehicles during playback before adding in-betweens or producing full-resolution replacements.

## Reel 01 picture assets for the clip pass

- The pose library covers all 14 story shots in *The Last Hope*, with four numbered frames per shot. The three threat sets use frames from the reviewed local animation. The end card and outro are handled in the editor.
- The shot-group index records the editing order from the opening city shot through the distress signal. It also describes the workflow for turning each shot into a silent clip and sequencing the clips in the editor. [Reel 01 pose library](../keyframes/motion-v1/README.md)

## Silent picture draft v2 · The Last Hope

- Built 232 story poses and one end-card image across 18 shots, including inserts for the outpost blackout, Pico losing the return, and the tower responding to his press. The shot index records the 30 fps picture timing and each image's provenance. [Pose library and shot index](../keyframes/motion-v2/)
- The separate 60-second picture checkpoint uses a static status card as the ending. The original slideshow was preserved separately. [Drive review checkpoint](https://drive.google.com/drive/folders/1N2y9pYGeegBMnnfDrAvbWzrjGvTp5Gd9)

## Pico motion retakes · The Last Hope

- Revised five Pico shots after feedback on the arm interpolation. The new reach, press and release use isolated forearm and glove artwork over fixed room plates. Pico's console and council head movements use a separate helmet layer. The revision adds 25 pose samples across those shots. [Retakes and full shot index](../keyframes/motion-v3/)
- The silent v3 review uses the v2 edit timing. Review the reach, contact and arm return from 00:37–00:45. [Drive review checkpoint](https://drive.google.com/drive/folders/1ojLA3lW-gNDymejyKbyo8jufF6jUm1fn)

## Approved animated versions · The Last Hope

- Published the approved v3 picture cut in separate clean and captioned editions. The clean closing hold uses the original artwork. The captioned edition uses the eight original Reel 01 captions with new cue timing and the scripted status card. Both versions run 1,804 frames at 30 fps.
- Recorded the motion workflow, Drive delivery locations, and the Reel 02 handoff. [Animated reel workflow](08_ANIMATED_REEL_WORKFLOW.md)

## First uncaptioned motion draft · The Answer

- Built a 55-second silent review from the original Reel 02 artwork and slideshow cut points. The end holds the original artwork for six seconds, with the official branded outro pending.
- Review the emerald distress call at 00:07, the open tournament decision and arena at 00:19–00:31, the gateway stabilizing at 00:36–00:41, and the separate gold reply departing at 00:41–00:49. The camera holds on fixed plates while figures, props, and light effects move. [Drive review checkpoint](https://drive.google.com/drive/folders/1XGFIE6IBT-1NU7T8k-F-L69rOAIZ-etd)
- The [shot index](../keyframes/r02-motion-v1/shot-index.json) records 227 images over 13 shots. Run `python scripts/render-r02-motion.py` with Pillow, NumPy, SciPy, and FFmpeg to recreate the pose library, shot clips, and 1080 × 1920, 30 fps review MP4 under `out/r02-motion-v1/`.

## Motion draft v2 · The Answer

- At 00:04–00:07, a single push-in on the original avenue painting keeps the figures and props fixed in the image.
- At 00:41–00:49, the gold orbit gathers around one carrier. Its wavefronts travel with it and leave a clean star field before the cut.
- At 00:49, the scripted challenger invitation appears over the original closing artwork. The 55-second draft is silent with dialogue captions off. [Drive review checkpoint](https://drive.google.com/drive/folders/1zbcdsfFryaPf6xl6bOXfYMzMH7YKqadf)
- The [v2 shot index](../keyframes/r02-motion-v2/shot-index.json) references v1 poses for the nine shots carried forward. Run `python scripts/render-r02-motion-v2.py` with the v1 dependencies and DejaVu Sans to rebuild the review MP4.

## Silent motion draft v1 · The Uncharted Path

- The 55-second picture draft keeps the original Reel 03 cut points. The gold carrier and its three reply fronts arrive at the console. Pico looks up, then turns toward the separate aurora. He scans for its source, accepts the mission, checks his ground navigation, and rolls into the first bend.
- The cyan route ends at a mapped waypoint short of the gold energy marker. The interface retains the scripted status graphics. The final four seconds hold the scripted “MISSION INITIATED / The unknown awaits.” card. The approved outro and published energy-signal flyer are pending for the release pass.
- The [shot index](../keyframes/r03-motion-v1/shot-index.json) tracks the numbered portrait poses and their frame intervals. Run `python scripts/render-r03-motion.py` with Pillow, NumPy, OpenCV, DejaVu Sans, and FFmpeg to recreate the poses, shot clips, and silent 1080 × 1920 MP4 under `out/r03-motion-v1/`. [Drive review checkpoint](https://drive.google.com/drive/folders/1oeXo2XIggWj1K1hRj_MkubykgNkGbg6Q)

## First motion draft · The First Challenge

- Reel 04 runs 55 seconds at 1080 × 1920 and 30 fps, with 1,650 frames, dialogue captions off, and no audio. The three-beat countdown leads to the scripted **THE CHALLENGE BEGINS** card at 00:52. The official branded outro remains pending. [Drive review checkpoint](https://drive.google.com/drive/folders/14XaYKf5gfLtOLRL73lCc91ci_p7JH47X)
- At 00:31–00:43, Rave's boots lift, plant, and take weight across the approach and threshold. At 00:43–00:49, the fixed arena angles establish the space between the two competitors, then show Rave settling into his stance. The cut ends before combat.
- Run `python scripts/render-r04-motion.py` with Pillow, NumPy, SciPy, DejaVu Sans, and FFmpeg to rebuild the 173 review poses, shot clips, and MP4 under `out/r04-motion-v1/`. The motion pass uses local compositing of the original artwork. [Renderer](../scripts/render-r04-motion.py) · [Shot index](../keyframes/r04-motion-v1/shot-index.json)

## Voice production V1

The owner approved David — Deep Documentary Narrator — with Lip, Jack Smith, Tyler, and the supporting cast. The team confirmed all 31 unique Eleven v4 takes in the Creative canvas. Speech production covered the original distress and reply masters and left the three broadcast excerpts for editing. [ElevenLabs flow](https://elevenlabs.io/app/flows/RK5SAK0LEO0sC8ZyHFCu) · [Voice inventory](../audio/v1/VOICE_INVENTORY.md)

## Audio V1 dialogue delivery

- Retrieved and verified all 31 Eleven v4 dialogue masters through speech history. The production checkout contains the original MP3s and 48 kHz, 24-bit PCM WAV editing copies by reel. [Dialogue masters and excerpts](../audio/v1/voices)
- Extracted D01X, D01Y, and A01X from D01 and A01. Checked cut boundaries against the spoken audio and verified all 68 files with FFprobe. Retrieval and excerpt preparation used zero generation credits. [Voice inventory and checksums](../audio/v1/VOICE_INVENTORY.md)
- All 68 files were archived in the existing Google Drive folder and verified against the repository copies by SHA-256. [Drive voice archive](https://drive.google.com/drive/folders/1d40CaejddhEfHgZ1h6R7xsdCAD6aXI2n)

## Production integration · 12 December 2026 UTC

Reel 03, Reel 04, and Audio V1 were merged into the Film Studio branch in that order. The Audio V1 merge reconciled overlapping notes in this summary. The first two merges brought in the original production assets and the audio merge retained the full audio delivery. The two commits unique to the previous `main` were incorporated to preserve its original pull request history. The image generation and visual review tips were already ancestors. [Reel 03 PR #3](https://github.com/SithumDFernando/robogames_2027_pr_story_reels/pull/3) · [Reel 04 PR #4](https://github.com/SithumDFernando/robogames_2027_pr_story_reels/pull/4) · [Audio V1 PR #5](https://github.com/SithumDFernando/robogames_2027_pr_story_reels/pull/5)

### Pre-integration recovery references

| Branch | Remote tip before integration |
| --- | --- |
| `main` | `ae4d5ae93e16f0536eb0f2593fe82a6f453d26b1` |
| `film-studio-v01` | `4a0f1dc695bd22a3f1e4999c4ab9fca2172e9e81` |
| `reel-03-motion-v1` | `2b30fbbef4a78abbaa351a9a0ea1142f67f1eda8` |
| `reel-04-motion-v1` | `a9b6429b206f001f36c7bc9d48c2c99207a40aa6` |
| `audio-v1` | `1b0350c05c747d09dd83f10f7d8b0299e3b75d96` |
| `image-generation` | `0098e586f802cf267ffa55fb085962a88c7e72e7` |
| `visual-review` | `326e5cfaf8c5036da05c4501fad13829b892d57a` |

### Verified checkpoint

- R01 Animated V3 has 1,804 frames and retains the clean and historical static-captioned editions. R02 Motion V2 and R03/R04 Motion V1 have 1,650 frames each. All four cuts are silent at 1080 × 1920 and 30 fps. The 57-second slideshow animatics remain in Git LFS. [Picture versions and archives](../README.md#picture-checkpoints)
- A fresh worktree passed `npm ci`, `npm run validate`, `npm run build`, and Git LFS pointer/object checks. Vite reported its Remotion directive and bundle-size warnings. FFprobe and full decoding verified the four LFS slideshow files and six archived animated picture files. The LFS slideshow hashes match the Drive animatics archive.
- A disposable worktree reproduced all five animated deliveries byte for byte, using the archived picture master as input for the two Reel 01 editions. A three-frame Remotion render passed with system Chromium outside the command sandbox. All 18 Drive links checked for the overview and production handoffs resolved.
- The shot indexes and cue sheets agree on the picture ranges. The Reel 01 provisional cue seconds were aligned with their existing V3 frame anchors. The recordings and exact wording were preserved. Media checks covered all 68 dialogue files and the Drive audio hashes. [Dialogue inventory](../audio/v1/VOICE_INVENTORY.md)
- The next working branch is `post-production-v1` from the integrated `main`. Audition and synchronize dialogue, then review dynamic captions tied to actual speech. The owner found Reel 01's static captions unsatisfactory for release. Keep the archived edition for comparison and use the clean master as the subtitle-free reference.
- Foley, cinematic effects, ambience, music and recurring motifs, transitions and visual polish, approved branding and outro, the energy-signal flyer, final mixing, and 9:16 promotional exports remain open. The provisional cue and outro anchors need a picture-and-sound review as those decisions are made.

## Post-production V1 PR review
- **R01 · The Last Hope.** Delivered 60 seconds of dialogue, selective speech-aligned captions, and a locally composed sound mix. Establishes Pico’s world, then gives the threat and the call for a champion the largest caption beats. The score makes space for the outpost impact. The four-frame trim is at the end of the existing closing hold to fit a 60-second review export. [Review MP4](https://drive.google.com/file/d/1OU1tqqgS4FLm_t-cIpyTQN8R3sY3n-2x/view?usp=drivesdk)
- **R02 · The Answer.** Delivered 55 seconds of dialogue, selective speech-aligned captions, and a locally composed sound mix. Carries the emerald plea into Rave’s arena and highlights the decision, open challenge, gateway, and promise. The brass-colored pulse introduces Rave’s musical motif and the reply echoes the distress signal. [Review MP4](https://drive.google.com/file/d/1vTRQRU0yulh7w50yk4iGnqjqGSGueZnt/view?usp=drivesdk)
- **R03 · The Uncharted Path.** Delivered 55 seconds of dialogue, selective speech-aligned captions, and a locally composed sound mix. Lets the reply open the reel, distinguishes the aurora from the broadcast, and highlights the moment Pico commits to finding the gateway. The Pico motif returns with a more active pulse as he rolls out. [Review MP4](https://drive.google.com/file/d/1dYTQ3hmT3eY51ikpADUt0jeancBPJuTw/view?usp=drivesdk)
- **R04 · The First Challenge.** Delivered 55 seconds of dialogue, selective speech-aligned captions, and a locally composed sound mix. Opens on the arena invitation, reserves emphasis for the champion stakes and Rave’s call, and leaves the existing visual countdown unobstructed. The original three spoken numbers are cut at their surrounding pauses to land on the baked 49, 50, and 51 second beats. [Review MP4](https://drive.google.com/file/d/1CFno5yWbxUwTlYp4aL-l110vr80x-xgf/view?usp=drivesdk)

All four exports passed full decode and Drive SHA-256 checks. Dialogue survived mono fold-down, and Reel 04’s spoken countdown lands just after each of its three number cuts. Film Studio validation and build passed. The official branded outro and original energy-signal flyer remain pending for public delivery. [PR review cuts](../post/v1/README.md)

## Review note template

Copy one entry per issue. Use the same entry to check the next render.

- **Reel and version**
- **Timecode or shot ID**
- **What you noticed**
- **Requested change**
- **Priority and status**
- **How to check the revision**
