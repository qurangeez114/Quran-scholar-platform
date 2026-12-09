/* Reading shortcuts for long chapters (index.html).
   Once the reader has scrolled away from the top of a chapter, a small bar offers
   Home, Top and Languages (plus Chapter on phones, which opens the chapter and verse
   drawer). On phones it sits just above the bottom menu; on wider screens it is a
   compact group in the lower right corner. It replaces the slim left-edge tab and the
   lone floating Languages button, and reuses their actions, so a language change still
   keeps the verse being read in place. A last button shrinks the bar to a small
   "Shortcuts" tab and opens it again; the bar always starts out open. */
(function () {
  if (window.__qhReadNav) return;
  window.__qhReadNav = true;

  var phoneMq = window.matchMedia('(max-width:768px)');
  var bar, langCount, toggle, minimized = false, queued = false;

  var CSS = [
    '#qhDrawerHandle,#qhLangFab{display:none!important}',
    '#qhReadNav{position:fixed;z-index:2147482990;display:none;box-sizing:border-box;font:700 12px/1.1 Arial,sans-serif;color:#7d5f14}',
    '#qhReadNav.qh-show{display:flex}',
    '#qhReadNav .qh-rn-btn{display:flex;align-items:center;justify-content:center;gap:6px;min-height:44px;margin:0;padding:0 14px;border:0;background:none;color:inherit;font:inherit;text-decoration:none;cursor:pointer;-webkit-tap-highlight-color:transparent;white-space:nowrap}',
    '#qhReadNav .qh-rn-ico{font-size:17px;line-height:1}',
    '#qhReadNav .qh-rn-count{background:#7d5f14;color:#fff;border-radius:9px;padding:2px 6px;font-size:10px;line-height:1.2}',
    '#qhReadNav .qh-rn-count:empty{display:none}',
    '#qhReadNav .qh-rn-btn:focus-visible{outline:3px solid #9c742a;outline-offset:-3px;border-radius:8px}',
    '#qhReadNav .qh-rn-btn:hover{background:rgba(212,168,48,.16)}',
    '#qhReadNav [data-qh-nav="chapter"]{display:none}',
    /* Minimized: only the small Shortcuts tab stays. */
    '#qhReadNav.qh-min .qh-rn-btn:not(.qh-rn-toggle){display:none!important}',
    /* Wide screens: one compact group in the lower right corner. */
    '@media (min-width:769px){',
    '  #qhReadNav{right:22px;border:2px solid #D4A830;border-radius:24px;background:#FDF5DE;box-shadow:0 3px 14px rgba(0,0,0,.22);overflow:hidden}',
    '  #qhReadNav .qh-rn-btn+.qh-rn-btn{border-left:1px solid #E8C97B}',
    '}',
    /* Phones: a slim strip docked on top of the bottom menu, four equal buttons. */
    '@media (max-width:768px){',
    '  #qhReadNav{left:0;right:0;background:#FDF5DE;border-top:1px solid #D4A830;box-shadow:0 -2px 8px rgba(0,0,0,.10)}',
    '  #qhReadNav .qh-rn-btn{flex:1 1 0;min-width:0;flex-direction:column;gap:2px;padding:4px 2px;font-size:11px;min-height:48px}',
    '  #qhReadNav .qh-rn-btn+.qh-rn-btn{border-left:1px solid #E8C97B}',
    '  #qhReadNav [data-qh-nav="chapter"]{display:flex}',
    '  #qhReadNav .qh-rn-count{display:none}',
    '  #qhReadNav .qh-rn-toggle{flex:0 0 52px}',
    '  #qhReadNav.qh-min{left:auto;right:8px;border:1px solid #D4A830;border-bottom:0;border-radius:14px 14px 0 0}',
    '  #qhReadNav.qh-min .qh-rn-toggle{flex:0 0 auto;flex-direction:row;gap:6px;padding:0 16px;font-size:12px}',
    '}',
    /* Keep the last verse of a chapter clear of the bar and the bottom menu. */
    'html.qh-readnav-on body #verseArea.verse-area{padding-bottom:calc(170px + env(safe-area-inset-bottom,0px))!important}',
    'html[data-theme="dark"] #qhReadNav{background:#2b2721;color:#e8c97b;border-color:#8a6d2a}',
    '@media print{#qhReadNav{display:none!important}}'
  ].join('\n');

  function area() { return document.getElementById('verseArea'); }
  function shown(el) { return !!(el && el.getClientRects().length); }
  function reading() {
    if (document.body.classList.contains('qh-home-mode')) return false;
    var a = area();
    return !!(a && a.offsetParent !== null && a.querySelector('.verse-card'));
  }
  // The element that scrolls the verses: the reading pane on wide screens, the page on phones.
  function scroller() {
    var el = area();
    while (el && el !== document.body && el !== document.documentElement) {
      var oy = getComputedStyle(el).overflowY;
      if ((oy === 'auto' || oy === 'scroll') && el.scrollHeight > el.clientHeight + 1) return el;
      el = el.parentElement;
    }
    return null;
  }
  function scrolledBy() {
    var s = scroller(), y = s ? s.scrollTop : 0;
    return Math.max(y, window.scrollY || 0, document.documentElement.scrollTop || 0, document.body.scrollTop || 0);
  }
  function inView(el) {
    if (!shown(el)) return false;
    var r = el.getBoundingClientRect();
    return r.bottom > 4 && r.top < window.innerHeight - 4 && r.width > 0;
  }
  // The reader's own controls at the top of the chapter are still on screen.
  function topControlsInView() {
    var single = document.querySelector('#verseArea .qh-single-toolbar');
    if (single && document.querySelector('#verseArea .qh-single-card')) return inView(single);
    if (phoneMq.matches) return inView(document.querySelector('.top-bar .menu-toggle')) || inView(document.getElementById('langPickerBtn'));
    return inView(document.getElementById('langPickerBtn'));
  }
  function overlayOpen() {
    var p = document.getElementById('langPickerPanel'), s = document.getElementById('qhSingleLangSheet');
    if (p && p.style.display !== 'none' && p.style.display !== '') return true;
    if (s && s.classList.contains('qh-open')) return true;
    var sb = document.querySelector('.sidebar');
    return !!(phoneMq.matches && sb && sb.classList.contains('open'));
  }
  function bottomOffset() {
    var nav = document.getElementById('bottom-nav');
    if (!shown(nav)) return 0;
    var t = nav.getBoundingClientRect().top;
    return t > 0 && t < window.innerHeight ? Math.round(window.innerHeight - t) : 0;
  }
  function languageCount() {
    var f = window.qhSingleMode;
    if (f && f.active && document.querySelector('#verseArea .qh-single-card')) return (f.languages[f.lang] || [f.lang])[0];
    var c = document.getElementById('langCount');
    return c ? c.textContent.trim() : '';
  }

  function refresh() {
    queued = false;
    if (!bar) return;
    var show = reading() && !overlayOpen() && (!topControlsInView() || scrolledBy() > window.innerHeight);
    bar.classList.toggle('qh-show', show);
    document.documentElement.classList.toggle('qh-readnav-on', show);
    if (!show) return;
    var off = bottomOffset();
    bar.style.bottom = phoneMq.matches ? off + 'px' : (off + 16) + 'px';
    if (langCount) langCount.textContent = languageCount();
  }
  function queue() {
    if (queued) return;
    queued = true;
    requestAnimationFrame(refresh);
  }

  function goTop() {
    var s = scroller();
    if (s) s.scrollTop = 0;
    window.scrollTo(0, 0);
    document.documentElement.scrollTop = 0;
    document.body.scrollTop = 0;
    // Phone single-language reading hides the header while reading; show it again at the top.
    document.documentElement.classList.remove('qh-phone-header-hidden');
    queue();
    var target = document.getElementById('langPickerBtn');
    if (!inView(target)) target = document.querySelector('#verseArea .qh-single-toolbar select, #verseArea .verse-card');
    if (target && target.focus) { try { target.focus({ preventScroll: true }); } catch (e) {} }
  }
  // Same action as the old floating button: opens the language picker (or the single-language
  // sheet) and keeps the verse being read in place while languages change.
  function openLanguages() {
    var fab = document.getElementById('qhLangFab');
    if (fab) fab.click();
    else if (typeof window.toggleLangPicker === 'function') window.toggleLangPicker();
    queue();
  }
  // Phones: open the reading drawer (chapter, verse and languages), set to the verse being read.
  function openChapter() {
    var h = document.getElementById('qhDrawerHandle');
    if (h) h.click();
    else if (typeof window.toggleSidebar === 'function') window.toggleSidebar();
    queue();
  }

  // Shrink the bar to its small tab, or open it again. It starts open on every page load.
  function setMinimized(v) {
    minimized = !!v;
    bar.classList.toggle('qh-min', minimized);
    toggle.setAttribute('aria-expanded', minimized ? 'false' : 'true');
    toggle.setAttribute('aria-label', minimized ? 'Show the reading shortcuts: Home, Top and Languages' : 'Minimize the reading shortcuts');
    toggle.querySelector('.qh-rn-ico').textContent = minimized ? '▴' : '▾';
    toggle.querySelector('.qh-rn-label').textContent = minimized ? 'Shortcuts' : 'Hide';
    queue();
  }

  function build() {
    if (document.getElementById('qhReadNav')) return;
    var st = document.createElement('style');
    st.id = 'qh-reading-nav-style';
    st.textContent = CSS;
    document.head.appendChild(st);

    bar = document.createElement('nav');
    bar.id = 'qhReadNav';
    bar.setAttribute('aria-label', 'Reading shortcuts');
    bar.innerHTML =
      '<a class="qh-rn-btn" data-qh-nav="home" href="index.html" aria-label="Home: all chapters"><span class="qh-rn-ico" aria-hidden="true">⌂</span><span>Home</span></a>' +
      '<button type="button" class="qh-rn-btn" data-qh-nav="top" aria-label="Back to the top of this chapter"><span class="qh-rn-ico" aria-hidden="true">↑</span><span>Top</span></button>' +
      '<button type="button" class="qh-rn-btn" data-qh-nav="lang" aria-label="Change or add languages for the verses you are reading"><span class="qh-rn-ico" aria-hidden="true">🌐</span><span>Languages</span><span class="qh-rn-count"></span></button>' +
      '<button type="button" class="qh-rn-btn" data-qh-nav="chapter" aria-label="Go to another chapter or verse"><span class="qh-rn-ico" aria-hidden="true">☰</span><span>Chapter</span></button>' +
      '<button type="button" class="qh-rn-btn qh-rn-toggle" data-qh-nav="min" aria-expanded="true" aria-label="Minimize the reading shortcuts"><span class="qh-rn-ico" aria-hidden="true">▾</span><span class="qh-rn-label">Hide</span></button>';
    document.body.appendChild(bar);
    langCount = bar.querySelector('.qh-rn-count');
    bar.querySelector('[data-qh-nav="top"]').addEventListener('click', goTop);
    bar.querySelector('[data-qh-nav="lang"]').addEventListener('click', openLanguages);
    bar.querySelector('[data-qh-nav="chapter"]').addEventListener('click', openChapter);
    toggle = bar.querySelector('[data-qh-nav="min"]');
    toggle.addEventListener('click', function () { setMinimized(!minimized); });

    window.addEventListener('scroll', queue, { passive: true, capture: true });
    window.addEventListener('resize', queue, { passive: true });
    if (phoneMq.addEventListener) phoneMq.addEventListener('change', queue);
    var mo = new MutationObserver(queue);
    var a = area();
    if (a) mo.observe(a, { childList: true });
    mo.observe(document.body, { attributes: true, attributeFilter: ['class'] });
    var sb = document.querySelector('.sidebar');
    if (sb) mo.observe(sb, { attributes: true, attributeFilter: ['class'] });
    var p = document.getElementById('langPickerPanel');
    if (p) mo.observe(p, { attributes: true, attributeFilter: ['style'] });
    var lc = document.getElementById('langCount');
    if (lc) mo.observe(lc, { childList: true, characterData: true, subtree: true });
    // The single-language sheet is created on first use.
    document.addEventListener('click', function () { setTimeout(queue, 50); }, true);
    queue();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build);
  else build();
})();
