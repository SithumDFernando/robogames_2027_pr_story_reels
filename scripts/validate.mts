import assert from 'node:assert/strict';
import manifest from '../review/manifest.json' with {type: 'json'};
import {FPS, reels, segmentAt, toFrame} from '../src/production.ts';

assert.equal(reels.length, 4);
assert.equal(manifest.shots.length, 58);
assert.equal(new Set(manifest.shots.map(({shot_id}) => shot_id)).size, 58);
assert.equal(new Set(manifest.shots.map(({image_path}) => image_path)).size, 58);
const expectedEndCards = [51, 49, 51, 52];
for (const [index, reel] of reels.entries()) {
  const {segments, duration} = reel;
  assert.equal(duration, 57 * FPS);
  assert.equal(segments[0].start, 0);
  assert.deepEqual(segments.slice(0, -1).map(({id}) => id),
    manifest.shots.filter(({reel: id}) => id === reel.id).map(({shot_id}) => shot_id));
  assert.equal(segments.at(-2)?.id, `${reel.id}-END`);
  assert.equal(segments.at(-2)?.start, toFrame(expectedEndCards[index]));
  assert.equal(segments.at(-1)?.start, toFrame(55));
  assert.equal(segments.at(-1)?.end, duration);
  for (const [index, segment] of segments.entries()) {
    assert.equal(segment.start, segments[index - 1]?.end ?? 0);
    assert.equal(segmentAt(reel, segment.start), segment);
    assert.equal(segmentAt(reel, segment.end - 1), segment);
    if (segment.kind === 'shot') assert.equal(segment.shot.review_status, 'pending');
  }
  console.log(`${reel.id} · ${segments.length - 1} stills · ${duration} continuous frames · end card at ${expectedEndCards[index]}s`);
}
