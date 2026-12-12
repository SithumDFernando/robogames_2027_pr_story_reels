import {AbsoluteFill, Img, Sequence, staticFile, useCurrentFrame} from 'remotion';
import type {CSSProperties} from 'react';
import {FPS, getReel, type ReelId, type Segment} from './production';
import {cameraTransform} from './camera';

export type AnimaticProps = {reelId: ReelId; motion: boolean; subtitles: boolean};
const font = 'system-ui, sans-serif';
const centered: CSSProperties = {justifyContent: 'center', alignItems: 'center', textAlign: 'center', fontFamily: font, color: '#f2faf8'};

function Editorial({text, endCard}: {text: string; endCard: boolean}) {
  const frame = useCurrentFrame();
  const lines = text.split(' / ');
  if (text === '3 / 2 / 1') {
    return <AbsoluteFill style={{...centered, justifyContent: 'flex-end', paddingBottom: 350, fontSize: 196, fontWeight: 750}}>
      {lines[Math.min(lines.length - 1, Math.floor(frame / FPS))]}
    </AbsoluteFill>;
  }
  if (endCard) {
    return <AbsoluteFill style={{...centered, padding: '0 130px', background: 'radial-gradient(ellipse at center, #060c124f, transparent 70%)'}}>
      <div style={{fontSize: 82, letterSpacing: 5, fontWeight: 850, lineHeight: 1.06}}>{lines[0]}</div>
      {lines.slice(1).map((line) => <div key={line} style={{marginTop: 32, fontSize: 40, letterSpacing: 3, color: '#ceebdf'}}>{line}</div>)}
    </AbsoluteFill>;
  }
  return <div style={{position: 'absolute', top: 224, left: 110, right: 150, borderLeft: '4px solid #9ee9df', padding: '20px 26px', background: '#07141bdc', color: '#c9fff5', font: `600 34px ${font}`, letterSpacing: 3}}>
    {lines.map((line) => <div key={line}>{line}</div>)}
  </div>;
}

function Plate({segment, motion}: {segment: Segment; motion: boolean}) {
  const frame = useCurrentFrame();
  if (segment.kind === 'outro') {
    return <AbsoluteFill style={{...centered, background: '#101419', gap: 26}}>
      <div style={{fontSize: 66, fontWeight: 700}}>Temporary outro</div>
      <div style={{fontSize: 35, color: '#aab8c3'}}>Official clip pending</div>
    </AbsoluteFill>;
  }
  const {shot, start, end} = segment;
  const transform = motion ? cameraTransform(shot.camera_movement, Math.min(1, Math.max(0, frame / Math.max(1, end - start - 1)))) : 'none';
  return <AbsoluteFill style={{overflow: 'hidden'}} data-shot={shot.shot_id}>
    <Img src={staticFile(shot.image_path)} style={{width: '100%', height: '100%', objectFit: 'cover', transform}} />
    {shot.scene_overlay && <Editorial text={shot.scene_overlay} endCard={shot.shot_id.endsWith('-END')} />}
  </AbsoluteFill>;
}

export function Animatic({reelId, motion, subtitles}: AnimaticProps) {
  const reel = getReel(reelId);
  const frame = useCurrentFrame();
  const activeVoice = subtitles ? reel.voices.find(({start, end}) => frame >= start && frame < end) : undefined;
  return <AbsoluteFill style={{backgroundColor: '#0a0c10'}}>
    {reel.segments.map((segment) =>
      <Sequence key={segment.id} from={segment.start} durationInFrames={segment.end - segment.start} premountFor={FPS} name={segment.id}>
        <Plate segment={segment} motion={motion} />
      </Sequence>,
    )}
    {activeVoice && <div style={{position: 'absolute', bottom: 180, left: 115, right: 145, padding: '19px 29px', font: `650 44px/1.27 ${font}`, color: 'white', textAlign: 'center', background: '#090e17e8', borderRadius: 16}}>
      {activeVoice.cue.text}
    </div>}
  </AbsoluteFill>;
}
