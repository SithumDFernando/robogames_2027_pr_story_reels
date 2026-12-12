# Audio V1 — production and approval gate

The initial planning snapshot was `4a0f1dc695bd22a3f1e4999c4ab9fca2172e9e81` on `film-studio-v01`. The casting proposal below records preproduction. The approved cast, exact generated prompts, and delivered dialogue files are recorded in the [voice inventory](VOICE_INVENTORY.md). The [production overview](../../README.md#picture-checkpoints) links the integrated picture versions.

## Casting proposal (library previews, not yet auditioned)
- Narrator: Abbas (JNJLgw1sryJz75xYzsFL); alternate Anuraag (VaV3OXU1Zhj6G9MFdq6O).
- Pico: Lip (DGqQmo441r9TwJq0migX); youthful capable, never childish; alternate Dev (GgVe95NYpJD9JDAl1QHe).
- Pico official A: Karan (gWtQcILcL6LhSLaUvZWx); B: Kristen (lXiPxoDwq0d2OK7NdaXw), restrained urgency.
- Rave official: Dean (mF5WrdU1593fy3PUKaSW); scientist: Matt (lGa35u0QLnPXKK0HOdse); leader and reply: David (YyxM4BUeTuddnbjmhWcd).
- System: Humanoid Neutral RBT (VukfMVtvHInVUWoMNPiQ); announcer: Tyler (GyIXYY876myKNtA1j8NI). Rave silent.
- Proposed pronunciation: Pico PEE-koh, Rave rhymes with wave, RoboGames ROH-boh-games; clear English, no forced accent. Confirm.
- TTS: use each exact text in cues.json as spoken input; direction is separate performance metadata, never spoken. Dry close mic, no bed or reverb; natural pauses; no rewriting. One approved take per unique ID, max one targeted retake initially. D01X/Y and A01X are edits of the same masters, not TTS. Preserve dry and processed masters; use sample offsets once recorded.

## Text-only ElevenLabs sound prompts (generate separately only after approval)
| Asset | Prompt |
|---|---|
| AM-P-CITY | Seamless 20-second airy mountain valley wind, distant electric cargo motors, peaceful futuristic city, no voices or music. |
| AM-P-ROOM | Seamless 20-second quiet curved electronics observatory, faint ventilation and low console hum, no beeps, voices or music. |
| AM-OUTPOST | 12-second dry gusty rocky frontier wind, sparse dust and distant mechanical resonance, no speech or score. |
| AM-R-CITY | 20-second distant electric transport and spacious civic avenue, restrained industrial air, no voices or music. |
| AM-R-ROOM | 20-second quiet bronze command chamber ventilation, subtle electrical hum, no voices or music. |
| AM-ARENA | 20-second broad stadium crowd excitement, indistinct nonverbal cheering, no intelligible words, music or whistles; derive muffled locker and tunnel variants locally. |
| AM-WORKSHOP | 15-second quiet robotic workshop ventilation, faint electric machinery, no speech or music. |
| FX-UI | Isolated short tactile console taps, discrete amber warning beeps, red telemetry dropout and clean scanner sweep; generate as individual one-shots, no score. |
| FX-THREAT | Individual immense mechanical foot impact with dusty thud, metal antenna bending and collapse, electrical sputter and shutdown; no screams, music or explosions. |
| FX-SERVO | Individual compact robot head servo, hand joint click, deliberate button press, wheel drive startup and roll; dry close perspective, no voices/music. |
| FX-BOOTS | Individual heavy armored mechanical footfalls on graphite floor and fist joint latch, dry isolated transient, no battle impact. |
| FX-FIREWORK | Distant festive aerial firework pop with short airy tail, no music or speech. |
| FX-RADIO | Short clean carrier squelch, faint digital static and three uneven data bursts, no speech or melodic score. |
| FX-GATE | Five-second counter-rotating metal ring motor, steadily rising harmonic energy and stable luminous resonance, no explosion, voices or melody. |
| FX-AURORA | Eight-second distant airy harmonic shimmer, quiet and spacious, no carrier chirps, music or speech. |
| FX-ARENA | Separate relay light clicks and short countdown electronic pulse, no fight strike or crowd. |
| MUS-P | Original instrumental cinematic science-fiction score, soft felt piano, warm airy synth and light strings; restrained wonder, no vocals, no franchise imitation, sparse midrange for dialogue; clean loopable sections. |
| MUS-R | Original instrumental cinematic science-fiction score, bronze-toned warm brass/synth, disciplined percussion and purposeful rising rhythm, no vocals, no franchise imitation, room for speech; clean sections. |
| MUS-P-ADVENTURE | Original instrumental gentle adventurous reprise of Pico's approved piano theme, light rhythmic pulse, wonder to determination, no vocals; use local edits of approved theme first. |
| MUS-R-ARENA | Original instrumental restrained arena build from approved Rave theme, soft intimate pulse to strong brass/percussion crest, no vocals; use local edits first, silence at countdown. |

## Shared signal design (proposed deterministic local synthesis)
Three notes D5–A5–E5, 120/120/240 ms, 80 ms gaps. Green: narrow bright filtered sine/pluck, slightly uneven carrier bursts; gold reply: identical intervals and rhythm with warm rounded harmonic layer, steadier envelope. Gateway: sustained D/A/E harmonic chord, slow ring motor and stable resonance, not the three-note carrier. Aurora: distant soft filtered gateway chord only. Keep early anomaly faint. Radio: high-pass ~250 Hz, low-pass ~3.5 kHz, light compression, low-level separate squelch; no destructive distortion. D01 and A01 each processed once; excerpts identical processing, optional scene perspective via separate bus. PA: short room reflections, mild bandpass; distant calls muffled; keep dry original. No new artwork sent to any service.

## Edit and export
R01 use motion-v3 1804 frames, caption anchors from animated-captions; align impact/collapse/blackout and press before tower launch by actual contact frame. R02 use r02-motion-v2 1650 frames, gateway stabilization before S01 and reply after; verify cut availability. Use the integrated R03/R04 Motion V1 indexes at 1,650 frames. The original outro slots in the cue plan are placeholders pending the official branded clip. All speech and SFX timings provisional until audition and frame review. Never truncate words or force unnatural delivery. Silence during final countdown cut, no fight hit. Outro pending; preserve approved original audio separately, no invented branding.
Deliver 48 kHz 24-bit PCM WAV stereo full-length aligned DX/AMB/FX/MUS stems and review mix per available cut, all starting frame zero; 1600 samples/frame at 30 fps. Suggested review target -16 LUFS integrated, <= -1 dBTP, verify mono phone clarity and summed stems. No independent stem normalization. Preserve dry dialogue separately. Archive versioned mixes in the appropriate Drive review folder and preserve earlier deliveries. The dialogue sources and editing copies are stored in Git and in the [verified voice archive](https://drive.google.com/drive/folders/1d40CaejddhEfHgZ1h6R7xsdCAD6aXI2n). Recheck current branch indexes before each mix, record hashes and actual cut duration, never touch agent branches.
The owner approved the dialogue cast and the 31 Eleven v4 masters are delivered. The sound, ambience, and music prompts above remain proposals. Confirm the scope, promotional usage rights, and credit ceiling with the owner before paid generation.
