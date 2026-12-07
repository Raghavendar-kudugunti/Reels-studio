// Stage 1b: evidence capture. For every source in plan.json, open the real page, find the exact quote the plan cites,
// screenshot that passage, and record where the quote's lines sit in the image (from the DOM, so highlights land on
// the real words). A quote that is not on the page is NOT shown: the scene falls back (see plan.py --fix-evidence).
// usage: node capture.mjs <playwright-core dir> <plan.json> <out dir>      -> <out dir>/<id>.png + <out dir>/visuals.json
// Pages that block automated browsers (x.com, some news sites) fail honestly; put your own screenshot at
// <out dir>/<id>.png to use it (no highlight boxes then, the whole image is shown).
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path';
const [pwDir, planPath, outDir] = process.argv.slice(2);
const require = createRequire(import.meta.url); const { chromium } = require(pwDir);
const plan = JSON.parse(fs.readFileSync(planPath, 'utf8'));
fs.mkdirSync(outDir, { recursive: true });
const DPR = 2.5, out = {};
const browser = await chromium.launch({ executablePath: process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe' });
const ctx = await browser.newContext({ viewport: { width: 430, height: 900 }, deviceScaleFactor: DPR, colorScheme: 'light', locale: 'en-US' });

const phrases = {};  // per source: the exact words each beat highlights
for (const b of plan.beats || []) { const sc = b.scene || {}; if (sc.type === 'evidence' && sc.source && sc.highlight) (phrases[sc.source] ||= []).push(sc.highlight); }
for (const src of plan.sources || []) {
  const file = path.join(outDir, src.id + '.png');
  const rec = { id: src.id, url: src.url, host: (() => { try { return new URL(src.url).host.replace(/^www\./, ''); } catch { return ''; } })(), date: src.date || '', ok: false };
  if (fs.existsSync(file) && src.manual) { rec.ok = true; rec.manual = true; rec.file = src.id + '.png'; out[src.id] = rec; console.error('manual', src.id); continue; }
  if (/(^|\.)(x|twitter)\.com$/.test(rec.host)) { rec.reason = 'x.com blocks automated browsers: add your own screenshot'; out[src.id] = rec; console.error('skip', src.id, rec.reason); continue; }
  const pg = await ctx.newPage();
  try {
    const res = await pg.goto(src.url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    if (res && res.status() >= 400) throw new Error('HTTP ' + res.status());
    await pg.waitForTimeout(3000);
    await pg.addStyleTag({ content: '[id*=onetrust],[class*=ookie],[id*=ookie],div[role=dialog],[aria-modal=true]{display:none!important}' }).catch(() => {});
    if (src.shot === 'viewport') {  // the page as a visitor sees it (for the phone scene)
      await pg.screenshot({ path: file, clip: { x: 0, y: 0, width: 430, height: 900 } });
      Object.assign(rec, { ok: true, file: src.id + '.png', w: 430 * DPR, h: 900 * DPR, rects: [] });
    } else {
      const found = await pg.evaluate(([quote, extra]) => {
        const N = s => s.replace(/[\u2018\u2019]/g, "'").replace(/[\u201C\u201D]/g, '"').replace(/[\u2013\u2014]/g, '-').toLowerCase();
        const want = N(quote).replace(/\s+/g, ' ').trim();
        const head = want.slice(0, 50);
        // candidates: smallest text blocks that contain the start of the quote
        const blocks = [...document.querySelectorAll('p,li,blockquote,h1,h2,h3,td,figcaption,dd,div,article,section,main')]
          .filter(e => e.offsetHeight > 0 && N(e.innerText || '').replace(/\s+/g, ' ').includes(head));
        if (!blocks.length) return null;
        blocks.sort((a, b) => (a.innerText || '').length - (b.innerText || '').length);
        // walk up until the whole quote fits inside one block (quotes can span two paragraphs)
        let el = blocks[0];
        while (el && !N(el.innerText || '').replace(/\s+/g, ' ').includes(want)) el = el.parentElement;
        if (!el) return null;
        // map the normalised text back to DOM text nodes to get the quote's on-screen line boxes
        const map = []; let flat = '', lastSpace = true;
        const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
        for (let n = tw.nextNode(); n; n = tw.nextNode()) {
          if (!n.parentElement || n.parentElement.offsetHeight === 0) continue;
          const t = N(n.data);
          for (let i = 0; i < t.length; i++) { const sp = /\s/.test(t[i]); if (sp && lastSpace) continue; flat += sp ? ' ' : t[i]; map.push([n, i]); lastSpace = sp; }
          if (!lastSpace) { /* text node boundary inside a word: nothing to add */ }
        }
        const at = flat.indexOf(want); if (at < 0) return null;
        el.scrollIntoView({ block: 'center' });
        const box = el.getBoundingClientRect(), sx = window.scrollX, sy = window.scrollY;  // document coordinates
        const boxes = (i, len) => {  // line boxes of flat[i .. i+len)
          const [n0, o0] = map[i], [n1, o1] = map[i + len - 1];
          const r = document.createRange(); r.setStart(n0, o0); r.setEnd(n1, o1 + 1);
          const lines = [];
          for (const q of [...r.getClientRects()].filter(q => q.width > 2 && q.height > 4)) { const L = lines.find(l => Math.abs(l.y - q.y) < q.height * .5);
            if (L) { L.x0 = Math.min(L.x0, q.x); L.x1 = Math.max(L.x1, q.x + q.width); L.h = Math.max(L.h, q.height); } else lines.push({ x0: q.x, x1: q.x + q.width, y: q.y, h: q.height }); }
          return lines.sort((a, b) => a.y - b.y).map(l => [l.x0 + sx, l.y + sy, l.x1 + sx, l.y + l.h + sy]);
        };
        const hl = {};
        for (const ph of extra) { const p = N(ph).replace(/\s+/g, ' ').trim(), j = flat.indexOf(p, at); if (p && j >= 0) hl[ph] = boxes(j, p.length); }
        return { box: { x: box.x + sx, y: box.y + sy, w: box.width, h: box.height }, lines: boxes(at, want.length), hl, title: document.title };
      }, [src.quote, phrases[src.id] || []]);
      if (!found) throw new Error('quote not found on the page');
      // crop: the block, but at most ~6 lines of context around the quote
      const top = Math.min(...found.lines.map(l => l[1])), bot = Math.max(...found.lines.map(l => l[3]));
      // tight crop: the quote's own lines plus a sliver of context, so the words stay big on a phone screen
      const lh = (bot - top) / Math.max(1, found.lines.length), x0 = Math.min(...found.lines.map(l => l[0])), x1 = Math.max(...found.lines.map(l => l[2]));
      const y0 = Math.max(found.box.y, top - lh * .45), y1 = Math.min(found.box.y + found.box.h, bot + lh * .45);
      const cx0 = Math.max(found.box.x, Math.min(x0, found.box.x + 8)), cx1 = Math.max(x1, found.box.x + found.box.w * .9);
      const clip = { x: Math.max(0, cx0 - 10), y: Math.max(0, y0 - 6), width: Math.min(430, cx1 - cx0 + 20), height: Math.max(40, y1 - y0 + 12) };
      await pg.screenshot({ path: file, clip, fullPage: true });
      const toImg = ([a, b, c, d]) => [(a - clip.x) * DPR, (b - clip.y) * DPR, (c - clip.x) * DPR, (d - clip.y) * DPR].map(v => Math.round(v));
      Object.assign(rec, { ok: true, file: src.id + '.png', w: Math.round(clip.width * DPR), h: Math.round(clip.height * DPR), title: found.title,
        rects: found.lines.map(toImg), hl: Object.fromEntries(Object.entries(found.hl).map(([k, ls]) => [k, ls.map(toImg)])) });
    }
    console.error('ok', src.id, rec.host, (rec.rects || []).length, 'lines');
  } catch (e) { rec.reason = e.message.split('\n')[0]; console.error('FAIL', src.id, rec.host, rec.reason); }
  out[src.id] = rec;
  await pg.close();
}
await browser.close();
fs.writeFileSync(path.join(outDir, 'visuals.json'), JSON.stringify(out, null, 1));
const ok = Object.values(out).filter(v => v.ok).length;
console.log(JSON.stringify({ sources: Object.keys(out).length, captured: ok, failed: Object.values(out).filter(v => !v.ok).map(v => `${v.id}: ${v.reason}`) }));
