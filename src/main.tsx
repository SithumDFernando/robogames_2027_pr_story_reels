import {useEffect, useMemo, useRef, useState} from 'react';
import {createRoot} from 'react-dom/client';
import {Player, type PlayerRef} from '@remotion/player';
import {staticFile} from 'remotion';
import {Animatic} from './Animatic';
import {FPS, HEIGHT, WIDTH, getReel, reels, segmentAt, timecode, voices, type Reel, type ReelId, type Segment} from './production';
import './studio.css';

function Inspector({segment}: {segment: Segment}) {
  const {start, end, id} = segment;
  const shot = segment.kind === 'shot' ? segment.shot : null;
  const refs = shot?.voice_refs ?? [];
  return <aside className="inspector panel" aria-label="Shot inspector">
    <h2>Shot inspector</h2>
    <div className="inspector-title">
      <span className="mono accent">{id}</span>
      <h3>{shot?.scene_title ?? 'Temporary outro'}</h3>
      {shot && <span className="status">{shot.review_status} review</span>}
    </div>
    <dl className="timing">
      <div><dt>In</dt><dd>{timecode(start)}</dd></div>
      <div><dt>Out</dt><dd>{timecode(end)}</dd></div>
      <div><dt>Duration</dt><dd>{((end - start) / FPS).toFixed(1)}s</dd></div>
    </dl>
    {shot ? <>
      <section><h4>Camera</h4><p>{shot.camera_movement}</p><p className="muted">{shot.motion_and_edit}</p></section>
      <section><h4>Dialogue & narration</h4>
        {refs.length ? refs.map((ref) => {
          const {cue, start, end} = voices[ref];
          return <div className="cue" key={ref}>
            <span className="mono accent">{ref}</span>
            <span className="cue-time">{timecode(start)} – {timecode(end)}</span>
            <p>{cue.speaker} · “{cue.text}”</p>
          </div>;
        }) : <p className="muted">No spoken cues.</p>}
      </section>
      <section><h4>Sound</h4><p>{shot.sound_cues.sync}</p><p className="muted">{shot.sound_cues.scene_bed}</p></section>
      <section><h4>Visual review</h4>
        {shot.visual_review.flag !== 'none' && <span className="status">{shot.visual_review.flag.replaceAll('_', ' ')}</span>}
        <p>{shot.visual_review.note}</p>
      </section>
    </> : <section><h4>Source</h4>{segment.kind === 'outro' && <><p>{segment.outro.source}</p><p className="muted">{segment.outro.audio}</p></>}</section>}
  </aside>;
}

function Timeline({reel, selected, seek}: {reel: Reel; selected: string; seek: (frame: number) => void}) {
  const strip = useRef<HTMLDivElement>(null);
  const card = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    const track = strip.current;
    const active = card.current;
    if (!track || !active) return;
    if (active.offsetLeft < track.scrollLeft) track.scrollLeft = active.offsetLeft;
    if (active.offsetLeft + active.offsetWidth > track.scrollLeft + track.clientWidth) {
      track.scrollLeft = active.offsetLeft + active.offsetWidth - track.clientWidth + 12;
    }
  }, [selected]);
  return <section className="timeline panel" aria-label="Shot timeline">
    <div className="timeline-heading">
      <h2>Shot timeline</h2>
      <span className="mono muted">{reel.segments.length - 1} keyframes + outro</span>
    </div>
    <div className="strip" ref={strip}>
      {reel.segments.map((segment) => <button
        key={segment.id}
        ref={segment.id === selected ? card : undefined}
        aria-current={segment.id === selected ? 'true' : undefined}
        aria-label={`${segment.id} at ${timecode(segment.start)}`}
        className="shot-card"
        onClick={() => seek(segment.start)}
      >
        <span className="thumb">{segment.kind === 'shot' ?
          <img src={staticFile(segment.shot.image_path.replace('keyframes/', 'thumbs/').replace(/\.png$/, '.webp'))} alt="" width={144} height={256} /> :
          <span>OUTRO<br />PLACEHOLDER</span>}</span>
        <span className="card-id mono">{segment.id.replace(/R\d{2}-/, '')}</span>
        <span className="card-time mono">{timecode(segment.start)}</span>
      </button>)}
    </div>
  </section>;
}

function Workspace({reel, motion, subtitles}: {reel: Reel; motion: boolean; subtitles: boolean}) {
  const player = useRef<PlayerRef>(null);
  const [frame, setFrame] = useState(0);
  const [playing, setPlaying] = useState(false);
  const inputProps = useMemo(() => ({reelId: reel.id, motion, subtitles}), [reel.id, motion, subtitles]);
  useEffect(() => {
    const instance = player.current;
    if (!instance) return;
    const sync = () => setFrame(instance.getCurrentFrame());
    const play = () => setPlaying(true);
    const stop = () => setPlaying(false);
    instance.addEventListener('frameupdate', sync);
    instance.addEventListener('seeked', sync);
    instance.addEventListener('play', play);
    instance.addEventListener('pause', stop);
    instance.addEventListener('ended', stop);
    return () => {
      instance.removeEventListener('frameupdate', sync);
      instance.removeEventListener('seeked', sync);
      instance.removeEventListener('play', play);
      instance.removeEventListener('pause', stop);
      instance.removeEventListener('ended', stop);
    };
  }, []);
  const seek = (target: number) => {
    player.current?.seekTo(target);
    setFrame(target);
  };
  const selected = segmentAt(reel, frame);
  return <div className="workspace">
    <section className="viewer panel" aria-label="Animatic viewer">
      <div className="viewer-heading"><h2>Preview</h2><span className="mono muted">9:16 · 30 FPS</span></div>
      <div className="stage">
        <Player ref={player} component={Animatic} inputProps={inputProps} durationInFrames={reel.duration}
          compositionWidth={WIDTH} compositionHeight={HEIGHT} fps={FPS}
          style={{width: '100%', aspectRatio: '9 / 16'}} acknowledgeRemotionLicense />
      </div>
      <div className="transport">
        <div className="transport-row">
          <button className="play" onClick={() => playing ? player.current?.pause() : player.current?.play()}>
            {playing ? 'Ⅱ Pause' : '▶ Play'}
          </button>
          <button className="restart" onClick={() => seek(0)} aria-label="Restart">↺</button>
          <span className="mono clock">{timecode(frame)} <span>/ {timecode(reel.duration)}</span></span>
        </div>
        <input aria-label="Seek frame" aria-valuetext={timecode(frame)} type="range" min="0" max={reel.duration - 1} value={frame}
          onChange={(event) => seek(Number(event.target.value))} />
      </div>
    </section>
    <Inspector segment={selected} />
    <Timeline reel={reel} selected={selected.id} seek={seek} />
  </div>;
}

function Studio() {
  const [id, setId] = useState<ReelId>('R01');
  const [motion, setMotion] = useState(true);
  const [subtitles, setSubtitles] = useState(true);
  const reel = getReel(id);
  return <>
    <header className="masthead">
      <div className="brand"><span aria-hidden="true">R</span><div><div className="project">ROBOGAMES 2027</div><strong>Film Studio</strong></div></div>
      <span className="build-label mono">ANIMATIC / V01</span>
    </header>
    <main className="layout">
      <nav className="rail" aria-label="Reels">
        <h2>Screenplays</h2>
        {reels.map((item) => <button key={item.id} aria-pressed={item.id === id} onClick={() => setId(item.id)}>
          <span className="mono">{item.id}</span>{item.title}
        </button>)}
      </nav>
      <div className="production">
        <div className="production-heading">
          <div><span className="mono accent">REEL {id.slice(1)}</span><h1>{reel.title}</h1></div>
          <div className="options">
            <fieldset><legend className="sr-only">Camera playback</legend>
              <button aria-pressed={!motion} onClick={() => setMotion(false)}>Storyboard</button>
              <button aria-pressed={motion} onClick={() => setMotion(true)}>Cinematic</button>
            </fieldset>
            <label><input type="checkbox" checked={subtitles} onChange={(event) => setSubtitles(event.target.checked)} /> Draft subtitles</label>
          </div>
        </div>
        <Workspace key={id} reel={reel} motion={motion} subtitles={subtitles} />
      </div>
    </main>
  </>;
}

createRoot(document.getElementById('root')!).render(<Studio />);
