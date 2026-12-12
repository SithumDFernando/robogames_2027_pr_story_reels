import manifest from '../review/manifest.json' with {type: 'json'};

export const FPS = 30;
export const WIDTH = 1080;
export const HEIGHT = 1920;
export const toFrame = (seconds: number) => Math.round(seconds * FPS);

const titles = {
  R01: 'The Last Hope',
  R02: 'The Answer',
  R03: 'The Uncharted Path',
  R04: 'The First Challenge',
} as const;

export type ReelId = keyof typeof titles;
export type Shot = (typeof manifest.shots)[number];
type Outro = (typeof manifest.outros)[number];
export type VoiceCue = (typeof manifest.voices)[keyof typeof manifest.voices];
type Timing = {start: number; end: number};
export type Segment = Timing & (
  | {kind: 'shot'; id: string; shot: Shot}
  | {kind: 'outro'; id: string; outro: Outro}
);
export type TimedVoice = Timing & {id: string; cue: VoiceCue};

const timing = (item: {start_s: number; end_s: number}): Timing => ({
  start: toFrame(item.start_s),
  end: toFrame(item.end_s),
});

export const voices = Object.fromEntries(
  Object.entries(manifest.voices).map(([id, cue]) => [id, {id, cue, ...timing(cue)}]),
) as Record<string, TimedVoice>;

export const reels = (Object.keys(titles) as ReelId[]).map((id) => {
  const shots = manifest.shots.filter((shot) => shot.reel === id);
  const outro = manifest.outros.find((item) => item.id === `${id}-OUTRO`);
  if (!outro) throw new Error(`Missing outro slot for ${id}`);
  const segments: Segment[] = [
    ...shots.map((shot) => ({kind: 'shot' as const, id: shot.shot_id, shot, ...timing(shot)})),
    {kind: 'outro', id: outro.id, outro, ...timing(outro)},
  ];
  let cursor = 0;
  for (const segment of segments) {
    if (segment.start !== cursor || segment.end <= cursor) {
      throw new Error(`Invalid cut at ${segment.id} (expected frame ${cursor})`);
    }
    if (segment.kind === 'shot' && toFrame(segment.shot.duration_s) !== segment.end - cursor) {
      throw new Error(`Invalid duration at ${segment.id}`);
    }
    cursor = segment.end;
  }
  const reelVoices = Object.values(voices).filter(({cue}) => cue.reel === id);
  for (const shot of shots) {
    for (const ref of shot.voice_refs) {
      const voice = voices[ref];
      if (!voice || voice.cue.reel !== id) throw new Error(`Invalid voice cue ${ref} on ${shot.shot_id}`);
    }
  }
  return {id, title: titles[id], segments, duration: cursor, voices: reelVoices};
});

export type Reel = (typeof reels)[number];
export function getReel(id: ReelId): Reel {
  const reel = reels.find((item) => item.id === id);
  if (!reel) throw new Error(`Unknown reel ${id}`);
  return reel;
}

export const segmentAt = (reel: Reel, frame: number) =>
  reel.segments.find(({start, end}) => frame >= start && frame < end) ?? reel.segments[reel.segments.length - 1];

export const timecode = (frame: number) => {
  const part = (value: number) => String(value).padStart(2, '0');
  return `${part(Math.floor(frame / (FPS * 60)))}:${part(Math.floor(frame / FPS) % 60)}:${part(frame % FPS)}`;
};
