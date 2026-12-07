// Render the storyboard page frame by frame into a 1080x1920 MP4 with the voice + effects mix.
// usage: node render_reel.mjs <playwright-core dir> <page.html> <audio.wav> <out.mp4> [fps]
import { createRequire } from 'module';
import { spawn } from 'child_process';
import { pathToFileURL } from 'url';

const [pwDir, pagePath, audioPath, outPath, fpsArg] = process.argv.slice(2);
const FPS = Number(fpsArg || 30);
const require = createRequire(import.meta.url);
const { chromium } = require(pwDir);

const browser = await chromium.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  args: ['--force-device-scale-factor=1', '--hide-scrollbars'],
});
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await page.goto(pathToFileURL(pagePath).href, { waitUntil: 'load' });
// show only the player, at full 1080x1920
await page.addStyleTag({ content: `
  html,body{margin:0!important;padding:0!important;background:#000!important;overflow:hidden!important}
  body>*{display:none!important} body>section.top{display:block!important;padding:0!important;margin:0!important;max-width:none!important}
  .notes,.ctrl{display:none!important}
  .player{width:1080px!important;height:1920px!important;border-radius:0!important;box-shadow:none!important}` });
await page.evaluate(() => document.fonts.ready);
await page.evaluate(() => { const s = document.getElementById('scrub'); s.step = 'any'; });
const T = await page.evaluate(() => Number(document.getElementById('scrub').max));
const frames = Math.round(T * FPS);
await page.waitForTimeout(500);

const ff = spawn('ffmpeg', ['-v', 'error', '-y',
  '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
  '-i', audioPath,
  '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
  '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', outPath],
  { stdio: ['pipe', 'inherit', 'inherit'] });
const done = new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg exit ' + c))));

const el = await page.$('#player');
const t0 = Date.now();
for (let f = 0; f < frames; f++) {
  const t = f / FPS;
  await page.evaluate(tt => { const s = document.getElementById('scrub'); s.value = String(tt); s.dispatchEvent(new Event('input')); }, t);
  const buf = await el.screenshot({ type: 'jpeg', quality: 92 });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (f % 150 === 0) console.log(`frame ${f}/${frames} (${t.toFixed(1)} s) after ${((Date.now() - t0) / 1000).toFixed(0)} s`);
}
ff.stdin.end();
await done;
await browser.close();
console.log(`done: ${frames} frames at ${FPS} fps -> ${outPath} in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
