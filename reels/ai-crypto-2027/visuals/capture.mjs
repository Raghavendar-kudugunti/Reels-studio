// Real screenshots of the story's public sources (evidence shots). X posts are not captured here (X blocks automated
// browsers): screenshot them by hand from your own browser, see storyboard.md. usage: node capture.mjs <playwright-core dir>
import { createRequire } from 'module'; import path from 'path'; import { fileURLToPath } from 'url';
const require = createRequire(import.meta.url); const { chromium } = require(process.argv[2]);
const OUT = path.dirname(fileURLToPath(import.meta.url));
const b = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' });
const ctx = await b.newContext({ viewport: { width: 600, height: 1100 }, deviceScaleFactor: 2.5, colorScheme: 'light', locale: 'en-US' });
let pg;
const hideCookie = async () => { await pg.addStyleTag({ content: '[id*=onetrust],[class*=cookie],[class*=Cookie],[aria-label*=ookie],div[role=dialog]{display:none!important}' }).catch(() => {}); };
async function shot(name, url, sel, { pick = 0, pad = 0, scrollText, wait = 2500 } = {}) {
  pg = await ctx.newPage();
  try {
    await pg.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); await pg.waitForTimeout(wait); await hideCookie();
    let el;
    if (scrollText) { el = pg.locator(sel, { hasText: scrollText }).first(); }
    else el = pg.locator(sel).nth(pick);
    await el.scrollIntoViewIfNeeded(); await pg.waitForTimeout(600);
    await el.screenshot({ path: path.join(OUT, name + '.png') });
    console.log('ok', name);
  } catch (e) { console.log('FAIL', name, e.message.split('\n')[0]); }
}
await shot('V3_cloudflare_title', 'https://blog.cloudflare.com/project-quantum-leap/', 'h1', { wait: 3000 });
await shot('V3b_cloudflare_reason', 'https://blog.cloudflare.com/project-quantum-leap/', 'p', { scrollText: 'AI-accelerated research has given us a second reason', wait: 1000 });
await shot('V3c_cloudflare_record', 'https://blog.cloudflare.com/project-quantum-leap/', 'p', { scrollText: 'Someone can record encrypted traffic today', wait: 1000 });
await shot('V3d_cloudflare_timeline', 'https://blog.cloudflare.com/project-quantum-leap/', 'table', { wait: 1000 });
await shot('V3e_cloudflare_73', 'https://blog.cloudflare.com/project-quantum-leap/', 'p', { scrollText: '73% of human connections', wait: 1000 });
await shot('V4_cisa_title', 'https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities', 'h1', { wait: 3000 });
await shot('V4b_cisa_disclosed', 'https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities', 'p', { scrollText: 'have disclosed discoveries', wait: 1000 });
await shot('V5_labs_title', 'https://www.anthropic.com/news/joint-statement-cryptography', 'h1', { wait: 3000 });
await shot('V5b_labs_found', 'https://www.anthropic.com/news/joint-statement-cryptography', 'p', { scrollText: 'while testing unreleased models', wait: 1000 });
await shot('V5c_labs_2027', 'https://www.anthropic.com/news/joint-statement-cryptography', 'p', { scrollText: 'first half of 2027', wait: 1000 });
await shot('V6_nine_companies', 'https://openai.com/index/joint-statement-post-quantum-cryptography/', 'article', { wait: 4000 });
await shot('V7_pq_test', 'https://pq.cloudflareresearch.com/', 'body', { wait: 5000 });
await b.close();
