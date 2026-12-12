# Voice inventory V1

Retrieved all 31 Eleven v4 masters from ElevenLabs speech history. Each history item matched the exact tagged canvas prompt and voice ID. History timestamps fell within four seconds of the corresponding canvas generation. The MP3 masters are the original downloaded bytes. The WAV editing copies use 48 kHz, 24-bit PCM and preserve the source channel count. [ElevenLabs flow](https://elevenlabs.io/app/flows/RK5SAK0LEO0sC8ZyHFCu) · [Machine-readable inventory and SHA-256 hashes](voice-inventory.json)

Cut D01X and D01Y from D01 and A01X from A01. Local speech alignment and silence analysis verified the cuts against the spoken audio. Excerpt WAV samples match the corresponding master WAV samples exactly. The excerpt MP3s are encoded copies of those WAVs. All 68 audio files passed FFprobe checks.

All 68 files were archived in the existing Google Drive folder and verified against the repository copies by SHA-256. [Drive voice archive](https://drive.google.com/drive/folders/1d40CaejddhEfHgZ1h6R7xsdCAD6aXI2n)

| Cue | MP3 | WAV | MP3 duration | WAV duration | Source |
|---|---|---|---:|---:|---|
| N01 | [R01-01-N01.mp3](voices/R01/R01-01-N01.mp3) | [R01-01-N01.wav](voices/R01/R01-01-N01.wav) | 5.642 s | 5.600 s | David |
| N02 | [R01-02-N02.mp3](voices/R01/R01-02-N02.mp3) | [R01-02-N02.wav](voices/R01/R01-02-N02.wav) | 2.847 s | 2.800 s | David |
| P01 | [R01-03-P01.mp3](voices/R01/R01-03-P01.mp3) | [R01-03-P01.wav](voices/R01/R01-03-P01.wav) | 1.959 s | 1.920 s | Karan |
| P02 | [R01-04-P02.mp3](voices/R01/R01-04-P02.mp3) | [R01-04-P02.wav](voices/R01/R01-04-P02.wav) | 2.691 s | 2.640 s | Kristen |
| P03 | [R01-05-P03.mp3](voices/R01/R01-05-P03.mp3) | [R01-05-P03.wav](voices/R01/R01-05-P03.wav) | 3.239 s | 3.200 s | Lip |
| P04 | [R01-06-P04.mp3](voices/R01/R01-06-P04.mp3) | [R01-06-P04.wav](voices/R01/R01-06-P04.wav) | 2.194 s | 2.160 s | Karan |
| P05 | [R01-07-P05.mp3](voices/R01/R01-07-P05.mp3) | [R01-07-P05.wav](voices/R01/R01-07-P05.wav) | 2.194 s | 2.160 s | Lip |
| D01 | [R01-08-D01.mp3](voices/R01/R01-08-D01.mp3) | [R01-08-D01.wav](voices/R01/R01-08-D01.wav) | 6.426 s | 6.400 s | Lip |
| N03 | [R02-01-N03.mp3](voices/R02/R02-01-N03.mp3) | [R02-01-N03.wav](voices/R02/R02-01-N03.wav) | 5.799 s | 5.760 s | David |
| D01X | [R02-02-D01X.mp3](voices/R02/R02-02-D01X.mp3) | [R02-02-D01X.wav](voices/R02/R02-02-D01X.wav) | 3.918 s | 3.870 s | D01 2.530–6.400 s |
| R01 | [R02-03-R01.mp3](voices/R02/R02-03-R01.mp3) | [R02-03-R01.wav](voices/R02/R02-03-R01.wav) | 1.881 s | 1.840 s | Dean |
| R02 | [R02-04-R02.mp3](voices/R02/R02-04-R02.mp3) | [R02-04-R02.wav](voices/R02/R02-04-R02.wav) | 3.866 s | 3.840 s | Matt |
| R03 | [R02-05-R03.mp3](voices/R02/R02-05-R03.mp3) | [R02-05-R03.wav](voices/R02/R02-05-R03.wav) | 1.724 s | 1.680 s | Jack Smith |
| R04 | [R02-06-R04.mp3](voices/R02/R02-06-R04.mp3) | [R02-06-R04.wav](voices/R02/R02-06-R04.wav) | 2.194 s | 2.160 s | Dean |
| R05 | [R02-07-R05.mp3](voices/R02/R02-07-R05.mp3) | [R02-07-R05.wav](voices/R02/R02-07-R05.wav) | 5.721 s | 5.680 s | Jack Smith |
| S01 | [R02-08-S01.mp3](voices/R02/R02-08-S01.mp3) | [R02-08-S01.wav](voices/R02/R02-08-S01.wav) | 2.586 s | 2.560 s | Herbert |
| A01 | [R02-09-A01.mp3](voices/R02/R02-09-A01.mp3) | [R02-09-A01.wav](voices/R02/R02-09-A01.wav) | 5.486 s | 5.440 s | Jack Smith |
| A01X | [R03-01-A01X.mp3](voices/R03/R03-01-A01X.mp3) | [R03-01-A01X.wav](voices/R03/R03-01-A01X.wav) | 1.881 s | 1.840 s | A01 0.000–1.840 s |
| P06 | [R03-02-P06.mp3](voices/R03/R03-02-P06.mp3) | [R03-02-P06.wav](voices/R03/R03-02-P06.wav) | 1.489 s | 1.440 s | Lip |
| S02 | [R03-03-S02.mp3](voices/R03/R03-03-S02.mp3) | [R03-03-S02.wav](voices/R03/R03-03-S02.wav) | 2.508 s | 2.480 s | Herbert |
| P07 | [R03-04-P07.mp3](voices/R03/R03-04-P07.mp3) | [R03-04-P07.wav](voices/R03/R03-04-P07.wav) | 2.116 s | 2.080 s | Lip |
| P08 | [R03-05-P08.mp3](voices/R03/R03-05-P08.mp3) | [R03-05-P08.wav](voices/R03/R03-05-P08.wav) | 1.489 s | 1.440 s | Karan |
| P09 | [R03-06-P09.mp3](voices/R03/R03-06-P09.mp3) | [R03-06-P09.wav](voices/R03/R03-06-P09.wav) | 1.489 s | 1.440 s | Lip |
| P10 | [R03-07-P10.mp3](voices/R03/R03-07-P10.mp3) | [R03-07-P10.wav](voices/R03/R03-07-P10.wav) | 3.239 s | 3.200 s | Karan |
| P11 | [R03-08-P11.mp3](voices/R03/R03-08-P11.mp3) | [R03-08-P11.wav](voices/R03/R03-08-P11.wav) | 1.489 s | 1.440 s | Lip |
| S03 | [R03-09-S03.mp3](voices/R03/R03-09-S03.mp3) | [R03-09-S03.wav](voices/R03/R03-09-S03.wav) | 2.351 s | 2.320 s | Herbert |
| N04 | [R03-10-N04.mp3](voices/R03/R03-10-N04.mp3) | [R03-10-N04.wav](voices/R03/R03-10-N04.wav) | 6.113 s | 6.080 s | David |
| T01 | [R04-01-T01.mp3](voices/R04/R04-01-T01.mp3) | [R04-01-T01.wav](voices/R04/R04-01-T01.wav) | 4.049 s | 4.000 s | Tyler |
| T02 | [R04-02-T02.mp3](voices/R04/R04-02-T02.mp3) | [R04-02-T02.wav](voices/R04/R04-02-T02.wav) | 6.191 s | 6.160 s | Tyler |
| D01Y | [R04-03-D01Y.mp3](voices/R04/R04-03-D01Y.mp3) | [R04-03-D01Y.wav](voices/R04/R04-03-D01Y.wav) | 1.907 s | 1.870 s | D01 4.530–6.400 s |
| N05 | [R04-04-N05.mp3](voices/R04/R04-04-N05.mp3) | [R04-04-N05.wav](voices/R04/R04-04-N05.wav) | 4.049 s | 4.000 s | David |
| T03 | [R04-05-T03.mp3](voices/R04/R04-05-T03.mp3) | [R04-05-T03.wav](voices/R04/R04-05-T03.wav) | 2.586 s | 2.560 s | Tyler |
| T04 | [R04-06-T04.mp3](voices/R04/R04-06-T04.mp3) | [R04-06-T04.wav](voices/R04/R04-06-T04.wav) | 2.508 s | 2.480 s | Tyler |
| T05 | [R04-07-T05.mp3](voices/R04/R04-07-T05.mp3) | [R04-07-T05.wav](voices/R04/R04-07-T05.wav) | 3.161 s | 3.120 s | Tyler |
