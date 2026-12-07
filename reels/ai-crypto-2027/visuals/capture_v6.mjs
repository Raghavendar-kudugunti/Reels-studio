// retry for the nine-company statement (its <article> never settles): title block and the statement paragraph
import { createRequire } from 'module'; import path from 'path'; import { fileURLToPath } from 'url';
const require = createRequire(import.meta.url); const { chromium } = require(process.argv[2]);
const OUT = path.dirname(fileURLToPath(import.meta.url));
const b = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' });
const pg = await (await b.newContext({ viewport: { width: 600, height: 1100 }, deviceScaleFactor: 2.5, locale: 'en-US' })).newPage();
await pg.goto('https://openai.com/index/joint-statement-post-quantum-cryptography/', { waitUntil: 'domcontentloaded', timeout: 60000 });
await pg.waitForTimeout(5000);
await pg.addStyleTag({ content: 'div[role=dialog],[class*=ookie]{display:none!important}' });
for (const [name, sel, txt] of [['V6_nine_title', 'h1', null], ['V6b_nine_signers', 'p,div', 'A joint statement from Amazon'], ['V6c_nine_support', 'p', 'We strongly support']]) {
  try { const el = txt ? pg.locator(sel, { hasText: txt }).last() : pg.locator(sel).first(); await el.scrollIntoViewIfNeeded({ timeout: 10000 }); await el.screenshot({ path: path.join(OUT, name + '.png'), timeout: 10000 }); console.log('ok', name); }
  catch (e) { console.log('FAIL', name, e.message.split('\n')[0]); }
}
await b.close();
