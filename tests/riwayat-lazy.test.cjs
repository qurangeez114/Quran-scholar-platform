// Checks that a chapter no longer downloads the seven other readings (riwayat)
// up front, and that opening a verse's Riwayat tab still shows exactly what the
// main branch shows. Runs at phone (360px) and desktop (1280px) widths against
// the live, public read-only data. "Before" is main's index.html, saved by the
// workflow as index-before.html.
const { test } = require('node:test');
const assert = require('node:assert');
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const ROOT = path.join(__dirname, '..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg' };
const HAS_BEFORE = fs.existsSync(path.join(ROOT, 'index-before.html'));
const VERSES = [9, 20]; // 2:9 and 2:20 differ between Hafs and Warsh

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

async function openRiwayat(browser, base, file, width) {
  const ctx = await browser.newContext({ viewport: { width, height: width < 600 ? 780 : 900 } });
  const page = await ctx.newPage();
  let ayasBytes = 0, ayasHasRiwaya = false;
  page.on('response', async r => {
    const u = r.url();
    if (!/\/rest\/v1\/ayas\?/.test(u) || !/sura_id=eq\.2(&|$)/.test(u) || /aya_number=eq/.test(u)) return;
    if (/arabic_warsh/.test(decodeURIComponent(u))) ayasHasRiwaya = true;
    try { ayasBytes += (await r.body()).length; } catch (e) {}
  });
  await page.goto(`${base}/${file}?sura=2`, { waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => document.querySelectorAll('#verseArea .verse-card').length > 20, null, { timeout: 120000 });
  await page.waitForTimeout(1500);
  const panels = {};
  for (const n of VERSES) {
    await page.evaluate(n => {
      const card = document.getElementById('vc-' + n);
      card.scrollIntoView();
      const btn = [...card.querySelectorAll('.tab-btn')].find(b => /switchTab\(\d+,'riwayat'/.test(b.getAttribute('onclick') || ''));
      btn.click();
    }, n);
    await page.waitForFunction(n => { const p = document.getElementById('tp-' + n + '-riwayat'); return p && p.classList.contains('active') && !/Loading riwayat/.test(p.innerText) && p.innerText.trim().length > 20; }, n, { timeout: 60000 });
    await page.waitForTimeout(4000); // word colours and qiraat notes arrive after the panel
    panels[n] = await page.evaluate(n => document.getElementById('tp-' + n + '-riwayat').innerText.replace(/\s+/g, ' ').trim(), n);
  }
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  await ctx.close();
  return { panels, ayasBytes, ayasHasRiwaya, overflow };
}

test('riwayat load only when their tab opens', { timeout: 15 * 60 * 1000 }, async () => {
  const srv = await serve();
  const base = `http://127.0.0.1:${srv.address().port}`;
  const browser = await chromium.launch();
  try {
    for (const width of [360, 1280]) {
      const after = await openRiwayat(browser, base, 'index.html', width);
      console.log(`::notice title=riwayat-lazy::${width}px AFTER: chapter text ${Math.round(after.ayasBytes / 1024)} KB, riwaya columns in chapter load: ${after.ayasHasRiwaya}`);
      assert.strictEqual(after.ayasHasRiwaya, false, 'chapter load should not ask for the riwaya columns');
      assert.ok(after.overflow <= 1, `overflows by ${after.overflow}px at ${width}px`);
      for (const n of VERSES) assert.ok(/Warsh/i.test(after.panels[n]), `2:${n} Riwayat panel shows the readings at ${width}px`);
      if (HAS_BEFORE) {
        const before = await openRiwayat(browser, base, 'index-before.html', width);
        console.log(`::notice title=riwayat-lazy::${width}px BEFORE: chapter text ${Math.round(before.ayasBytes / 1024)} KB`);
        for (const n of VERSES) assert.strictEqual(after.panels[n], before.panels[n], `2:${n} Riwayat panel matches main at ${width}px`);
      }
    }
  } finally {
    await browser.close();
    srv.close();
  }
});
