// prints the page's cue times (window.CUE) as JSON: node dump_cues.mjs <pw dir> <reel.html> <out.json>
import { createRequire } from 'module'; import { pathToFileURL } from 'url'; import fs from 'fs';
const require = createRequire(import.meta.url); const { chromium } = require(process.argv[2]);
const b = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' });
const p = await b.newPage(); await p.goto(pathToFileURL(process.argv[3]).href + '?still=1'); await p.evaluate(() => window.READY);
fs.writeFileSync(process.argv[4], JSON.stringify(await p.evaluate(() => ({ cue: window.CUE, dur: window.DUR })), null, 1)); await b.close();
