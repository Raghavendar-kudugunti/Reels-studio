// Music bed from explainroo's own music engine ("tech" style), ducked under this reel's voice spans.
// usage: node music_bed.mjs <explainroo dir> <timeline.json> <out.wav>
import fs from 'fs'; import path from 'path'; import { pathToFileURL } from 'url';
const [dir, tlPath, out] = process.argv.slice(2);
const { renderSoundtrack } = await import(pathToFileURL(path.join(dir, 'engine/audio/soundtrack.js')).href);
const { encodeWav } = await import(pathToFileURL(path.join(dir, 'engine/audio/wav.js')).href);
const tl = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
// voice spans = runs of words with gaps under 0.35 s, so the music swells only in real pauses
const spans = []; for (const w of tl.words) { const l = spans[spans.length - 1]; if (l && w.s - l.end < .35) l.end = w.e; else spans.push({ start: w.s, end: w.e }); }
const scenes = tl.beats.map(b => ({ start: b.t0, end: b.t1 }));
const buf = await renderSoundtrack({ duration: tl.end + .4, sampleRate: 48000, voiceSpans: spans, scenes, music: { style: 'tech', volume: 0.5, seed: 7 } });
fs.writeFileSync(out, Buffer.from(encodeWav(buf)));
console.log(JSON.stringify({ seconds: +(tl.end + .4).toFixed(2), spans: spans.length, style: 'tech' }));
