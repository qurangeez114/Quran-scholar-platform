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
  let started = 0;
  page.on('request', r => { if (/supabase\.co/.test(r.url()) && r.method() !== 'OPTIONS') started++; });
  page.on('requestfinished', r => {
    const u = r.url();
    if (!/supabase\.co|alquran\.cloud/.test(u) || r.method() === 'OPTIONS') return;
    reqs.push({ u, ms: Math.max(0, r.timing().responseEnd) });
  });
  const t0 = Date.now();
  await page.goto(`${base}/${file}?sura=${sura}`, { waitUntil: 'domcontentloaded' });
  let ms = null;
  try {
    await page.waitForFunction(() => document.querySelectorAll('#verseArea .verse-card').length > 0, null, { timeout: 120000 });
    ms = Date.now() - t0;
  } catch (e) { /* recorded as a timeout */ }
  const atFirstVerse = started;
  await page.waitForTimeout(4000); // let requests fired by the render start
  const ayas = ms === null ? [] : await page.evaluate(() => (typeof CURRENT_AYAS !== 'undefined' ? CURRENT_AYAS : []).map(a => ({ n: a.aya_number, ...Object.fromEntries(['bengali','malay','spanish','chinese','swahili','hausa','tigrinya2','swedish','norwegian'].map(k => [k, a[k] || ''])) })));
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  return { ctx, page, ms, reqs, ayas, overflow, atFirstVerse, after4s: started };
}

const results = [];
test('chapter load speed, before and after', { timeout: 28 * 60 * 1000 }, async () => {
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
            const rwa = r.reqs.filter(q => q.u.includes('/riwayat_word_analysis')).length;
            const run = { ms: r.ms, vtRequests: vt.length, vtMs: Math.round(vt.reduce((s, q) => s + q.ms, 0)), rwa, dbRequests4s: r.after4s, overflow: r.overflow, ayas: r.ayas };
            console.log(`::notice title=chapter-load-speed run::sura ${sura} @${width}px ${file === 'index.html' ? 'AFTER ' : 'BEFORE'} run ${i + 1}: ${r.ms === null ? 'TIMEOUT >120 s' : r.ms + ' ms'} to first verse; database requests in first 4 s after: ${r.after4s} (riwayat ${rwa}); verse_translations ${vt.length} req`);
            runs.push(run);
            if (i === 0 && file === 'index.html' && r.ms !== null) await r.page.screenshot({ path: path.join(OUT, `sura${sura}-${width}.png`) });
            await r.ctx.close();
          }
          runs.sort((a, b) => (a.ms ?? 1e9) - (b.ms ?? 1e9));
          const med = runs[1];
          seen[file] = (runs.find(x => x.ms !== null) || {}).ayas || [];
          results.push({ width, sura, file, medianMs: med.ms, timeouts: runs.filter(x => x.ms === null).length, vtRequests: med.vtRequests, vtMs: med.vtMs, rwa: med.rwa, dbRequests4s: med.dbRequests4s, overflow: med.overflow });
          if (file === 'index.html') {
            // The live API sometimes stalls one load for both versions alike, so compare with main.
            const before = results.find(x => x.file === 'index-before.html' && x.sura === sura && x.width === width);
            const t = runs.filter(x => x.ms === null).length;
            assert.ok(t <= (before ? before.timeouts : 0) && t < 2, `sura ${sura} at ${width}px timed out ${t} of 3 times`);
            assert.ok(med.overflow <= 1, `sura ${sura} overflows by ${med.overflow}px at ${width}px`);
            assert.strictEqual(med.rwa, 0, 'no riwayat word lookups until the Riwayat tab opens');
          }
        }
        const after = seen['index.html'];
        assert.ok(after.length > 0, 'verses rendered');
        const filled = after.filter(a => VT_FIELDS.some(k => a[k])).length;
        assert.ok(filled > after.length * 0.9, `translations merged for ${filled}/${after.length} verses`);
        if (seen['index-before.html'] && seen['index-before.html'].length) assert.deepStrictEqual(after, seen['index-before.html'], `sura ${sura}: translations differ from main`);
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
      const line = r.file ? `MEDIAN sura ${r.sura} @${r.width}px ${r.file === 'index.html' ? 'AFTER ' : 'BEFORE'}: ${r.medianMs === null ? 'TIMEOUT' : r.medianMs + ' ms'} to first verse (${r.timeouts} timeouts of 3); database requests in 4 s: ${r.dbRequests4s} (riwayat ${r.rwa}); verse_translations ${r.vtRequests} req / ${r.vtMs} ms` : `theme summary requests: first visit ${r.themeMapRequestsFirstVisit}, second visit ${r.themeMapRequestsSecondVisit}`;
      console.log(`::notice title=chapter-load-speed::${line}`);
    }
  }
});
