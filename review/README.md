# RoboGames 2027 · Keyframe review

**All 58 frames are technically usable for a first animatic.** Keep human approval pending. Compare R03-S03-SH01 with the published energy-signal flyer before locking that composition.

[Production manifest](manifest.json) · Contact sheets in reading order, with end plates last

| Reel | Frames | End plate starts |
|---|---:|---:|
| [01 · The Last Hope](R01.jpg) | 15 | 00:51 |
| [02 · The Answer](R02.jpg) | 13 | 00:49 |
| [03 · The Uncharted Path](R03.jpg) | 14 | 00:51 |
| [04 · The First Challenge](R04.jpg) | 16 | 00:52 |

## Keep the dark close-up

[R04-S06-SH03](../keyframes/R04-S06-SH03_v001.png) holds from 00:49 to 00:52. The [prompt](../docs/05_IMAGE_GENERATION_PROMPTS.md#r04-s06-sh03--00490052--3s) calls for amber eyes, a gold arena reflection and dark space for the countdown. All three are visible. The bottom 480 rows measure 0–2 on a 0–255 grayscale. The PNG decodes completely. Try the countdown below the visor, clear of phone controls, in time with T05 (00:49–00:51.8). Judge the amount of black with the numbers in place.

## Before animation

- **Confirm references.** The published flyer, exact mascot filenames named in the bible, approved Rave rig and branded outro are absent from this checkout. Compare the flyer with R03-S03-SH01 when available. Confirm the actual outro length before locking the provisional 00:55–00:57 slot on each reel.
- **Check continuity.** Human-looking staff appear behind Pico in R01-S02-SH01 and R03-S01-SH02. Confirm they belong in the robot setting. R01-S03-SH01 shows a red beam early. In R01-S05-SH01 the hand looks down on the pad before hovering in SH02. R03-S05-SH03 opens onto bright daylight between dusk scenes.
- **Check framing and rhythm.** R04-S03-SH02, S04-SH01 and S05-SH01 show much more of Rave than the planned visor, fist and boot details. Both S04 poses are nearly identical. Test the cuts before committing to tighter framing. At native delivery size a digital push will cost detail.
- **Check markings.** Rave’s “03” matches several reference helmets but conflicts with the general no-numbers instruction. Confirm it as a costume detail. Pico’s console has warning icons. No obvious stray words, brand logos, watermarks or broken panels were visible. All four title plates leave space for type. R02-END leans navy compared with the requested warm graphite.

## Visual evidence and limits

Reviewed the 58 complete compositions on the sheets and all 28 local mascot references, with selected enlarged checks. Used [robo school](../mascot%20imgs/Pico/robo%20school.jpeg) and [the front-facing Rave](../mascot%20imgs/Rave/symmetrical%20front%20facing.png) as visual comparisons. Their official equivalence is unverified.

Pico retains the compact olive chassis, cyan visor and orange chest accents. Wheels are upright wherever readable. R03-S05-SH03 shows three clearly and part of a fourth behind the chassis. The hand on the viewer’s left shows four clear digits, possibly due to overlap. Five are clear in R01-S05-SH02 and R03-S05-SH02. Occlusion prevents a universal count. Rave retains the weathered yellow and graphite biped silhouette, helmet flaps and amber eyes.

Painted metal, atmospheric depth and directional lighting hold across the series. Curved cyan valley architecture connects R01 and R03. The angular bronze skyline and arena floor connect R02 and R04. Green distress and gold reply remain distinguishable. Still review cannot verify motion, timing, final text legibility or every fine artifact.

## Technical and dashboard notes

At image-generation commit `0098e58`, all 54 narrative IDs and four end plates match the screenplays and prompt library. All are **1080 × 1920 PNG, exact 9:16**. Zero missing, unexpected, corrupt, off-ratio or exact duplicates. Checked PNG integrity, full decode and distinct SHA-256 hashes of files and decoded RGBA pixels. Similar compositions can still have different hashes.

| Source assets | Files | Bytes |
|---|---:|---:|
| Keyframes | 58 | 147,595,928 |
| Mascot references | 28 | 73,274,625 |
| Total excluding review material and Git history | 86 | 220,870,553 |

Manifest paths start at the repository root. Source lines are one-based. Each reel starts at zero. Voice references include every overlapping cue from screenplay section 5, including lines crossing cuts. Scene overlays are editorial guidance. Countdown placement follows the specific shot direction and T05. End cards use a static hold inferred from section 6. The four external outro slots are separate. Visual flags describe review priorities and never change human approval.
