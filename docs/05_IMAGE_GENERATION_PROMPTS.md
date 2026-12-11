# RoboGames 2027 — Image Generation Prompt Library

**Creative Draft V0.1 · 12 December 2026**  
**Purpose:** ChatGPT image-generation prompts for scene/shot reference artwork for the four opening reels. Every prompt is a proposed starting point, not a final approved shot.  
**Non-negotiable:** **9:16 PORTRAIT** for all reference frames, all video shots and final reels; target 1080 × 1920. Some generators may return a different portrait resolution/ratio; reframe or outpaint to exact 9:16 without distortion and verify before accepting.  
**Companions:** [Master bible](00_SERIES_MASTER_BIBLE.md), [R01](01_REEL_THE_LAST_HOPE.md), [R02](02_REEL_THE_ANSWER.md), [R03](03_REEL_THE_UNCHARTED_PATH.md), [R04](04_REEL_THE_FIRST_CHALLENGE.md).

## How to use this file

1. Select a shot by ID. Upload the mascot reference (if the shot contains one) and previously approved environment/shot references specified. For the first establishing frame, approve it before generating dependent shots. If an ID reference is not yet generated, generate it first or explicitly mark the dependency unresolved. Do not claim any of these images already exist.
2. Copy the prompt as a whole into ChatGPT image generation with the attachments. Generate a single portrait still. Approve character proportions, environment consistency, lighting and composition before requesting the next one. For first-frame motion planning, this is the intended reference composition; create end-frame variants later if motion requires them.
3. If the result drifts, edit the same image with targeted instructions instead of restarting. Example: “Preserve everything including the camera, body, environment and 9:16 portrait canvas. Correct only the wheel arrangement to match the attached Pico ground reference. Keep four upright wheels and five fingers per visible hand.” Do not accept a beautiful but wrong mascot.
4. Generate overlays and layers only after a shot is approved. For a moving character, request a separate clean background plate (same camera/lighting, character removed), then a character-only version where helpful, and optional foreground/FX plates. The final composition is always 9:16, not a single baked montage. For actual camera push, create overscan if needed. No need to regenerate every still for tiny movement.
5. Add subtitles, UI text, status overlays, title cards, countdown and existing official outro in post; image generators should not typeset these. Retain original keyframe and versioned revisions. Keep unpublished mascot art private and verify rights before external uploads/publication.

## Reference assets and priority

- `Pico_school_Cat_Mascot.png`: authoritative ground form in these four reels. Five fingers per visible hand per creator correction. `Pico_Uni_Cat_Mascot.png` is a later-form reference, **not** a prompt input for opening reel hero images unless explicitly needed for identity comparison; never accidentally render drone form.
- `Rave_Battlebot_Mascot.png`: authoritative Rave look. Use the current creator-approved rebuilt 3D model render if available and confirmed faithful. It has not been inspected in this session.
- Published Pico energy-signal flyer: required to lock R03-S03-SH01; not supplied here. Treat that shot as a provisional composition only.
- No exact approved environment images exist in this package. Referenced shot IDs refer to future accepted images, not file paths. Maintain an approved reference folder and use versioned filenames.
- Existing RoboGames outro: use actual approved video asset, not an AI image or new logo. The end cards can be built directly in editing software; optional background prompts are included at end.

## Suggested first generation pass

Start with R01-S01-SH01 (Pico city), R01-S02-SH01 (Pico hero/observatory), R01-S03-SH03 (enemy silhouette after its earlier outpost references), R02-S01-SH01 (Rave city), R02-S04-SH01 (arena) and R04-S03-SH01 (Rave hero, after staging reference). Resolve dependent shots in order. Compare them side by side for consistency, not just individual attractiveness. The style is original cinematic hybrid motion comic; use consistent accepted frames as references. Avoid spending credits generating all shots before this small style test.

## Common quality gate

Every image: 9:16 portrait; readable focal subject; no accidental lettering; intended world palette; no drift in robot identity; coherent architecture; no additional story spoilers. If a shot contains a generic robot, it must not become an unauthorized copy of either protagonist. If a shot contains the enemy, only the specified partial silhouette is visible. The tournament opponent is distinct from the enemy and is not portrayed as a villain. No gore or battle impact. Prompt details are not commands to execute actual animation; motion instructions are notes for the next production stage.

## Reel 01 — The Last Hope

World: Pico’s world. Emotional arc: Wonder → unease → fear → desperate ingenuity → suspended hope.

### R01-S01 — A world worth saving

**Scene intent:** Darkness gives way to sunrise. A city unfolds between layered mountain ridges, graceful elevated roads threading through research towers. Tiny machines travel along the routes. The viewer feels that this is a place built by curious minds, not warriors. A barely audible electronic disturbance intrudes at the edge of the warm music.

**Set continuity:** Pico city: terraced green valley, rounded ceramic-and-metal towers, cyan utility lights, elegant road loops, vegetation integrated with infrastructure; no human population required.

#### R01-S01-SH01 · 00:00–00:03 · 3s

**Attach:** Approved Pico city establishing reference once created.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: A vertical city panorama from an elevated viewpoint: mountain ridges stacked in upper half, terraced engineering city in middle, looping highway in lower foreground; small transport bots for scale.

Camera: Extreme wide, elevated view; gentle descending push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Pico city: terraced green valley, rounded ceramic-and-metal towers, cyan utility lights, elegant road loops, vegetation integrated with infrastructure; no human population required.

Light and mood: Soft honey sunrise, cool green shadows, pale mist; warm highlights without making the world yellow. Emotional beat: a world worth saving.

Performance / exact visible action: Distant worker robots move purposefully; no individual faces need designing. Pico is not visible yet. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Separate foreground road, city and distant ridge layers; drift mist and tiny light dots. Sound cue: Wind and first piano note. Narration enters. Keep layers editable and final shot 9:16.

**Save as:** `R01-S01-SH01_v001.png` (accepted version).

#### R01-S01-SH02 · 00:03–00:06 · 3s

**Attach:** R01-S01-SH01 city reference.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Street-level elevated route curving past a research tower, two tiny generic utility robots, plants and cyan lighting; observation facility visible in the distance.

Camera: Medium-wide city detail; slow pan. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Pico city: terraced green valley, rounded ceramic-and-metal towers, cyan utility lights, elegant road loops, vegetation integrated with infrastructure; no human population required.

Light and mood: Soft honey sunrise, cool green shadows, pale mist; warm highlights without making the world yellow. Emotional beat: a world worth saving.

Performance / exact visible action: Distant worker robots move purposefully; no individual faces need designing. Pico is not visible yet. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Slow pan, small vehicle motion; dissolve no text. Sound cue: Narration finishes; tiny signal chirp. Keep layers editable and final shot 9:16.

**Save as:** `R01-S01-SH02_v001.png` (accepted version).

### R01-S02 — Meet Pico

**Scene intent:** The curve becomes a contour line on a luminous display. Pico studies it, head tilted, absorbed in his work. A small radar return flickers. A second alert interrupts the first. One distant monitoring point goes dark; Pico’s cheerful expression gives way to concentration.

**Set continuity:** Observation/control room O-P: wide window overlooking valley, curved graphite console, cyan map, a few anonymous technicians in deep background.

#### R01-S02-SH01 · 00:06–00:09 · 3s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R01-S01-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico in ground form at curved console, five articulated digits visible if hands appear, box helmet and cyan face in three-quarter profile; mountain view behind; abstract contour map with no letters.

Camera: Medium over-shoulder, slight push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Observation/control room O-P: wide window overlooking valley, curved graphite console, cyan map, a few anonymous technicians in deep background.

Light and mood: Cool morning daylight and cyan reflections; first amber warning, then restrained red indicator. Emotional beat: meet pico.

Performance / exact visible action: Pico leans toward the console, tilts his head, then stills; cyan eyes shift from relaxed arcs to alert shapes. No panic. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate eye expression, subtle head tilt, map glow separately. Sound cue: Soft interface clicks. Keep layers editable and final shot 9:16.

**Save as:** `R01-S02-SH01_v001.png` (accepted version).

#### R01-S02-SH02 · 00:09–00:12 · 3s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R01-S02-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Dark cyan terrain display with abstract contour lines and one extinguished monitoring node; Pico’s green armored hand near console edge, alert light reflected in visor edge.

Camera: Insert close-up; rack focus effect. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Observation/control room O-P: wide window overlooking valley, curved graphite console, cyan map, a few anonymous technicians in deep background.

Light and mood: Cool morning daylight and cyan reflections; first amber warning, then restrained red indicator. Emotional beat: meet pico.

Performance / exact visible action: Pico leans toward the console, tilts his head, then stills; cyan eyes shift from relaxed arcs to alert shapes. No panic. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Map node flickers off; small alert pulses added in edit. Sound cue: Two warning beeps. Keep layers editable and final shot 9:16.

**Save as:** `R01-S02-SH02_v001.png` (accepted version).

### R01-S03 — The unknown threat

**Scene intent:** A cut to the frontier removes the reassuring order of the city. Dust rolls over a damaged monitoring station. A huge mechanical foot descends into the foreground. In the haze a narrow red optic becomes visible, then a second glimmer behind drifting smoke. The machine is never fully revealed. It appears to be searching, not mindlessly destroying.

**Set continuity:** Remote rocky outpost O-X with bent antenna, fractured wall panels and disconnected power; far from the city, not an active mass-casualty scene.

#### R01-S03-SH01 · 00:12–00:14 · 2s

**Attach:** R01-S01-SH01 for geological style.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Abandoned damaged remote monitoring station between steep rocky ridges, bent antenna, trailing dust, barely discernible enormous mechanical mass in far mist.

Camera: Wide, low horizon; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Remote rocky outpost O-X with bent antenna, fractured wall panels and disconnected power; far from the city, not an active mass-casualty scene.

Light and mood: Grey-green desaturation, backlit dust, narrow red optic; strong silhouette. Emotional beat: the unknown threat.

Performance / exact visible action: Threat moves deliberately, with a brief scan-like head/optic movement. No visible victims or explicit destruction sequence. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Move dust layer and faint sparks only. Sound cue: Wind; music cuts. Keep layers editable and final shot 9:16.

**Save as:** `R01-S03-SH01_v001.png` (accepted version).

#### R01-S03-SH02 · 00:14–00:16 · 2s

**Attach:** R01-S03-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: A single massive graphite mechanical foot partly entering frame above gravel beside a small damaged outpost structure; angular original armor, no recognizable franchise design.

Camera: Extreme low close-up; tiny impact shake. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Remote rocky outpost O-X with bent antenna, fractured wall panels and disconnected power; far from the city, not an active mass-casualty scene.

Light and mood: Grey-green desaturation, backlit dust, narrow red optic; strong silhouette. Emotional beat: the unknown threat.

Performance / exact visible action: Threat moves deliberately, with a brief scan-like head/optic movement. No visible victims or explicit destruction sequence. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Lower isolated foot layer a short distance, dust burst and subtle camera shake. Sound cue: One deep mechanical thud. Keep layers editable and final shot 9:16.

**Save as:** `R01-S03-SH02_v001.png` (accepted version).

#### R01-S03-SH03 · 00:16–00:19 · 3s

**Attach:** R01-S03-SH02.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Upper portion of an original towering dark robot barely visible behind fog; a narrow red optical strip and vague shoulder outline, outpost in lower edge for scale; no complete face or body.

Camera: Telephoto partial silhouette; slow tilt. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Remote rocky outpost O-X with bent antenna, fractured wall panels and disconnected power; far from the city, not an active mass-casualty scene.

Light and mood: Grey-green desaturation, backlit dust, narrow red optic; strong silhouette. Emotional beat: the unknown threat.

Performance / exact visible action: Threat moves deliberately, with a brief scan-like head/optic movement. No visible victims or explicit destruction sequence. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Drift fog over optic; pulse red faintly; cut early. Sound cue: Narration; low metallic resonance. Keep layers editable and final shot 9:16.

**Save as:** `R01-S03-SH03_v001.png` (accepted version).

### R01-S04 — Emergency discussion

**Scene intent:** A red light fills the screen, then resolves into a tactical map. Around the table, officials watch the danger zone creep toward the populated valley. Nobody has an easy answer. Pico remains quiet until the question of outside help hangs in the room. He looks up, and proposes looking beyond their own universe.

**Set continuity:** Same observation complex, command alcove C-P: central curved map table, window or wall panels matching O-P. Anonymous officials framed as silhouettes.

#### R01-S04-SH01 · 00:19–00:23 · 4s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R01-S02-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Small council of three anonymous robot silhouettes around a luminous round map table in the same green facility; Pico visible at near edge, red danger shapes approaching abstract city contours.

Camera: Wide, eye-level group; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same observation complex, command alcove C-P: central curved map table, window or wall panels matching O-P. Anonymous officials framed as silhouettes.

Light and mood: Muted cyan/green with intermittent red emergency zones; restrained overhead light. Emotional beat: emergency discussion.

Performance / exact visible action: Officials lean toward the display; one hand rests on the table. Pico’s gaze rises from map to officials. Avoid complex speaking animation; use off-screen lines and reaction shots. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Subtle map pulses; small silhouettes remain nearly static. Sound cue: P01 and first part of P02. Keep layers editable and final shot 9:16.

**Save as:** `R01-S04-SH01_v001.png` (accepted version).

#### R01-S04-SH02 · 00:23–00:26 · 3s

**Attach:** R01-S04-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Abstract map of valley with red zone encroaching on cyan settlement nodes, a generic dark hand braced on table, no typography or numbers.

Camera: Close insert on map and officials’ hands. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same observation complex, command alcove C-P: central curved map table, window or wall panels matching O-P. Anonymous officials framed as silhouettes.

Light and mood: Muted cyan/green with intermittent red emergency zones; restrained overhead light. Emotional beat: emergency discussion.

Performance / exact visible action: Officials lean toward the display; one hand rests on the table. Pico’s gaze rises from map to officials. Avoid complex speaking animation; use off-screen lines and reaction shots. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Expand red overlay slowly; shallow focus. Sound cue: P02 ends; silence. Keep layers editable and final shot 9:16.

**Save as:** `R01-S04-SH02_v001.png` (accepted version).

#### R01-S04-SH03 · 00:26–00:29 · 3s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R01-S04-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico ground mascot turns his cyan visor upward from the map, thoughtful expression, soft red reflection and green rim, anonymous officials blurred behind.

Camera: Medium close-up on Pico, slight push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same observation complex, command alcove C-P: central curved map table, window or wall panels matching O-P. Anonymous officials framed as silhouettes.

Light and mood: Muted cyan/green with intermittent red emergency zones; restrained overhead light. Emotional beat: emergency discussion.

Performance / exact visible action: Officials lean toward the display; one hand rests on the table. Pico’s gaze rises from map to officials. Avoid complex speaking animation; use off-screen lines and reaction shots. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Small head lift and eye change; keep geometry stable. Sound cue: P03. Keep layers editable and final shot 9:16.

**Save as:** `R01-S04-SH03_v001.png` (accepted version).

### R01-S05 — The last possibility

**Scene intent:** The room’s map gives way to a star-field visualization. An experimental transmitter lies ready, its circular interfaces still dark. Pico moves to the control position. The official’s question sounds less like doubt than a final test of hope. Pico answers, pauses, and presses the activation control. Rings of light wake around him.

**Set continuity:** Communications bay T-P adjoining O-P; curved console with physical activation pad, circular antenna schematic, window toward exterior transmitter tower.

#### R01-S05-SH01 · 00:29–00:34 · 5s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R01-S02-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico beside experimental communications console, concentric abstract star-map rings above the device, window shows distant transmission tower. Anonymous official reflected indistinctly.

Camera: Medium three-quarter view; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Communications bay T-P adjoining O-P; curved console with physical activation pad, circular antenna schematic, window toward exterior transmitter tower.

Light and mood: Cool cyan at first; green light sweeps across armor and walls after activation. Emotional beat: the last possibility.

Performance / exact visible action: Pico positions one hand deliberately over control; presses once. Five fingers if visible. Official remains off-camera. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate ring glow and Pico small gesture; no invented lettering. Sound cue: P04 then P05 starts. Keep layers editable and final shot 9:16.

**Save as:** `R01-S05-SH01_v001.png` (accepted version).

#### R01-S05-SH02 · 00:34–00:39 · 5s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R01-S05-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Close-up of green armored five-finger robotic hand poised over a circular physical activation pad, dark interface rings reflected in the metal, central light still dim.

Camera: Macro insert; locked camera. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Communications bay T-P adjoining O-P; curved console with physical activation pad, circular antenna schematic, window toward exterior transmitter tower.

Light and mood: Cool cyan at first; green light sweeps across armor and walls after activation. Emotional beat: the last possibility.

Performance / exact visible action: Pico positions one hand deliberately over control; presses once. Five fingers if visible. Official remains off-camera. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate simple press via alternate pose or cut; ring lights turn on in post. Sound cue: P05 finishes; click and harmonic rise. Keep layers editable and final shot 9:16.

**Save as:** `R01-S05-SH02_v001.png` (accepted version).

### R01-S06 — The distress signal

**Scene intent:** A tall transmission structure rises from the valley. Its lights awaken in sequence. A pulse of green energy shoots into the nightward sky, leaving the familiar landscape behind. The camera follows the abstract signal through a field of stars; Pico’s voice is now a broadcast travelling into an immense silence. The pulse diminishes until it is a tiny point of light.

**Set continuity:** Exterior transmitter tower T-PX, then abstract inter-universe transit space; energy visualization is metaphorical rather than a science explanation.

#### R01-S06-SH01 · 00:39–00:44 · 5s

**Attach:** R01-S01-SH01; R01-S05-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Tall elegant communications spire with circular antenna assembly rising above the green valley city, luminous emerald energy collecting at apex, darkening sky, visual scale emphasizes verticality.

Camera: Vertical extreme wide; tilt upward. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Exterior transmitter tower T-PX, then abstract inter-universe transit space; energy visualization is metaphorical rather than a science explanation.

Light and mood: Green luminous pulse against deep navy and muted stars; avoid yellow gateway appearance here. Emotional beat: the distress signal.

Performance / exact visible action: No additional characters; the broadcast is Pico’s voice. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate light accumulation then a narrow upward pulse; no explosion. Sound cue: Signal motif and D01 begins. Keep layers editable and final shot 9:16.

**Save as:** `R01-S06-SH01_v001.png` (accepted version).

#### R01-S06-SH02 · 00:44–00:51 · 7s

**Attach:** R01-S06-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Inter-universe space: deep navy darkness, fine sparse stars, isolated luminous pulse. No planetary or scientific lore, no physical portal unless explicitly specified.

Scene and subject: A small emerald pulse with fine concentric wave ripples travelling upward through dark blue cosmic space, delicate stars and wispy nebula, huge negative space, no physical portal.

Camera: Abstract cosmic tracking shot; forward drift. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Exterior transmitter tower T-PX, then abstract inter-universe transit space; energy visualization is metaphorical rather than a science explanation.

Light and mood: Green luminous pulse against deep navy and muted stars; avoid yellow gateway appearance here. Emotional beat: the distress signal.

Performance / exact visible action: No additional characters; the broadcast is Pico’s voice. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate streak and rings, receding pulse and fade. Sound cue: D01 finishes; tone fades. Keep layers editable and final shot 9:16.

**Save as:** `R01-S06-SH02_v001.png` (accepted version).

## Reel 02 — The Answer

World: Rave’s world. Emotional arc: Grandeur → curiosity → duty → excitement → hope.

### R02-S01 — Another universe

**Scene intent:** A faint green chirp carries over from the previous chapter, then an entirely new skyline fills the frame. Bronze towers and angular structures rise above a broad avenue. A huge arena anchors the city. Far below, tiny competitors and training machines hint at a culture built around practice and competition.

**Set continuity:** Rave city O-R: monumental stepped architecture, angular graphite and bronze, stadium at center, elevated transit, banners without readable text.

#### R02-S01-SH01 · 00:00–00:04 · 4s

**Attach:** Approved Rave city reference once created.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Monumental golden-bronze futuristic city with angular stepped towers and a vast oval championship stadium framed vertically, tiny transport silhouettes, early sunlight.

Camera: Extreme wide city; slow descending camera. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Rave city O-R: monumental stepped architecture, angular graphite and bronze, stadium at center, elevated transit, banners without readable text.

Light and mood: Golden morning light, deep graphite shadows, pale amber accents. Emotional beat: another universe.

Performance / exact visible action: Background figures are anonymous; no recognizable Rave hero reveal yet. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Parallax buildings and sky; subtle traffic. Sound cue: Narrator begins. Keep layers editable and final shot 9:16.

**Save as:** `R02-S01-SH01_v001.png` (accepted version).

#### R02-S01-SH02 · 00:04–00:07 · 3s

**Attach:** R02-S01-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Broad graphite-and-bronze avenue leading toward stadium, anonymous compact mechanical competitors and utility robots as small silhouettes, angular banners with no lettering.

Camera: Medium-wide public avenue; slow lateral pan. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Rave city O-R: monumental stepped architecture, angular graphite and bronze, stadium at center, elevated transit, banners without readable text.

Light and mood: Golden morning light, deep graphite shadows, pale amber accents. Emotional beat: another universe.

Performance / exact visible action: Background figures are anonymous; no recognizable Rave hero reveal yet. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Move banner strips and light points; avoid crowd animation. Sound cue: Narration concludes. Keep layers editable and final shot 9:16.

**Save as:** `R02-S01-SH02_v001.png` (accepted version).

### R02-S02 — An unexpected message

**Scene intent:** Inside a communications station, golden diagnostic lights glow steadily. An emerald waveform appears among them, unmistakably foreign. The sound of the distress call cuts through the room. An official turns sharply toward the display, trying to identify the source.

**Set continuity:** Communications room C-R: angular bronze consoles, dark graphite panels, amber edge lights, large diagnostic screen.

#### R02-S02-SH01 · 00:07–00:11 · 4s

**Attach:** R01-S06-SH02 as green signal reference.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Amber diagnostic screen with an incoming emerald waveform and circular signal icon, dark bronze housing, green reflection on nearby surface, no generated text.

Camera: Insert close-up; gentle push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Communications room C-R: angular bronze consoles, dark graphite panels, amber edge lights, large diagnostic screen.

Light and mood: Warm gold interrupted by a clear green waveform reflection. Emotional beat: an unexpected message.

Performance / exact visible action: Official seen from behind or cropped at shoulders. Reaction conveyed by head turn; no detailed design. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate waveform using vectors, flash gently. Sound cue: D01X begins. Keep layers editable and final shot 9:16.

**Save as:** `R02-S02-SH01_v001.png` (accepted version).

#### R02-S02-SH02 · 00:11–00:15 · 4s

**Attach:** R02-S02-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Anonymous angular robot official turns toward a large green waveform inside bronze communications room; silhouette, golden lights and dark consoles.

Camera: Medium rear three-quarter; slight pan. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Communications room C-R: angular bronze consoles, dark graphite panels, amber edge lights, large diagnostic screen.

Light and mood: Warm gold interrupted by a clear green waveform reflection. Emotional beat: an unexpected message.

Performance / exact visible action: Official seen from behind or cropped at shoulders. Reaction conveyed by head turn; no detailed design. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Simple head turn or cut to alternate pose; waveform continues. Sound cue: D01X ends; R01. Keep layers editable and final shot 9:16.

**Save as:** `R02-S02-SH02_v001.png` (accepted version).

### R02-S03 — The decision

**Scene intent:** A schematic of two separated universes appears over the command table. A scientist confirms that this is no ordinary message. A leader responds without hesitation. But the question of who should go remains unresolved. The room falls quiet as everyone considers the scale of the responsibility.

**Set continuity:** C-R command alcove, angular polygonal table, abstract double-field display, anonymous official silhouettes.

#### R02-S03-SH01 · 00:15–00:19 · 4s

**Attach:** R02-S02-SH02.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Inter-universe space: deep navy darkness, fine sparse stars, isolated luminous pulse. No planetary or scientific lore, no physical portal unless explicitly specified.

Scene and subject: Three anonymous robot officials around angular bronze command table, holographic two separated cosmic fields linked by a thin green path; no text.

Camera: Wide tabletop composition; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: C-R command alcove, angular polygonal table, abstract double-field display, anonymous official silhouettes.

Light and mood: Amber light balanced with green reflections; more neutral than enemy red. Emotional beat: the decision.

Performance / exact visible action: Leader framed from shoulders or behind; one composed hand gesture. Scientist and official remain off-screen or silhouette. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Pulse hologram and gentle depth shift. Sound cue: R02. Keep layers editable and final shot 9:16.

**Save as:** `R02-S03-SH01_v001.png` (accepted version).

#### R02-S03-SH02 · 00:19–00:23 · 4s

**Attach:** R02-S03-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Anonymous leader in restrained angular armor seen in profile against amber backlight, hand resting on table, other officials indistinct.

Camera: Medium silhouette close-up; locked frame. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: C-R command alcove, angular polygonal table, abstract double-field display, anonymous official silhouettes.

Light and mood: Amber light balanced with green reflections; more neutral than enemy red. Emotional beat: the decision.

Performance / exact visible action: Leader framed from shoulders or behind; one composed hand gesture. Scientist and official remain off-screen or silhouette. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Small hand movement or subtle push; no lip sync. Sound cue: R03 then R04 off-camera. Keep layers editable and final shot 9:16.

**Save as:** `R02-S03-SH02_v001.png` (accepted version).

### R02-S04 — A champion must rise

**Scene intent:** The film cuts into a vast empty arena. Rows of lights awaken from the floor toward the upper stands. Over the empty ring, the leader’s voice becomes a declaration. The scale of the arena invites the viewer to imagine standing in it. No winner is shown, and no fighter is singled out.

**Set continuity:** Championship arena A-R: oval ring, segmented dark floor, two opposite entrances, tiered stands, angular amber lighting, central unobstructed combat area.

#### R02-S04-SH01 · 00:23–00:27 · 4s

**Attach:** R02-S01-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Empty oval futuristic championship arena, segmented graphite combat floor, amber light banks, stacked audience tiers in darkness, two opposing entrance tunnels, strong vertical depth.

Camera: Extreme wide from high stands; gradual descent. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Championship arena A-R: oval ring, segmented dark floor, two opposite entrances, tiered stands, angular amber lighting, central unobstructed combat area.

Light and mood: Dramatic sequence of warm lamps illuminating dark geometry. Emotional beat: a champion must rise.

Performance / exact visible action: No hero. At most one distant maintenance silhouette; announcement is voiceover from leader. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Sequential lighting, very slow push. Sound cue: R05 begins. Keep layers editable and final shot 9:16.

**Save as:** `R02-S04-SH01_v001.png` (accepted version).

#### R02-S04-SH02 · 00:27–00:31 · 4s

**Attach:** R02-S04-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Ground-level view across the empty arena toward opposite tunnel, architectural lights awakening, overhead bronze girders, no spectators or competitors.

Camera: Low symmetrical view of ring; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Championship arena A-R: oval ring, segmented dark floor, two opposite entrances, tiered stands, angular amber lighting, central unobstructed combat area.

Light and mood: Dramatic sequence of warm lamps illuminating dark geometry. Emotional beat: a champion must rise.

Performance / exact visible action: No hero. At most one distant maintenance silhouette; announcement is voiceover from leader. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Sequential light sweep; tiny dust in beams. Sound cue: R05 ends, percussion builds. Keep layers editable and final shot 9:16.

**Save as:** `R02-S04-SH02_v001.png` (accepted version).

### R02-S05 — Opening the gateway

**Scene intent:** Mechanical rings fill the screen. In a dedicated research chamber the answering civilization activates a machine capable of connecting the two worlds. Light gathers, arcs along the frame, and opens into a golden, stable distortion. We see no location on its far side; the gateway is established, but its counterpart is not yet mapped.

**Set continuity:** Gateway facility G-R: tall ring generator on a stable platform, bronze graphite pylons, technician silhouettes at remote stations.

#### R02-S05-SH01 · 00:31–00:36 · 5s

**Attach:** R02-S03-SH01 for architecture.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Huge circular portal apparatus standing upright in bronze graphite engineering chamber, layered mechanical rings, narrow amber light traces, center dark and empty, tiny technician silhouettes far below.

Camera: Low wide, slow upward tilt. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Gateway facility G-R: tall ring generator on a stable platform, bronze graphite pylons, technician silhouettes at remote stations.

Light and mood: Dark chamber shifting to brilliant gold, controlled highlights and deep shadow. Emotional beat: opening the gateway.

Performance / exact visible action: No character close-ups; anonymous technician silhouettes only for scale. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Rotate graphic rings independently; lights gather at center. Sound cue: Mechanical rise and deep hum. Keep layers editable and final shot 9:16.

**Save as:** `R02-S05-SH01_v001.png` (accepted version).

#### R02-S05-SH02 · 00:36–00:41 · 5s

**Attach:** R02-S05-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Same upright ring apparatus now containing a stable luminous golden spatial distortion, concentric arcs and sparse particles, opaque luminous center with no person or recognizable destination.

Camera: Medium symmetrical view; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Gateway facility G-R: tall ring generator on a stable platform, bronze graphite pylons, technician silhouettes at remote stations.

Light and mood: Dark chamber shifting to brilliant gold, controlled highlights and deep shadow. Emotional beat: opening the gateway.

Performance / exact visible action: No character close-ups; anonymous technician silhouettes only for scale. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate rotating rings, distortion and particles; keep chamber geometry stable. Sound cue: Resonant pulse; S01. Keep layers editable and final shot 9:16.

**Save as:** `R02-S05-SH02_v001.png` (accepted version).

### R02-S06 — The promise

**Scene intent:** The gateway’s golden light sweeps across the frame and becomes a new signal travelling into the same vast darkness from Reel 01. The reply sounds calm and certain. What was a desperate plea has become a commitment. The music lifts, and the shot fades before showing the recipient.

**Set continuity:** Abstract inter-universe space matching R01 signal framing; a gold communication pulse distinct from physical gateway.

#### R02-S06-SH01 · 00:41–00:45 · 4s

**Attach:** R02-S05-SH02; R01-S06-SH02.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Inter-universe space: deep navy darkness, fine sparse stars, isolated luminous pulse. No planetary or scientific lore, no physical portal unless explicitly specified.

Scene and subject: Golden luminous energy ring dissolving into a compact outgoing pulse, dark cosmic backdrop with fine star field, no portal crossing.

Camera: Close abstract detail; slow pullback. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Abstract inter-universe space matching R01 signal framing; a gold communication pulse distinct from physical gateway.

Light and mood: Warm gold against midnight blue; visual echo of green pulse. Emotional beat: the promise.

Performance / exact visible action: No characters; reply spoken as a transmission. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Ring shrinks into a streak; glow remains controlled. Sound cue: A01 starts. Keep layers editable and final shot 9:16.

**Save as:** `R02-S06-SH01_v001.png` (accepted version).

#### R02-S06-SH02 · 00:45–00:49 · 4s

**Attach:** R01-S06-SH02; R02-S06-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Inter-universe space: deep navy darkness, fine sparse stars, isolated luminous pulse. No planetary or scientific lore, no physical portal unless explicitly specified.

Scene and subject: Single golden signal pulse moving across deep navy space toward distant darkness, delicate concentric ripples reminiscent of the original green distress pulse.

Camera: Wide cosmic view; tracking drift. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Abstract inter-universe space matching R01 signal framing; a gold communication pulse distinct from physical gateway.

Light and mood: Warm gold against midnight blue; visual echo of green pulse. Emotional beat: the promise.

Performance / exact visible action: No characters; reply spoken as a transmission. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Forward motion and fade; add subtle waveform motif. Sound cue: A01 finishes; hopeful chord. Keep layers editable and final shot 9:16.

**Save as:** `R02-S06-SH02_v001.png` (accepted version).

## Reel 03 — The Uncharted Path

World: Pico’s world. Emotional arc: Relief → wonder → uncertainty → trust → adventure.

### R03-S01 — Someone answered

**Scene intent:** The familiar observation room is quiet. A golden waveform breaks the stillness and the same voice from the previous reel speaks. Pico looks up from the console. The realization arrives slowly: the universe has answered. He calls out softly, more relieved than triumphant.

**Set continuity:** O-P from Reel 01, same console, panoramic valley window and curved panels; later time of day, no architectural redesign.

#### R03-S01-SH01 · 00:00–00:03 · 3s

**Attach:** R01-S02-SH02; R02-S06-SH02.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Same curved observation console from R01, gold waveform suddenly appearing against cyan contour display, no text, gold reflection on dark metal.

Camera: Macro console close-up; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: O-P from Reel 01, same console, panoramic valley window and curved panels; later time of day, no architectural redesign.

Light and mood: Dim cool blue-green, with gold reflected on the visor and control surface. Emotional beat: someone answered.

Performance / exact visible action: Pico looks up, cyan eyes widen, then soften. A brief still moment before his line. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate waveform and golden pulse in edit. Sound cue: Signal motif; A01X. Keep layers editable and final shot 9:16.

**Save as:** `R03-S01-SH01_v001.png` (accepted version).

#### R03-S01-SH02 · 00:03–00:07 · 4s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R01-S02-SH01; R03-S01-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico ground robot at the same console, cyan visor eyes open in surprised relief, gold screen reflection, dim observatory and valley window behind.

Camera: Medium front three-quarter; push-in. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: O-P from Reel 01, same console, panoramic valley window and curved panels; later time of day, no architectural redesign.

Light and mood: Dim cool blue-green, with gold reflected on the visor and control surface. Emotional beat: someone answered.

Performance / exact visible action: Pico looks up, cyan eyes widen, then soften. A brief still moment before his line. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Subtle eye change and head turn; no new body parts. Sound cue: P06; soft piano. Keep layers editable and final shot 9:16.

**Save as:** `R03-S01-SH02_v001.png` (accepted version).

### R03-S02 — Something in the sky

**Scene intent:** An unfamiliar diagnostic tone sounds. Pico turns toward the panoramic window. In the distance, a slender golden aurora forms over a mountain ridge, illuminating the night sky without revealing the gateway itself. It feels too unusual to be a natural phenomenon. Pico watches, then returns to the scanner.

**Set continuity:** Same O-P window; distant wilderness beyond known routes, layered mountains. Golden energy is remote, not a nearby beam or visible portal.

#### R03-S02-SH01 · 00:07–00:11 · 4s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R03-S01-SH02.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico ground form seen from behind at panoramic observatory window, distant layered mountains in cool twilight, a delicate golden aurora just forming above remote ridge, no visible portal.

Camera: Over-shoulder toward window; slow track. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same O-P window; distant wilderness beyond known routes, layered mountains. Golden energy is remote, not a nearby beam or visible portal.

Light and mood: Cool twilight valley with a restrained gold ribbon beyond distant ridge. Emotional beat: something in the sky.

Performance / exact visible action: Pico turns his head toward the horizon; silhouette shows four-wheel form. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Separate window, character silhouette, mountains and aurora; gentle drifting glow. Sound cue: S02; airy swell. Keep layers editable and final shot 9:16.

**Save as:** `R03-S02-SH01_v001.png` (accepted version).

#### R03-S02-SH02 · 00:11–00:15 · 4s

**Attach:** R03-S02-SH01; R01-S01-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Distant mountains and green technological valley at twilight, slender gold atmospheric ribbon above remote ridge, small city lights below, no ring, no portal, no figure.

Camera: Wide exterior horizon view; locked camera. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same O-P window; distant wilderness beyond known routes, layered mountains. Golden energy is remote, not a nearby beam or visible portal.

Light and mood: Cool twilight valley with a restrained gold ribbon beyond distant ridge. Emotional beat: something in the sky.

Performance / exact visible action: Pico turns his head toward the horizon; silhouette shows four-wheel form. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate aurora in restrained waves; subtle cloud drift. Sound cue: Wonder beat; soft signal motif. Keep layers editable and final shot 9:16.

**Save as:** `R03-S02-SH02_v001.png` (accepted version).

### R03-S03 — The discovery

**Scene intent:** Pico returns to the console and scans the anomaly. The display resolves a bright golden point near the edge of mapped territory. The coordinates remain uncertain. An official asks whether he can locate the source. Pico studies the signal, then answers with a confidence earned through expertise: he can follow it. This is the key visual bridge to the already published flyer.

**Set continuity:** O-P scanning station; terrain map, abstract layers and a single golden energy marker. Match actual flyer layout after it is supplied; do not claim this draft matches it.

#### R03-S03-SH01 · 00:15–00:20 · 5s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R01-S02-SH01; published energy-signal flyer REQUIRED before locking.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico ground mascot studying a broad terrain display with abstract contour lines and a single bright golden energy point near unmapped mountain region; cyan glass, green armor, coherent five-finger hand if shown; leave clean interface space for post text.

Camera: Over-shoulder hero composition; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: O-P scanning station; terrain map, abstract layers and a single golden energy marker. Match actual flyer layout after it is supplied; do not claim this draft matches it.

Light and mood: Cyan interface with gold marker; restrained room light supports readability. Emotional beat: the discovery.

Performance / exact visible action: Pico actively operates scanner, checks map and looks toward the off-screen official. His face shows concentration, then resolve. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate scan sweep and marker pulse. Sound cue: P07; P08 begins. Keep layers editable and final shot 9:16.

**Save as:** `R03-S03-SH01_v001.png` (accepted version).

#### R03-S03-SH02 · 00:20–00:24 · 4s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R03-S03-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico in same room turns toward an off-screen official, confident but humble cyan expression, golden map glow on visor, blurred console behind.

Camera: Medium close-up, eye-level; hold. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: O-P scanning station; terrain map, abstract layers and a single golden energy marker. Match actual flyer layout after it is supplied; do not claim this draft matches it.

Light and mood: Cyan interface with gold marker; restrained room light supports readability. Emotional beat: the discovery.

Performance / exact visible action: Pico actively operates scanner, checks map and looks toward the off-screen official. His face shows concentration, then resolve. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Eye change and small nod. Sound cue: P08 ends; P09. Keep layers editable and final shot 9:16.

**Save as:** `R03-S03-SH02_v001.png` (accepted version).

### R03-S04 — The mission

**Scene intent:** The map expands to reveal uncharted terrain. The official does not ask Pico to fight the enemy. His task is to locate the gateway and guide the champion back. Pico accepts without ceremony. A mission overlay confirms that the route is not yet known, but the objective is clear.

**Set continuity:** Same command alcove C-P; route schematic from city toward unmapped region, no precise gateway coordinates.

#### R03-S04-SH01 · 00:24–00:29 · 5s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R01-S04-SH01; R03-S03-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico beside enlarged abstract terrain map in command alcove, incomplete path fading into unmapped mountain contours, anonymous official silhouette opposite, golden marker offset from route.

Camera: Medium-wide map table; gentle orbit illusion. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same command alcove C-P; route schematic from city toward unmapped region, no precise gateway coordinates.

Light and mood: Cool cyan and green with amber/gold objective marker; no red alarm dominance. Emotional beat: the mission.

Performance / exact visible action: Pico listens then nods; official off-camera or dark silhouette at edge. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate route trace ending before marker; overlay actual wording separately. Sound cue: P10. Keep layers editable and final shot 9:16.

**Save as:** `R03-S04-SH01_v001.png` (accepted version).

#### R03-S04-SH02 · 00:29–00:33 · 4s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R03-S04-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico nods with attentive cyan visor eyes; map light illuminates olive armor, open dark space beside face for a small mission interface added later.

Camera: Close-up reaction; gentle push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same command alcove C-P; route schematic from city toward unmapped region, no precise gateway coordinates.

Light and mood: Cool cyan and green with amber/gold objective marker; no red alarm dominance. Emotional beat: the mission.

Performance / exact visible action: Pico listens then nods; official off-camera or dark silhouette at edge. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Tiny nod, interface slides in post. Sound cue: P11; confirmation chime. Keep layers editable and final shot 9:16.

**Save as:** `R03-S04-SH02_v001.png` (accepted version).

### R03-S05 — Preparation

**Scene intent:** The rhythm quickens. We see a heavy road wheel, a diagnostic connector and Pico’s face as the navigation system comes online. The sequence is tactile and practical. He is preparing with the tools he has, not receiving a magical upgrade. His aerial form is not revealed.

**Set continuity:** Departure bay D-P: simple green/cyan workshop, graphite floor with wheel tracks, charging console and open exit.

#### R03-S05-SH01 · 00:33–00:36 · 3s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Close-up of one of Pico’s four upright thick road wheels with worn rubber tread and mechanical rim, green chassis behind, workshop floor and cyan utility reflections.

Camera: Macro wheel detail; short lateral slide. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Departure bay D-P: simple green/cyan workshop, graphite floor with wheel tracks, charging console and open exit.

Light and mood: Focused workshop strip lights, cyan screen glow and warm light at open exit. Emotional beat: preparation.

Performance / exact visible action: Ground-mode Pico checks systems; hands and wheels remain faithful to mascot. No transformation. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Wheel rotates slightly or use alternate frame; no rotor visible. Sound cue: Mechanical engagement click. Keep layers editable and final shot 9:16.

**Save as:** `R03-S05-SH01_v001.png` (accepted version).

#### R03-S05-SH02 · 00:36–00:39 · 3s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R03-S05-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico ground robot’s green five-finger hand near charging/diagnostic interface in departure bay, simple physical connectors and cyan indicator lights, no typography.

Camera: Insert diagnostic console; fast cut. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Departure bay D-P: simple green/cyan workshop, graphite floor with wheel tracks, charging console and open exit.

Light and mood: Focused workshop strip lights, cyan screen glow and warm light at open exit. Emotional beat: preparation.

Performance / exact visible action: Ground-mode Pico checks systems; hands and wheels remain faithful to mascot. No transformation. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Indicator lights sequence; hand motion optional. Sound cue: Two tactile clicks. Keep layers editable and final shot 9:16.

**Save as:** `R03-S05-SH02_v001.png` (accepted version).

#### R03-S05-SH03 · 00:39–00:42 · 3s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R03-S05-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Full ground-form Pico with four upright road wheels, visor bright cyan, standing in workshop doorway with warm light beyond, original proportions intact.

Camera: Medium frontal hero frame; slight push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Departure bay D-P: simple green/cyan workshop, graphite floor with wheel tracks, charging console and open exit.

Light and mood: Focused workshop strip lights, cyan screen glow and warm light at open exit. Emotional beat: preparation.

Performance / exact visible action: Ground-mode Pico checks systems; hands and wheels remain faithful to mascot. No transformation. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Blink, head lift, tiny wheel movement. Sound cue: S03; music swells. Keep layers editable and final shot 9:16.

**Save as:** `R03-S05-SH03_v001.png` (accepted version).

### R03-S06 — The first step

**Scene intent:** The world opens around Pico. A long road winds away from the city into mountains, the golden glow barely visible above the farthest ridge. He pauses at the boundary of familiar territory. The narrator invites the viewer to see this as their own first step. Pico moves forward, small against the scale of the unknown. Cut before any challenge or transformation.

**Set continuity:** Outskirts D-PX, road starts at city boundary and winds into unexplored landscape. No portal visible; no battle or traversal montage.

#### R03-S06-SH01 · 00:42–00:46 · 4s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R03-S02-SH02; R03-S05-SH03.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Pico ground-form rover at start of winding paved road, city structures behind at edge, tall layered mountains ahead, faint gold aurora on distant ridge, open vertical depth.

Camera: Low rear three-quarter; slow pullback. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Outskirts D-PX, road starts at city boundary and winds into unexplored landscape. No portal visible; no battle or traversal montage.

Light and mood: Cool green dawn or twilight consistent with preceding scenes; use twilight for draft, pale gold horizon. Emotional beat: the first step.

Performance / exact visible action: Rear three-quarter Pico, then moves a short distance forward; determined but not heroic invulnerability. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Slow wheel roll or short translation, background parallax. Sound cue: N04 begins; motor softly. Keep layers editable and final shot 9:16.

**Save as:** `R03-S06-SH01_v001.png` (accepted version).

#### R03-S06-SH02 · 00:46–00:51 · 5s

**Attach:** Pico_school_Cat_Mascot.png; approved Pico ground style sheet if available; R03-S06-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Pico world: muted olive/green, cyan engineering lights, curved technology and natural landscape; red only for threat or alert, gold only for reply/gateway signature. Use the specific lighting in this shot rather than a uniform green tint.

Scene and subject: Tiny recognizable green Pico driving just a short distance onto a long winding road leading through vast twilight mountains, green city behind, subtle golden sky signal far away, no gateway ring.

Camera: Extreme wide high angle; pullback. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Outskirts D-PX, road starts at city boundary and winds into unexplored landscape. No portal visible; no battle or traversal montage.

Light and mood: Cool green dawn or twilight consistent with preceding scenes; use twilight for draft, pale gold horizon. Emotional beat: the first step.

Performance / exact visible action: Rear three-quarter Pico, then moves a short distance forward; determined but not heroic invulnerability. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Pico is explicitly visible, use the attached Pico school mascot as identity lock: olive green plated compact robot, black box visor, cyan digital expression, orange chest accents, four upright road wheels, five articulated fingers per visible hand. Preserve face, silhouette, wheel count and proportions; no drone rotors, legs or redesign. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Pan/zoom out; character movement restrained; road stays fixed. Sound cue: N04 ends; adventurous chord. Keep layers editable and final shot 9:16.

**Save as:** `R03-S06-SH02_v001.png` (accepted version).

## Reel 04 — The First Challenge

World: Rave’s world. Emotional arc: Celebration → anticipation → intimacy → resolve → adrenaline.

### R04-S01 — The tournament begins

**Scene intent:** The skyline from Reel 02 returns at night, now alive with fireworks. Gold reflections ripple across bronze towers. The stadium glows like a beacon and anonymous spectators head toward it. The announcer’s voice reaches the public spaces as anticipation rises.

**Set continuity:** Same O-R city and A-R arena; nighttime festival, illuminated banners, distant spectators, no new landmarks required.

#### R04-S01-SH01 · 00:00–00:04 · 4s

**Attach:** R02-S01-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Same golden-bronze skyline and giant oval stadium at night, fireworks fanning upward above towers, amber streets, spectators only as tiny silhouettes, clean vertical composition.

Camera: Extreme wide vertical city night; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same O-R city and A-R arena; nighttime festival, illuminated banners, distant spectators, no new landmarks required.

Light and mood: Golden fireworks against deep graphite/navy, amber windows, restrained green callback if used on public screen. Emotional beat: the tournament begins.

Performance / exact visible action: Small crowd silhouettes only; avoid distinct designs. Rave not yet shown. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Animate fireworks and smoke separately, parallax city. Sound cue: Firework pops; T01 starts. Keep layers editable and final shot 9:16.

**Save as:** `R04-S01-SH01_v001.png` (accepted version).

#### R04-S01-SH02 · 00:04–00:07 · 3s

**Attach:** R02-S04-SH01; R04-S01-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Crowd silhouettes flowing toward monumental arena entrance under gold spotlights, angular architecture and unlettered banners, festival atmosphere without distinct crowd faces.

Camera: Wide approach to stadium; low angle. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same O-R city and A-R arena; nighttime festival, illuminated banners, distant spectators, no new landmarks required.

Light and mood: Golden fireworks against deep graphite/navy, amber windows, restrained green callback if used on public screen. Emotional beat: the tournament begins.

Performance / exact visible action: Small crowd silhouettes only; avoid distinct designs. Rave not yet shown. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Tiny silhouette movement or light sweeps; banners sway. Sound cue: T01 ends; crowd rises. Keep layers editable and final shot 9:16.

**Save as:** `R04-S01-SH02_v001.png` (accepted version).

### R04-S02 — The challengers

**Scene intent:** A rapid montage takes us behind the spectacle. A heavy mechanical hand closes, armored boots step onto the staging floor, and several indistinct competitors prepare. They are individuals with their own ambitions, but none is identified as a villain or a champion. The announcer sets the stakes: each will be tested.

**Set continuity:** Shared athlete staging area adjacent to arena, industrial racks, floor markings, amber lamps.

#### R04-S02-SH01 · 00:07–00:09 · 2s

**Attach:** R04-S01-SH02 for palette.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Anonymous competitor’s dark mechanical fist closing near training rack, angular armor unlike Rave, amber light catching knuckles, no identifiable face.

Camera: Macro insert; locked frame. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Shared athlete staging area adjacent to arena, industrial racks, floor markings, amber lamps.

Light and mood: Warm gold highlights, dark graphite, quick light accents. Emotional beat: the challengers.

Performance / exact visible action: Anonymous silhouettes with varied proportions; no Rave lookalikes, no detailed opponents. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Two still poses or small rigid motion. Sound cue: Metal click; T02 begins. Keep layers editable and final shot 9:16.

**Save as:** `R04-S02-SH01_v001.png` (accepted version).

#### R04-S02-SH02 · 00:09–00:11 · 2s

**Attach:** R04-S02-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Anonymous heavy armored robot boots on graphite staging floor, strip lights reflected in metal, other blurred legs far behind, no yellow hero design.

Camera: Extreme low angle; short slide. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Shared athlete staging area adjacent to arena, industrial racks, floor markings, amber lamps.

Light and mood: Warm gold highlights, dark graphite, quick light accents. Emotional beat: the challengers.

Performance / exact visible action: Anonymous silhouettes with varied proportions; no Rave lookalikes, no detailed opponents. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Simple step via pose cut; avoid foot morphing. Sound cue: Footstep percussion. Keep layers editable and final shot 9:16.

**Save as:** `R04-S02-SH02_v001.png` (accepted version).

#### R04-S02-SH03 · 00:11–00:14 · 3s

**Attach:** R04-S02-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Several anonymous competitor silhouettes at staging racks, varied original mechanical shapes, backlit by amber strips, no full facial detail, no weapons foregrounded.

Camera: Medium-wide silhouette line; slow lateral drift. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Shared athlete staging area adjacent to arena, industrial racks, floor markings, amber lamps.

Light and mood: Warm gold highlights, dark graphite, quick light accents. Emotional beat: the challengers.

Performance / exact visible action: Anonymous silhouettes with varied proportions; no Rave lookalikes, no detailed opponents. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Light sweeps, minimal movement. Sound cue: T02 ends; sudden muffled ambience. Keep layers editable and final shot 9:16.

**Save as:** `R04-S02-SH03_v001.png` (accepted version).

### R04-S03 — Meet Rave

**Scene intent:** The crowd becomes distant. In a quiet room, Rave sits alone, looking at his hands. A nearby display carries the same emergency broadcast from Pico’s world. We hear a familiar phrase. Rave looks up. For the first time the spectacle of the tournament has a personal meaning: someone beyond this world is waiting for help.

**Set continuity:** Preparation room L-R, graphite bench, angular bronze panels, single small broadcast display and doorway toward tunnel.

#### R04-S03-SH01 · 00:14–00:19 · 5s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R04-S02-SH03.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Rave mascot seated on graphite bench in quiet angular locker/preparation room, yellow-black weathered armor, rounded box visor and amber eyes, original compact proportions, hands relaxed, small green broadcast screen nearby.

Camera: Medium-wide intimate composition; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Preparation room L-R, graphite bench, angular bronze panels, single small broadcast display and doorway toward tunnel.

Light and mood: Muted amber, soft green from the display, intimate shadows. Emotional beat: meet rave.

Performance / exact visible action: Rave’s existing yellow/graphite design, seated or leaning if rig allows; hands relaxed, visor attentive. He does not speak in this draft. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Subtle eye movement and breathing-like torso motion only; optional 3D seated render. Sound cue: Muffled crowd; room tone. Keep layers editable and final shot 9:16.

**Save as:** `R04-S03-SH01_v001.png` (accepted version).

#### R04-S03-SH02 · 00:19–00:23 · 4s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R04-S03-SH01; R01-S06-SH02.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Rave looks up toward offscreen display, warm amber eyes and a subtle green reflected waveform on black visor, recognizable helmet and side plate, no human mouth or redesign.

Camera: Close-up visor; slight push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Preparation room L-R, graphite bench, angular bronze panels, single small broadcast display and doorway toward tunnel.

Light and mood: Muted amber, soft green from the display, intimate shadows. Emotional beat: meet rave.

Performance / exact visible action: Rave’s existing yellow/graphite design, seated or leaning if rig allows; hands relaxed, visor attentive. He does not speak in this draft. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Eye expression changes from thoughtful to focused. Sound cue: D01Y; quiet pulse. Keep layers editable and final shot 9:16.

**Save as:** `R04-S03-SH02_v001.png` (accepted version).

### R04-S04 — The decision

**Scene intent:** Rave rises. There is no boast, no speech to the audience. A fist closes as the announcer calls his name from beyond the room. His visor expression steadies. The narrator reframes the moment as a choice to accept a challenge, rather than a promise of victory.

**Set continuity:** L-R same bench and doorway; warm tunnel light begins spilling into the room.

#### R04-S04-SH01 · 00:23–00:27 · 4s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R04-S03-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Rave’s original yellow graphite armored hand closing deliberately, matching arm and chest details, shallow depth, muted amber locker light, correct existing hand geometry.

Camera: Close-up hand and torso; subtle upward tilt. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: L-R same bench and doorway; warm tunnel light begins spilling into the room.

Light and mood: Gold rim and dark background; brighter doorway creates destination. Emotional beat: the decision.

Performance / exact visible action: Rave stands, closes one fist, turns toward exit. Use the existing animation/rig if available and appropriate; actual animation inventory unverified. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Use alternate poses or rigid rig; no invented fingers. Sound cue: N05; metallic click. Keep layers editable and final shot 9:16.

**Save as:** `R04-S04-SH01_v001.png` (accepted version).

#### R04-S04-SH02 · 00:27–00:31 · 4s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R04-S03-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Rave standing in same preparation room facing luminous tunnel doorway, compact bipedal stance, amber eyes focused, yellow and graphite armor unchanged.

Camera: Medium full-body three-quarter; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: L-R same bench and doorway; warm tunnel light begins spilling into the room.

Light and mood: Gold rim and dark background; brighter doorway creates destination. Emotional beat: the decision.

Performance / exact visible action: Rave stands, closes one fist, turns toward exit. Use the existing animation/rig if available and appropriate; actual animation inventory unverified. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Small weight shift and head turn; hold at name call. Sound cue: T03; rising percussion. Keep layers editable and final shot 9:16.

**Save as:** `R04-S04-SH02_v001.png` (accepted version).

### R04-S05 — Entering the arena

**Scene intent:** The first footsteps echo against the tunnel floor. From behind, Rave walks toward an opening of dazzling gold. Each step brings the crowd closer. The camera holds low enough to feel his scale and then widens as he steps into light. No narration interrupts this moment; the audience should feel the excitement of entering a competition.

**Set continuity:** Arena tunnel T-R attached to A-R, segmented graphite floor, angular bronze frames, gold light opening ahead.

#### R04-S05-SH01 · 00:31–00:35 · 4s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R04-S04-SH02.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Rave’s recognizable yellow graphite armored boots stepping along segmented dark tunnel floor, warm arena light stretching ahead, no other fighters.

Camera: Low close-up tracking; forward movement. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Arena tunnel T-R attached to A-R, segmented graphite floor, angular bronze frames, gold light opening ahead.

Light and mood: Strong backlight, deep shadows and increasingly warm rim lighting. Emotional beat: entering the arena.

Performance / exact visible action: Rave walks naturally, not sprinting or attacking. His movement is a candidate for existing 3D animation; match continuity with illustrated shots. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Existing 3D walk clip if verified, otherwise two pose cuts and floor pan. Sound cue: Two synced heavy footsteps. Keep layers editable and final shot 9:16.

**Save as:** `R04-S05-SH01_v001.png` (accepted version).

#### R04-S05-SH02 · 00:35–00:39 · 4s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R04-S05-SH01; R02-S04-SH02.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Rave viewed from behind walking toward a vast brightly lit arena opening through angular dark bronze tunnel, original compact biped silhouette and yellow armor, luminous gold edges.

Camera: Rear full-body tracking; slow approach. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Arena tunnel T-R attached to A-R, segmented graphite floor, angular bronze frames, gold light opening ahead.

Light and mood: Strong backlight, deep shadows and increasingly warm rim lighting. Emotional beat: entering the arena.

Performance / exact visible action: Rave walks naturally, not sprinting or attacking. His movement is a candidate for existing 3D animation; match continuity with illustrated shots. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Short 3D walk or layered translation with pose changes; depth push. Sound cue: Crowd builds; music swells. Keep layers editable and final shot 9:16.

**Save as:** `R04-S05-SH02_v001.png` (accepted version).

#### R04-S05-SH03 · 00:39–00:43 · 4s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R04-S05-SH02; R02-S04-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Rave stepping out of shadow at arena threshold, bright oval ring ahead, audience tiers hinted beyond gold lights, figure small but clearly yellow/graphite.

Camera: Wide silhouette threshold; slow pullback. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Arena tunnel T-R attached to A-R, segmented graphite floor, angular bronze frames, gold light opening ahead.

Light and mood: Strong backlight, deep shadows and increasingly warm rim lighting. Emotional beat: entering the arena.

Performance / exact visible action: Rave walks naturally, not sprinting or attacking. His movement is a candidate for existing 3D animation; match continuity with illustrated shots. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Light bloom controlled; silhouette movement into light. Sound cue: Full crowd and musical crest. Keep layers editable and final shot 9:16.

**Save as:** `R04-S05-SH03_v001.png` (accepted version).

### R04-S06 — The first challenge

**Scene intent:** A wide arena shot reveals the distance between Rave and his first opponent. The opponent is a neutral, anonymous silhouette: a fellow competitor, not the enemy from Pico’s world. Rave settles into a ready stance. The announcer calls the fighters to prepare. Three beats follow. At one, the screen cuts to darkness before any strike is thrown.

**Set continuity:** Same A-R arena now filled with implied audience silhouettes, two opposing entrances, segmented floor and amber lights.

#### R04-S06-SH01 · 00:43–00:46 · 3s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R02-S04-SH01; R04-S05-SH03.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Two distinct robot competitors far apart in same enormous oval arena, Rave yellow graphite compact silhouette on near side, anonymous dark neutral opponent far side, tiered crowd reduced to indistinct shapes, dramatic gold lights.

Camera: Extreme wide ring view; slow push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same A-R arena now filled with implied audience silhouettes, two opposing entrances, segmented floor and amber lights.

Light and mood: Warm arena spotlight, graphite ring, clear silhouettes; no hostile red enemy motif. Emotional beat: the first challenge.

Performance / exact visible action: Rave assumes a controlled ready pose. Anonymous opponent opposite, no specific powers or fight choreography. Both appear capable. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Small stance adjustment only; crowd light movement. Sound cue: T04. Keep layers editable and final shot 9:16.

**Save as:** `R04-S06-SH01_v001.png` (accepted version).

#### R04-S06-SH02 · 00:46–00:49 · 3s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R04-S06-SH01.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Rave in ready stance, recognizable original yellow graphite armor and focused amber visor, opposing competitor soft out-of-focus in distance, clean ring floor.

Camera: Medium low three-quarter; slight push. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same A-R arena now filled with implied audience silhouettes, two opposing entrances, segmented floor and amber lights.

Light and mood: Warm arena spotlight, graphite ring, clear silhouettes; no hostile red enemy motif. Emotional beat: the first challenge.

Performance / exact visible action: Rave assumes a controlled ready pose. Anonymous opponent opposite, no specific powers or fight choreography. Both appear capable. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Tiny weight shift and eye focus; no attack. Sound cue: Music narrows to pulse. Keep layers editable and final shot 9:16.

**Save as:** `R04-S06-SH02_v001.png` (accepted version).

#### R04-S06-SH03 · 00:49–00:52 · 3s

**Attach:** Rave_Battlebot_Mascot.png; approved Rave style sheet if available; R04-S06-SH02.

**Copy-paste prompt:**

```text
Create ONE still reference image, not a collage, storyboard grid, poster mockup or video. Exact 9:16 portrait composition, target 1080 × 1920 or higher at the same ratio. Compose vertically from the start, no landscape crops or letterbox bars. Keep main subject and important details within central 80% width and central ~70% height where framing allows; leave room at bottom for subtitles and on right for social controls. Do not stretch geometry. No rendered words, captions, logos, watermarks, UI lettering, numbers or extra panels; editorial graphics will be added separately. No real-world brands, copied franchise robots, human lips, or invented mascot accessories.

Original cinematic science-fiction motion-comic keyframe: richly painted stylized 2D illustration with subtle 3D-like volume, tactile worn metal, clean silhouettes, controlled atmospheric depth, deliberate lighting, crisp focal detail and painterly peripheral detail. Sophisticated, readable on a phone; not photorealistic, not flat vector clip art, not a generic cartoon. Consistent world and character proportions; no imitation of a named franchise or artist.

Rave world: graphite, warm bronze and gold, monumental angular civic architecture, amber highlights; emerald only for the incoming distress signal. Use the specific lighting in this shot rather than uniform yellow tint.

Scene and subject: Rave’s focused amber eyes on black visor, original helmet detail and gold arena reflection, dark negative space for countdown added in editor, no printed numbers.

Camera: Tight visor close-up; hold. Create a strong single-frame composition at the described camera angle. Stage depth through distinct foreground, middle ground and background where appropriate; use scale and contrast to lead the eye to the main subject. Do not introduce unrelated objects or characters.

Environment: Same A-R arena now filled with implied audience silhouettes, two opposing entrances, segmented floor and amber lights.

Light and mood: Warm arena spotlight, graphite ring, clear silhouettes; no hostile red enemy motif. Emotional beat: the first challenge.

Performance / exact visible action: Rave assumes a controlled ready pose. Anonymous opponent opposite, no specific powers or fight choreography. Both appear capable. Depict only the visible moment specified above; do not combine multiple poses or show events before/after the shot.

When Rave is explicitly visible, use attached Rave battlebot mascot and approved rebuilt model reference if provided: compact yellow-and-graphite weathered biped, black digital visor and amber eyes, distinctive helmet/side details, original hands and proportions. No extra limbs, wheels, wings, weapons or invented facial anatomy. Keep intended cropping natural.

Keep the same accepted set geometry, character materials, orientation and proportions as attached references; adapt the pose and framing only. If no hero is specified, do not insert Pico or Rave. Do not show future events, the final reunion, or the enemy’s full design.
```

**After image approval:** Hold steady, subtle reflection flicker; overlay countdown in post. Sound cue: T05; cut at one. Keep layers editable and final shot 9:16.

**Save as:** `R04-S06-SH03_v001.png` (accepted version).

## Optional ending-card background prompts (four assets)

These are not additional narrative scenes. Use a plain editor-generated dark background instead if sufficient; do not use AI for lettering. Existing outro must be supplied as a video, not generated.

### R01-END — The Last Hope

```text
Create one exact 9:16 portrait 1080 × 1920 background plate for a cinematic sci-fi motion-comic end card. Deep charcoal-green with delicate cyan/olive accents, extremely subtle atmospheric texture and a small faint circular signal motif near the edge, plenty of dark clean central space for typography to be added later, refined and uncluttered, no subjects, no text, no letters, no numbers, no logo, no watermark, no frame or border. Match the preceding approved keyframe palette.
```

Add in edit: **SIGNAL TRANSMITTED / AWAITING RESPONSE…**. Use only one dominant headline. Hold from 00:51–00:55, then existing 9:16 RoboGames outro.

### R02-END — The Answer

```text
Create one exact 9:16 portrait 1080 × 1920 background plate for a cinematic sci-fi motion-comic end card. Deep graphite-brown with restrained amber-gold accents, extremely subtle atmospheric texture and a small faint circular signal motif near the edge, plenty of dark clean central space for typography to be added later, refined and uncluttered, no subjects, no text, no letters, no numbers, no logo, no watermark, no frame or border. Match the preceding approved keyframe palette.
```

Add in edit: **A CALL TO EVERY CHALLENGER / WHO WILL RISE? / The search for a champion begins.**. Use only one dominant headline. Hold from 00:49–00:55, then existing 9:16 RoboGames outro.

### R03-END — The Uncharted Path

```text
Create one exact 9:16 portrait 1080 × 1920 background plate for a cinematic sci-fi motion-comic end card. Deep charcoal-green with delicate cyan/olive accents, extremely subtle atmospheric texture and a small faint circular signal motif near the edge, plenty of dark clean central space for typography to be added later, refined and uncluttered, no subjects, no text, no letters, no numbers, no logo, no watermark, no frame or border. Match the preceding approved keyframe palette.
```

Add in edit: **MISSION INITIATED / The unknown awaits.**. Use only one dominant headline. Hold from 00:51–00:55, then existing 9:16 RoboGames outro.

### R04-END — The First Challenge

```text
Create one exact 9:16 portrait 1080 × 1920 background plate for a cinematic sci-fi motion-comic end card. Deep graphite-brown with restrained amber-gold accents, extremely subtle atmospheric texture and a small faint circular signal motif near the edge, plenty of dark clean central space for typography to be added later, refined and uncluttered, no subjects, no text, no letters, no numbers, no logo, no watermark, no frame or border. Match the preceding approved keyframe palette.
```

Add in edit: **THE CHALLENGE BEGINS**. Use only one dominant headline. Hold from 00:52–00:55, then existing 9:16 RoboGames outro.

## Coverage and limitations

54 individual narrative shot prompts across 24 scenes, plus four optional end-card backgrounds. No final artwork has been generated. Prompts assume the proposed visual direction and reference dependencies; approved mascot files, published flyer and existing outro must be supplied before lock. Actual image-generation ratios and layer separation require review. All final reference frames and videos must be 9:16 portrait.
