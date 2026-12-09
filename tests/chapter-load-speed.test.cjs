// Measures how fast a chapter opens on the reading page, before and after the
// loading fixes, at phone (360px) and desktop (1280px) widths. "Before" is the
// main branch's index.html (saved as index-before.html by the workflow); "after"
// is this branch's index.html. Both run from a local static server against the
// live, public read-only data, so the numbers include real database time.
// It also checks that both versions show the same translations, that the theme
// summary is reused on a second visit, and that nothing overflows at 360px.
const { test } = require('node:test');
const assert = require('node:assert');
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const ROOT = path.join(__dirname, '..');
const OUT = path.join(ROOT, 'test-results', 'chapter-load-speed');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg' };
const HAS_BEFORE = fs.existsSync(path.join(ROOT, 'index-before.html'));
const VT_FIELDS = ['bengali', 'malay', 'spanish', 'chinese', 'swahili', 'hausa', 'tigrinya2', 'swedish', 'norwegian'];

function serve() {
  return new Promise(resolve => {
    const srv = http.createServer((req, res) => {
      let p = decodeURIComponent(req.url.split('?')[0]);
      if (p === '/') p = '/index.html';
      const f = path.join(ROOT, path.normalize(p));
      if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
      res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' });
      fs.createReadStream(f).pipe(res);
    });
    srv.listen(0, '127.0.0.1', () => resolve(srv));
  });
}

async function openChapter(browser, base, file, sura, width) {
  const ctx = await browser.newContext({ viewport: { width, height: width < 600 ? 780 : 900 } });
  const page = await ctx.newPage();
  const reqs = [];
  page.on('requestfinished', async r => {
    const u = r.url();
    if (!/supabase\.co|alquran\.cloud/.test(u)) return;
    const t = r.timing();
    reqs.push({ u, ms: Math.max(0, t.responseEnd) });
  });
  const t0 = Date.now();
  await page.goto(`${base}/${file}?sura=${sura}`, { waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => document.querySelectorAll('#verseArea .verse-card').length > 0, null, { timeout: 90000 });
  const ms = Date.now() - t0;
  const ayas = await page.evaluate(() => (typeof CURRENT_AYAS !== 'undefined' ? CURRENT_AYAS : []).map(a => ({ n: a.aya_number, ...Object.fromEntries(['bengali','malay','spanish','chinese','swahili','hausa','tigrinya2','swedish','norwegian'].map(k => [k, a[k] || ''])) })));
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  return { ctx, page, ms, reqs, ayas, overflow };
}

const results = [];
test('chapter load speed, before and after', { timeout: 15 * 60 * 1000 }, async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const srv = await serve();
  const base = `http://127.0.0.1:${srv.address().port}`;
  const browser = await chromium.launch();
  try {
    for (const width of [360, 1280]) {
      for (const sura of [2, 18]) {
        const variants = HAS_BEFORE ? ['index-before.html', 'index.html'] : ['index.html'];
        const seen = {};
        for (const file of variants) {
          const runs = [];
          for (let i = 0; i < 3; i++) {
            const r = await openChapter(browser, base, file, sura, width);
            const vt = r.reqs.filter(q => q.u.includes('/verse_translations'));
            runs.push({ ms: r.ms, vtRequests: vt.length, vtMs: vt.reduce((s, q) => s + q.ms, 0), overflow: r.overflow, ayas: r.ayas });
            if (i === 0 && file === 'index.html') await r.page.screenshot({ path: path.join(OUT, `sura${sura}-${width}.png`) });
            await r.ctx.close();
          }
          runs.sort((a, b) => a.ms - b.ms);
          const med = runs[1];
          seen[file] = med.ayas;
          results.push({ width, sura, file, medianMs: med.ms, vtRequests: med.vtRequests, vtMs: Math.round(med.vtMs), overflow: med.overflow });
          if (file === 'index.html') assert.ok(med.overflow <= 1, `sura ${sura} overflows by ${med.overflow}px at ${width}px`);
        }
        const after = seen['index.html'];
        assert.ok(after.length > 0, 'verses rendered');
        const filled = after.filter(a => VT_FIELDS.some(k => a[k])).length;
        assert.ok(filled > after.length * 0.9, `translations merged for ${filled}/${after.length} verses`);
        if (seen['index-before.html']) assert.deepStrictEqual(after, seen['index-before.html'], `sura ${sura}: translations differ from main`);
      }
    }

    // Theme summary: second home visit in the same browser should not refetch it.
    const ctx = await browser.newContext({ viewport: { width: 360, height: 780 } });
    const page = await ctx.newPage();
    let themeReqs = 0;
    page.on('request', r => { if (r.url().includes('/thematic_cross_references?')) themeReqs++; });
    await page.goto(`${base}/index.html`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => window.suraThemeMap && Object.keys(window.suraThemeMap).length > 0, null, { timeout: 60000 });
    const firstVisit = themeReqs; themeReqs = 0;
    const sample = await page.evaluate(() => JSON.stringify(window.suraThemeMap[2] || []));
    await page.reload({ waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => window.suraThemeMap && Object.keys(window.suraThemeMap).length > 0, null, { timeout: 60000 });
    const secondVisit = themeReqs;
    assert.strictEqual(await page.evaluate(() => JSON.stringify(window.suraThemeMap[2] || [])), sample, 'cached theme summary matches');
    assert.strictEqual(secondVisit, 0, 'theme summary reused on second visit');
    results.push({ themeMapRequestsFirstVisit: firstVisit, themeMapRequestsSecondVisit: secondVisit });
    await ctx.close();
  } finally {
    await browser.close();
    srv.close();
    fs.writeFileSync(path.join(OUT, 'results.json'), JSON.stringify(results, null, 2));
    for (const r of results) {
      const line = r.file ? `sura ${r.sura} @${r.width}px ${r.file === 'index.html' ? 'AFTER ' : 'BEFORE'}: ${r.medianMs} ms to first verse, verse_translations ${r.vtRequests} req / ${r.vtMs} ms` : `theme summary requests: first visit ${r.themeMapRequestsFirstVisit}, second visit ${r.themeMapRequestsSecondVisit}`;
      console.log(`::notice title=chapter-load-speed::${line}`);
    }
  }
});
