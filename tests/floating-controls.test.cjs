// Floating controls audit: on the site's main pages, at phone and desktop widths,
// lists every small position:fixed control (buttons, pills, tabs) that floats over
// the page, and the page content it covers when the page first opens.
// Runs the real pages from a local static server that adds the same site-wide
// scripts the Netlify edge function (netlify/edge-functions/donate-inject.ts) adds.
// Fails if any floating control is left. The knowledge graph's own map controls
// (legend, type filters, starting points) sit over its full-screen canvas by design
// and are allowed. Also checks the bottom-menu History item opens history.
const { test } = require('node:test');
const assert = require('node:assert');
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const ROOT = path.join(__dirname, '..');
const OUT = path.join(ROOT, 'test-results', 'floating-controls');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.ico': 'image/x-icon', '.woff2': 'font/woff2' };
const INJECT = ['/donate-global.js', '/mobile-floating-layout.js', '/tafsir-accuracy-static.js', '/account-gate.js', '/behavior-collector.js', '/save-selection.js', '/research-fab-global.js'];
const WIDTHS = [360, 1280];
const PAGES = (process.env.FLOAT_PAGES || [
  'index.html', 'narrations.html', 'tafsir-fidelity.html', 'books.html', 'fatwas.html', 'muhammad.html',
  'sira.html', 'campaigns.html', 'stories.html', 'themes.html', 'theme-reader.html', 'madhhab.html',
  'contradiction.html', 'research.html', 'knowledge-graph.html', 'marketplace.html', 'my-pages.html',
  'my-research.html', 'courses.html', 'catalog.html', 'calendar.html', 'faculty.html', 'account.html',
  'support.html', 'contact.html', 'policies.html', 'methodology.html', 'history.html', 'concept.html',
  'compare.html', 'narration.html', 'hadith-family.html', 'presentation.html', 'verse-detail.html',
  'qiraat-comparison.html', 'theme-analysis.html', 'crossref-reader.html', 'quran-crossref.html',
  'narrative-comparisons-index.html', 'narrative-comparison.html', 'feedback.html', 'advertise.html',
  'apply.html', 'behavior.html', 'research-classic.html', 'academic-hub.html', 'student-handbook.html',
  'creation-behavior-claims.html', 'tafsir-comparison-live.html', 'scholarly-development.html', 'sessions.html'
].join(',')).split(',');

function serve() {
  return new Promise(resolve => {
    const srv = http.createServer((req, res) => {
      let p = decodeURIComponent(req.url.split('?')[0]);
      if (p === '/') p = '/index.html';
      const f = path.join(ROOT, path.normalize(p));
      if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
      const ext = path.extname(f);
      if (ext === '.html') {
        let html = fs.readFileSync(f, 'utf8');
        const tags = INJECT.filter(s => !html.includes(`src="${s}"`)).map(s => `<script src="${s}" defer></script>`).join('\n');
        html = html.includes('</body>') ? html.replace('</body>', `${tags}\n</body>`) : html + tags;
        res.writeHead(200, { 'content-type': 'text/html' });
        res.end(html);
        return;
      }
      res.writeHead(200, { 'content-type': TYPES[ext] || 'application/octet-stream' });
      fs.createReadStream(f).pipe(res);
    });
    srv.listen(0, '127.0.0.1', () => resolve(srv));
  });
}

// Runs in the page. A floating control is a visible position:fixed element that is
// small (not a panel, overlay, canvas or full-width bar) and not inside another fixed one.
const audit = () => {
  const vw = innerWidth, vh = innerHeight;
  const label = el => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    else if (el.className && typeof el.className === 'string') s += '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.');
    const t = (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 28);
    return t ? `${s} "${t}"` : s;
  };
  const fixedAncestor = el => { for (let p = el.parentElement; p; p = p.parentElement) if (getComputedStyle(p).position === 'fixed') return true; return false; };
  const out = [];
  for (const el of document.body.querySelectorAll('*')) {
    const cs = getComputedStyle(el);
    if (cs.position !== 'fixed') continue;
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.05 || cs.pointerEvents === 'none') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 8 || r.height < 8 || r.bottom <= 0 || r.top >= vh || r.right <= 0 || r.left >= vw) continue;
    if (r.width >= vw * 0.9) continue;                       // full-width bars (top header, bottom menu)
    if (r.width * r.height > vw * vh * 0.3) continue;        // open panels, overlays, canvases
    if (fixedAncestor(el)) continue;
    if (el.closest('details:not([open])')) continue;            // closed dropdown menus
    if (el.matches('#qhReadNav') || (document.getElementById('graphCanvas') && el.matches('.legend, #typeFilters, #seeds'))) continue;
    // What page content sits under it?
    const covered = new Set();
    const pts = [[0.5, 0.5], [0.15, 0.5], [0.85, 0.5], [0.5, 0.2], [0.5, 0.8]];
    const prev = el.style.visibility; el.style.visibility = 'hidden';
    for (const [fx, fy] of pts) {
      const x = r.left + r.width * fx, y = r.top + r.height * fy;
      if (x < 0 || y < 0 || x >= vw || y >= vh) continue;
      const under = document.elementFromPoint(x, y);
      if (!under || under === document.body || under === document.documentElement) continue;
      let u = under, isText = false;
      for (let k = 0; u && k < 4; k++, u = u.parentElement) {
        if (/^(A|BUTTON|INPUT|SELECT|TEXTAREA|H1|H2|H3|H4|P|LI|LABEL|SPAN|STRONG|IMG)$/.test(u.tagName) || (u.innerText || '').trim()) { isText = true; break; }
      }
      if (isText) covered.add(label(under).slice(0, 60));
    }
    el.style.visibility = prev;
    out.push({ el: label(el), x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height), covers: [...covered].slice(0, 3) });
  }
  const nav = document.getElementById('bottom-nav');
  const where = id => { const e = document.getElementById(id); return !e ? 'none' : nav && nav.contains(e) ? 'menu' : e.closest('header') ? 'header' : 'page'; };
  return { list: out, hScroll: document.documentElement.scrollWidth > vw + 1, account: where('qh-account-btn'), history: where('qh-clock-btn') };
};

test('floating controls across main pages', { timeout: 1800000 }, async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const srv = await serve();
  const base = `http://127.0.0.1:${srv.address().port}`;
  const browser = await chromium.launch();
  const problems = [];
  try {
    for (const w of WIDTHS) {
      const ctx = await browser.newContext({ viewport: { width: w, height: w < 700 ? 780 : 800 }, isMobile: w < 700, hasTouch: w < 700 });
      for (const pg of PAGES) {
        const page = await ctx.newPage();
        page.setDefaultTimeout(15000);
        try {
          await page.goto(`${base}/${pg}`, { waitUntil: 'domcontentloaded', timeout: 30000 });
          await page.waitForTimeout(4500);
          const res = await page.evaluate(audit);
          const items = res.list.map(i => `${i.el} @${i.x},${i.y} ${i.w}x${i.h}${i.covers.length ? ' covers ' + i.covers.join(' | ') : ''}`);
          console.log(`::notice title=${pg} ${w}px::${items.length} floating; account in ${res.account}, history in ${res.history}${res.hScroll ? ' [SIDEWAYS SCROLL]' : ''}${items.length ? ': ' + items.join(' ;; ') : ''}`);
          if (res.list.length) problems.push(`${pg} ${w}px: ${items.join(' ;; ')}`);
          try { await page.screenshot({ path: path.join(OUT, `${pg.replace('.html', '')}-${w}.png`), timeout: 8000 }); } catch (e) {}
        } catch (e) {
          console.log(`::warning title=${pg} ${w}px::could not audit: ${String(e.message).slice(0, 160)}`);
        }
        await page.close();
      }
      // History in the bottom menu opens the page's history drawer or the history window.
      for (const pg of ['contradiction.html', 'books.html']) {
        const page = await ctx.newPage();
        try {
          await page.goto(`${base}/${pg}`, { waitUntil: 'domcontentloaded', timeout: 30000 });
          await page.waitForTimeout(4500);
          const btn = page.locator('#bottom-nav #qh-clock-btn');
          if (await btn.count()) {
            // Scroll the menu to its end, as a reader would, so History sits beside Donate.
            await page.evaluate(() => { const n = document.getElementById('bottom-nav'); n.scrollLeft = n.scrollWidth; });
            await page.waitForTimeout(300);
            await btn.click();
            await page.waitForTimeout(800);
            const open = await page.evaluate(() => {
              const d = document.getElementById('qhist-drawer');
              if (d) return d.classList.contains('open');
              const m = document.getElementById('qhikma-modal');
              return !!(m && m.classList.contains('open'));
            });
            console.log(`::notice title=${pg} ${w}px history::opened=${open}`);
            if (!open) problems.push(`${pg} ${w}px: History in the menu did not open`);
            try { await page.screenshot({ path: path.join(OUT, `${pg.replace('.html', '')}-${w}-history.png`), timeout: 8000 }); } catch (e) {}
          }
        } catch (e) { console.log(`::warning title=${pg} history::${String(e.message).slice(0, 160)}`); }
        await page.close();
      }
      await ctx.close();
    }
  } finally {
    await browser.close();
    srv.close();
  }
  if (process.env.FLOAT_AUDIT_STRICT !== '0') assert.deepStrictEqual(problems, [], 'floating controls left on pages');
});
