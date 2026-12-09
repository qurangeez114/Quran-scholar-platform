// Reading shortcuts (qh-reading-nav.js): from the middle of a long chapter (al-Baqarah)
// one tap goes home, back to the top, or opens the languages, at phone and desktop widths.
// Checks that the bar sits inside the screen, does not cover the bottom menu, has
// finger-sized buttons, keeps the last verse clear, and that each button does its job.
// Runs the real index.html from a local static server.
const { test } = require('node:test');
const assert = require('node:assert');
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const ROOT = path.join(__dirname, '..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon', '.woff2': 'font/woff2' };
const OUT = path.join(ROOT, 'test-results', 'reading-nav');
const WIDTHS = [360, 390, 768, 1024, 1280];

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
async function shot(page, name) {
  try { await page.screenshot({ path: path.join(OUT, name), timeout: 8000 }); } catch (e) { console.log(`screenshot skipped: ${name}`); }
}
async function waitVerse(page, id) {
  try {
    await page.waitForSelector(id, { timeout: 60000 });
  } catch (first) {
    // Live data: retry once if the database was briefly unreachable.
    await page.waitForTimeout(5000);
    await page.reload({ waitUntil: 'domcontentloaded' });
    await page.waitForSelector(id, { timeout: 60000 });
  }
}
const geometry = () => {
  const bar = document.getElementById('qhReadNav'), r = bar.getBoundingClientRect();
  const nav = document.getElementById('bottom-nav'), n = nav && nav.getClientRects().length ? nav.getBoundingClientRect() : null;
  const btns = [...bar.querySelectorAll('.qh-rn-btn')].filter(b => b.getClientRects().length).map(b => {
    const x = b.getBoundingClientRect(); return { k: b.dataset.qhNav, w: Math.round(x.width), h: Math.round(x.height) };
  });
  return { l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), b: Math.round(r.bottom), w: innerWidth, h: innerHeight,
    navTop: n ? Math.round(n.top) : null, btns, hScroll: document.documentElement.scrollWidth > innerWidth + 1 };
};

test('reading shortcuts: home, top and languages from mid-chapter', { timeout: 600000 }, async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const srv = await serve();
  const base = `http://127.0.0.1:${srv.address().port}`;
  const browser = await chromium.launch();
  const report = [];
  try {
    for (const width of WIDTHS) {
      const phone = width <= 768;
      const ctx = await browser.newContext({ viewport: { width, height: width < 700 ? 800 : 900 }, isMobile: width < 700, hasTouch: width < 700 });
      const page = await ctx.newPage();
      page.on('pageerror', e => console.log(`${width}px page error: ${String(e.message).slice(0, 200)}`));
      // Whole chapter, opened at verse 150 the way a returning reader lands there
      // (a plain ?aya= link shows only a few verses around the one asked for).
      await page.goto(`${base}/index.html?sura=2&aya=150&pos=1`, { waitUntil: 'domcontentloaded' });
      await waitVerse(page, '#vc-150');
      await page.waitForSelector('#vc-286', { state: 'attached', timeout: 60000 });
      await page.waitForTimeout(2500);

      // At the very top of the chapter the bar stays out of the way.
      await page.evaluate(() => document.getElementById('vc-1')?.scrollIntoView({ block: 'start' }));
      await page.evaluate(() => { const a = document.getElementById('verseArea'); a.scrollTop = 0; window.scrollTo(0, 0); });
      await page.waitForTimeout(600);
      const atTop = await page.$eval('#qhReadNav', b => b.classList.contains('qh-show'));

      // Middle of al-Baqarah.
      await page.evaluate(() => document.getElementById('vc-150').scrollIntoView({ block: 'start' }));
      await page.waitForSelector('#qhReadNav.qh-show', { timeout: 10000 });
      await page.waitForTimeout(400);
      const g = await page.evaluate(geometry);
      await shot(page, `${width}-1-mid-chapter.png`);
      console.log(`::notice title=reading-nav ${width}px::${JSON.stringify({ atTop, ...g })}`);
      assert.strictEqual(atTop, false, `${width}px: no shortcuts bar at the top of the chapter`);
      assert.ok(g.l >= 0 && g.r <= g.w && g.t >= 0 && g.b <= g.h, `${width}px: bar inside the screen ${JSON.stringify(g)}`);
      if (g.navTop !== null) assert.ok(g.b <= g.navTop + 1, `${width}px: bar does not cover the bottom menu (${g.b} vs ${g.navTop})`);
      if (phone) assert.ok(g.navTop === null || Math.abs(g.b - g.navTop) <= 1, `${width}px: strip sits right on the bottom menu`);
      assert.ok(!g.hScroll, `${width}px: no sideways scrolling`);
      const kinds = g.btns.map(b => b.k).join(',');
      assert.strictEqual(kinds, phone ? 'home,top,lang,chapter,min' : 'home,top,lang,min', `${width}px: buttons ${kinds}`);
      for (const b of g.btns) assert.ok(b.h >= 44 && b.w >= 44, `${width}px: ${b.k} button is finger-sized (${b.w}x${b.h})`);
      assert.strictEqual(await page.$eval('#qhReadNav [data-qh-nav="min"]', b => b.getAttribute('aria-expanded')), 'true', `${width}px: bar starts open`);

      // Minimize shrinks the bar to a small Shortcuts tab; tapping it opens the bar again.
      await page.click('#qhReadNav [data-qh-nav="min"]');
      await page.waitForTimeout(400);
      const m = await page.evaluate(geometry);
      const mLabel = await page.$eval('#qhReadNav [data-qh-nav="min"]', b => b.textContent.trim() + '|' + b.getAttribute('aria-expanded'));
      await shot(page, `${width}-1b-minimized.png`);
      console.log(`::notice title=reading-nav minimized ${width}px::${JSON.stringify({ mLabel, ...m })}`);
      assert.strictEqual(m.btns.map(b => b.k).join(','), 'min', `${width}px: only the Shortcuts tab shows when minimized`);
      assert.ok(mLabel.endsWith('|false') && /Shortcuts/.test(mLabel), `${width}px: minimized tab reads Shortcuts (${mLabel})`);
      assert.ok(m.btns[0].h >= 44 && m.btns[0].w >= 44, `${width}px: Shortcuts tab is finger-sized`);
      assert.ok(m.r - m.l <= 200, `${width}px: minimized tab is small (${m.r - m.l}px wide)`);
      assert.ok(m.l >= 0 && m.r <= m.w && m.t >= 0 && m.b <= m.h, `${width}px: tab inside the screen`);
      if (m.navTop !== null) assert.ok(m.b <= m.navTop + 1, `${width}px: tab does not cover the bottom menu`);
      await page.evaluate(() => document.getElementById('vc-160').scrollIntoView({ block: 'start' }));
      await page.waitForTimeout(500);
      assert.ok(await page.$eval('#qhReadNav', b => b.classList.contains('qh-show') && b.classList.contains('qh-min')), `${width}px: stays minimized while reading on`);
      await page.click('#qhReadNav [data-qh-nav="min"]');
      await page.waitForTimeout(400);
      const back = (await page.evaluate(geometry)).btns.map(b => b.k).join(',');
      assert.strictEqual(back, kinds, `${width}px: opening the tab brings all buttons back`);
      await page.evaluate(() => document.getElementById('vc-150').scrollIntoView({ block: 'start' }));
      await page.waitForTimeout(400);

      // Languages opens the picker from here.
      await page.click('#qhReadNav [data-qh-nav="lang"]');
      await page.waitForSelector('#langPickerPanel', { state: 'visible', timeout: 10000 });
      assert.strictEqual(await page.$eval('#qhReadNav', b => b.classList.contains('qh-show')), false, `${width}px: bar hides while the picker is open`);
      await shot(page, `${width}-2-languages.png`);
      await page.click('#langPickerPanel button:has-text("Done")');
      await page.waitForSelector('#qhReadNav.qh-show', { timeout: 10000 });

      // Chapter (phones) opens the reading drawer at this verse.
      if (phone) {
        await page.click('#qhReadNav [data-qh-nav="chapter"]');
        await page.waitForSelector('.sidebar.open', { timeout: 10000 });
        await page.waitForTimeout(400);
        assert.strictEqual(await page.$eval('#qhReadNav', b => b.classList.contains('qh-show')), false, `${width}px: bar hides while the drawer is open`);
        await shot(page, `${width}-3-chapter-drawer.png`);
        await page.evaluate(() => window.closeSidebar && window.closeSidebar());
        await page.waitForSelector('#qhReadNav.qh-show', { timeout: 10000 });
      }

      // Top goes back to the start of the chapter, where the usual controls are.
      await page.evaluate(() => document.getElementById('vc-150').scrollIntoView({ block: 'start' }));
      await page.waitForSelector('#qhReadNav.qh-show', { timeout: 10000 });
      await page.click('#qhReadNav [data-qh-nav="top"]');
      await page.waitForTimeout(800);
      const top = await page.evaluate(() => {
        const c = document.querySelector('#verseArea .verse-card'), r = c.getBoundingClientRect(), lp = document.getElementById('langPickerBtn').getBoundingClientRect();
        return { first: `${c.dataset.sura}:${c.dataset.aya}`, firstTop: Math.round(r.top), h: innerHeight, langBtnTop: Math.round(lp.top),
          bar: document.getElementById('qhReadNav').classList.contains('qh-show'), url: location.search, cards: document.querySelectorAll('#verseArea .verse-card').length };
      });
      console.log(`::notice title=reading-nav top ${width}px::${JSON.stringify(top)}`);
      assert.strictEqual(top.first, '2:1', `${width}px: chapter starts at 2:1 (${JSON.stringify(top)})`);
      await shot(page, `${width}-5-after-top.png`);
      assert.ok(top.firstTop >= -5 && top.firstTop < top.h, `${width}px: verse 2:1 on screen after Top (${JSON.stringify(top)})`);
      assert.ok(top.langBtnTop >= 0 && top.langBtnTop < top.h, `${width}px: Languages button at the top is on screen after Top`);
      assert.strictEqual(top.bar, false, `${width}px: bar hides again at the top`);

      // Home goes to the chapter list; Back returns to the chapter.
      await page.evaluate(() => document.getElementById('vc-150').scrollIntoView({ block: 'start' }));
      await page.waitForSelector('#qhReadNav.qh-show', { timeout: 10000 });
      await page.waitForTimeout(1200);
      await Promise.all([page.waitForURL(u => !/[?&]sura=/.test(u.search), { timeout: 30000 }), page.click('#qhReadNav [data-qh-nav="home"]')]);
      await page.waitForSelector('body.qh-home-mode #qh-home-directory', { timeout: 30000 });
      await page.waitForTimeout(500);
      assert.strictEqual(await page.$eval('#qhReadNav', b => b.classList.contains('qh-show')), false, `${width}px: no bar on the home page`);
      await shot(page, `${width}-6-home.png`);
      await page.goBack({ waitUntil: 'domcontentloaded' });
      const backUrl = page.url();
      assert.ok(/[?&]sura=2\b/.test(backUrl), `${width}px: Back returns to al-Baqarah (${backUrl})`);
      // The last verse is not hidden behind the bar (checked last: the end of a chapter can lead on).
      await page.waitForSelector('#verseArea .verse-card', { timeout: 60000 });
      await page.waitForTimeout(2000);
      await page.evaluate(() => {
        const cards = document.querySelectorAll('#verseArea .verse-card'); cards[cards.length - 1].scrollIntoView({ block: 'end' });
        const a = document.getElementById('verseArea'); a.scrollTop = a.scrollHeight; window.scrollTo(0, document.documentElement.scrollHeight);
      });
      await page.waitForSelector('#qhReadNav.qh-show', { timeout: 10000 });
      await page.waitForTimeout(600);
      const end = await page.evaluate(() => {
        const cards = document.querySelectorAll('#verseArea .verse-card'), c = cards[cards.length - 1];
        return { aya: `${c.dataset.sura}:${c.dataset.aya}`, cardBottom: Math.round(c.getBoundingClientRect().bottom), barTop: Math.round(document.getElementById('qhReadNav').getBoundingClientRect().top) };
      });
      await shot(page, `${width}-4-chapter-end.png`);
      assert.ok(end.cardBottom <= end.barTop + 1, `${width}px: last verse ${end.aya} clear of the bar (${end.cardBottom} vs ${end.barTop})`);

      report.push(`${width}px: bar ${g.l}-${g.r} x ${g.t}-${g.b}, minimized tab ${m.l}-${m.r} x ${m.t}-${m.b}, bottom menu top ${g.navTop}, buttons ${g.btns.map(b => `${b.k} ${b.w}x${b.h}`).join(', ')}; last verse ${end.aya} ends ${end.cardBottom}px, bar top ${end.barTop}px; after Top 2:1 at ${top.firstTop}px; Back -> ${new URL(backUrl).search}`);
      await ctx.close();
    }
  } finally {
    fs.writeFileSync(path.join(OUT, 'report.txt'), report.join('\n') + '\n');
    for (const line of report) console.log(`::notice title=reading-nav summary::${line}`);
    await browser.close();
    srv.close();
  }
});
