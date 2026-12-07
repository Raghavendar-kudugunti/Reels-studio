// Render any page that follows the video-director contract (window.DUR, window.FPS, window.seek(t), window.READY)
// usage:
//   node render_seek.mjs <playwright-core dir> <page.html> --stills <outdir> <t1,t2,...>      one PNG per time
//   node render_seek.mjs <playwright-core dir> <page.html> --video <out.mp4> [audio.wav]     full render (H.264 + AAC)
import { createRequire } from 'module';
import { spawn } from 'child_process';
import { pathToFileURL } from 'url';
import path from 'path';

const [pwDir, pagePath, mode, out, extra] = process.argv.slice(2);
const require = createRequire(import.meta.url);
const { chromium } = require(pwDir);
const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', args: ['--force-device-scale-factor=1', '--hide-scrollbars'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
const errs = [];
page.on('pageerror', e => errs.push(e.message));
await page.goto(pathToFileURL(pagePath).href + '?still=1', { waitUntil: 'load' });
await page.addStyleTag({ content: 'html,body{margin:0!important;background:#000!important;overflow:hidden!important}body{display:block!important;min-height:0!important}#frame{width:1080px!important;height:1920px!important}' });
await page.evaluate(() => window.READY);
const DUR = await page.evaluate(() => window.DUR), FPS = await page.evaluate(() => window.FPS);
const el = await page.$('#frame');
const shot = async (t, opts) => { await page.evaluate(tt => window.seek(tt), t); return el.screenshot(opts); };

if (mode === '--stills') {
  for (const t of extra.split(',').map(Number)) await shot(t, { path: path.join(out, `t${t.toFixed(2).padStart(6, '0')}.png`) });
  console.log('stills done; DUR', DUR, 'errors', JSON.stringify(errs));
} else {
  const frames = Math.round(DUR * FPS), audio = extra;
  const args = ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-'];
  if (audio) args.push('-i', audio, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000');
  args.push('-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-movflags', '+faststart');
  if (audio) args.push('-shortest');
  args.push(out);
  const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg exit ' + c))));
  const t0 = Date.now();
  for (let f = 0; f < frames; f++) {
    const buf = await shot(f / FPS, { type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 300 === 0) console.log(`frame ${f}/${frames} after ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  }
  ff.stdin.end(); await done;
  console.log(`done: ${frames} frames -> ${out} in ${((Date.now() - t0) / 1000).toFixed(0)} s; errors ${JSON.stringify(errs)}`);
}
await browser.close();
