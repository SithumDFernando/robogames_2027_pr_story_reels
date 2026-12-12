# RoboGames 2027 PR review cuts

These four portrait reels keep the existing picture edits and exact approved dialogue. The captions highlight selected story beats with the currently spoken word accented in each world's color. The speech follows source word alignment, and the edit files record manual picture placements in seconds. Each reel keeps a separate dialogue, ambience, original score, and effects bus for revision. The green distress signal and the gold reply share a three-note motif with distinct tone colors.

The sign-off uses the event name as plain text over the existing story card. The official branded outro and the original Reel 03 energy-signal flyer were unavailable for this review. The existing animation and end cards carry the story without adding a release date, sponsor lockup, registration call, or new narrative claim.

## Build a reel

Use Python 3, NumPy, SciPy, Pillow, DejaVu Sans, and FFmpeg with libass and libx264. Download the matching silent source listed below, then run the renderer from the repository root. The source SHA-256 in each edit guards against pulling the historical subtitle edition or a slideshow.

```sh
python scripts/render-post-v1.py R01 /path/to/silent-picture.mp4
```

The renderer writes the portrait MP4, generated ASS, stereo mix, and four stem files under `out/post-v1/<reel>/`. All score, ambience, and effects are synthesized locally from the edit parameters. The approved voice originals and the silent picture sources remain in their established locations.

## Delivery

Review MP4s are archived together on Drive. The edit manifests and renderer are the versioned Git sources. [PR review archive](https://drive.google.com/drive/folders/1AjfHlUOWxe3W8Dm-tCypfS7q5UyfJ0AX)

### R01 · The Last Hope

Establishes Pico’s world, then gives the threat and the call for a champion the largest caption beats. The score makes space for the outpost impact. The four-frame trim is at the end of the existing closing hold to fit a 60-second review export. [Silent picture source](https://drive.google.com/file/d/10Nzvwpq_jV3z7FTd6mmY0erAdKPUcCn1/view) · [Edit manifest](R01.json) · [Review MP4](https://drive.google.com/file/d/1OU1tqqgS4FLm_t-cIpyTQN8R3sY3n-2x/view?usp=drivesdk)

The 60-second export contains 1,800 frames, 8 dialogue cues, and 4 selective caption moments. Full decode passed at 1080 × 1920, 30 fps, with a stereo 48 kHz AAC mix at -15.09 LUFS and -1.35 dBTP. The Drive copy matched SHA-256 `dcd922cbb1e3771c0607473627357d7d593d49f591d34a5512ef5c1f085916e8`.

### R02 · The Answer

Carries the emerald plea into Rave’s arena and highlights the decision, open challenge, gateway, and promise. The brass-colored pulse introduces Rave’s musical motif and the reply echoes the distress signal. [Silent picture source](https://drive.google.com/file/d/17qLJCFF_z3vyxDY8ebrSM8mpYuWR1kZ7/view) · [Edit manifest](R02.json) · [Review MP4](https://drive.google.com/file/d/1vTRQRU0yulh7w50yk4iGnqjqGSGueZnt/view?usp=drivesdk)

The 55-second export contains 1,650 frames, 9 dialogue cues, and 5 selective caption moments. Full decode passed at 1080 × 1920, 30 fps, with a stereo 48 kHz AAC mix at -15.21 LUFS and -1.89 dBTP. The Drive copy matched SHA-256 `f61652c518a3b6db9009b2014875e65ad6a4c2f38b08c07d5567fdbebafa802a`.

### R03 · The Uncharted Path

Lets the reply open the reel, distinguishes the aurora from the broadcast, and highlights the moment Pico commits to finding the gateway. The Pico motif returns with a more active pulse as he rolls out. [Silent picture source](https://drive.google.com/file/d/1h_KMq9JPCW_TIizaxRQF9dmqPHJNcEwg/view) · [Edit manifest](R03.json) · [Review MP4](https://drive.google.com/file/d/1dYTQ3hmT3eY51ikpADUt0jeancBPJuTw/view?usp=drivesdk)

The 55-second export contains 1,650 frames, 10 dialogue cues, and 5 selective caption moments. Full decode passed at 1080 × 1920, 30 fps, with a stereo 48 kHz AAC mix at -15.35 LUFS and -1.37 dBTP. The Drive copy matched SHA-256 `153abd1f674c0a39ef1bbf40b87354a77c2f4f418abab511a678dbb8c8f792ef`.

### R04 · The First Challenge

Opens on the arena invitation, reserves emphasis for the champion stakes and Rave’s call, and leaves the existing visual countdown unobstructed. The original three spoken numbers are cut at their surrounding pauses to land on the baked 49, 50, and 51 second beats. [Silent picture source](https://drive.google.com/file/d/1W6VccCVeTRsKaL_iQ5PFmShGUa4UIAm7/view) · [Edit manifest](R04.json) · [Review MP4](https://drive.google.com/file/d/1CFno5yWbxUwTlYp4aL-l110vr80x-xgf/view?usp=drivesdk)

The 55-second export contains 1,650 frames, 7 dialogue cues, and 5 selective caption moments. Full decode passed at 1080 × 1920, 30 fps, with a stereo 48 kHz AAC mix at -15.07 LUFS and -2.07 dBTP. The Drive copy matched SHA-256 `ba74b9da682574cfd0d85ff9003f8064abbb16c3f557475b42552e305b866e4b`.
