// transparent PNG frames of a seek(t) page: node render_png.mjs <pw> <page.html> <outdir>
import { createRequire } from 'module'; import { pathToFileURL } from 'url'; import path from 'path'; import fs from 'fs';
const [pw, page, out] = process.argv.slice(2); const { chromium } = createRequire(import.meta.url)(pw);
const b = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' });
const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await p.goto(pathToFileURL(page).href); await p.addStyleTag({ content: 'html,body{background:transparent!important}' }); await p.evaluate(() => window.READY);
const DUR = await p.evaluate(() => window.DUR), FPS = await p.evaluate(() => window.FPS); fs.mkdirSync(out, { recursive: true });
const el = await p.$('#frame'); const n = Math.round(DUR * FPS);
for (let f = 0; f < n; f++) { await p.evaluate(t => window.seek(t), f / FPS); await el.screenshot({ path: path.join(out, `f_${String(f).padStart(4, '0')}.png`), omitBackground: true }); }
console.log('frames', n); await b.close();
