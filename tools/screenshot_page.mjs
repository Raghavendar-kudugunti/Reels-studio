// Screenshot a local HTML page with Chrome (via explainroo's playwright-core) to check it without the browser pane.
// usage: node tools/screenshot_page.mjs <playwright-core dir> <page.html> <full.png> [<after-click.png> <css selector to click>]
import { createRequire } from 'module';
import { pathToFileURL } from 'url';
const [pw, page, out1, out2, clickSel] = process.argv.slice(2);
const require = createRequire(import.meta.url);
const { chromium } = require(pw);
const b = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' });
const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
const errs = [];
p.on('pageerror', e => errs.push(e.message));
p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(pathToFileURL(page).href);
await p.evaluate(() => document.fonts.ready);
await p.waitForTimeout(400);
await p.screenshot({ path: out1, fullPage: true });
if (out2 && clickSel) {
  for (const el of await p.$$(clickSel)) await el.click();
  await p.waitForTimeout(200);
  await p.screenshot({ path: out2, fullPage: true });
}
console.log('page errors:', JSON.stringify(errs));
await b.close();
