import {createHash} from 'node:crypto';
import {copyFile, mkdir, readFile} from 'node:fs/promises';
import {basename} from 'node:path';
import sharp from 'sharp';

const root = new URL('../', import.meta.url);
const path = (name) => new URL(name, root);
const manifest = JSON.parse(await readFile(path('review/manifest.json'), 'utf8'));
await mkdir(path('public/keyframes/'), {recursive: true});
await mkdir(path('public/thumbs/'), {recursive: true});

for (const shot of manifest.shots) {
  const source = path(shot.image_path);
  const bytes = await readFile(source);
  const hash = createHash('sha256').update(bytes).digest('hex');
  if (hash !== shot.technical.sha256) throw new Error(`Unexpected bytes for ${shot.image_path}`);
  const image = sharp(bytes);
  const {width, height, format} = await image.metadata();
  if (format !== 'png' || width !== 1080 || height !== 1920) {
    throw new Error(`Expected a 1080 × 1920 PNG at ${shot.image_path}`);
  }
  await copyFile(source, path(`public/${shot.image_path}`));
  await image.resize({width: 144}).webp({quality: 82}).toFile(
    path(`public/thumbs/${basename(shot.image_path, '.png')}.webp`).pathname,
  );
}
console.log(`Verified and staged ${manifest.shots.length} original keyframes and timeline thumbnails.`);
