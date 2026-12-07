import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)(process.argv[2]);
const b = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' });
const p = await b.newPage({ viewport: { width: 1080, height: 1500 }, deviceScaleFactor: 1, colorScheme: 'dark' });
await p.goto('https://modelcontextprotocol.io/', { waitUntil: 'networkidle', timeout: 60000 });
await p.waitForTimeout(2500);
await p.screenshot({ path: process.argv[3] });
const boxes = await p.evaluate(() => [...document.querySelectorAll('h1,h2,p')].slice(0, 12).map(e => { const r = e.getBoundingClientRect(); return { tag: e.tagName, t: e.innerText.slice(0, 120), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height) }; }).filter(o => o.y < 1500 && o.h > 0));
console.log(JSON.stringify(boxes, null, 1)); await b.close();
