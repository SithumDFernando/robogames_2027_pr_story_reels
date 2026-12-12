import {Composition, registerRoot} from 'remotion';
import {Animatic} from './Animatic';
import {FPS, HEIGHT, reels, WIDTH} from './production';

function Root() {
  return <>{reels.map(({id, duration}) => (
    <Composition
      key={id} id={id} component={Animatic}
      width={WIDTH} height={HEIGHT} fps={FPS} durationInFrames={duration}
      defaultProps={{reelId: id, motion: true, subtitles: true}}
    />
  ))}</>;
}

registerRoot(Root);
