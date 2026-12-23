/* Shared page chrome: adds the bottom menu and the 🕐 History button to any
   page that doesn't already have them, and loads the History modal if the
   page didn't. Safe to include on every page (idempotent). */
(function () {
  'use strict';
  var WHATSAPP_GROUP='https://chat.whatsapp.com/K1lPps6azg7LV5Us2aNjWj';
  // Site icon for every page that loads the shared chrome.
  if (!document.querySelector('link[rel~="icon"]')) {
    var icon = document.createElement('link');
    icon.rel = 'icon'; icon.type = 'image/svg+xml'; icon.href = '/favicon.svg';
    document.head.appendChild(icon);
  }
  // Professional English reading typography for translations and research passages.
  // All other scripts and navigation keep their existing typefaces.
  if (!document.getElementById('qh-english-reading-css')) {
    var englishFontStyle = document.createElement('link');
    englishFontStyle.id = 'qh-english-reading-css';
    englishFontStyle.rel = 'stylesheet';
    englishFontStyle.href = '/english-reading.css?v=6';
    document.head.appendChild(englishFontStyle);
  }
  // Shared verse typography. Target scripture content only, never Arabic labels,
  // menus, search fields, or word-study controls. Load on every page using chrome.
  if (!document.getElementById('qh-global-verse-reading')) {
    var verseStyle = document.createElement('style');
    verseStyle.id = 'qh-global-verse-reading';
    verseStyle.textContent = [
      '.verse-card .arabic-text,.verse-card .verse-body .arabic-text,',
      '.verse-card .verse-arabic,.qh-xref-flow-line .qh-xref-arabic,',
      '.qh-crossref-flow .qh-xref-arabic{',
      "font-family:'Noto Naskh Arabic','Amiri',serif!important;",
      'font-weight:400!important;font-style:normal!important;',
      'direction:rtl!important;text-align:right!important;text-align-last:auto!important;',
      'word-spacing:normal!important;letter-spacing:normal!important;',
      'white-space:normal!important;line-height:2.1!important;}',
      '.verse-card .arabic-text .qh-theme-ar-word,',
      '.qh-xref-flow-line .qh-xref-ar-word,',
      '.qh-crossref-flow .qh-xref-ar-word{',
      'display:inline!important;position:relative!important;',
      'font-style:normal!important;white-space:nowrap!important;',
      'word-spacing:normal!important;letter-spacing:normal!important;',
      'margin:0!important;padding:0!important;vertical-align:baseline!important;}',
      '.verse-card .verse-body .english-text,',
      '.verse-card .verse-body .tigrinya-text,',
      '.verse-card .verse-body .amharic-text,',
      '.qh-xref-flow-line>span:not(.qh-xref-arabic){',
      'font-style:normal!important;font-weight:400!important;',
      'white-space:normal!important;text-shadow:none!important;}'
    ].join('');
    document.head.appendChild(verseStyle);
  }
  // Site-wide motion layer (site-motion.js). Idempotent; respects reduced motion.
  if (!document.querySelector('script[src$="site-motion.js"]') && !window.__qhMotion) {
    var __m = document.createElement('script'); __m.src = '/site-motion.js'; __m.defer = true;
    document.head.appendChild(__m);
  }

  // Load phone geometry even when an HTML response bypasses edge injection.
  // The mobile script is idempotent when the edge also supplies it.
  if (!document.querySelector('script[src*="mobile-floating-layout.js"]')) {
    var mobileLayout = document.createElement('script');
    mobileLayout.src = '/mobile-floating-layout.js?v=20261104-gutter';
    mobileLayout.defer = true;
    document.head.appendChild(mobileLayout);
  }
  // Presentation building is for signed-in members: visitors who tap an
  // "Add to presentation" control get a sign-in prompt instead.
  if (!document.querySelector('script[src*="presentation-gate.js"]')) {
    var presGate = document.createElement('script');
    presGate.src = '/presentation-gate.js?v=20261119';
    document.head.appendChild(presGate);
  }
  // Grouped left to right: scripture and sources | the Prophet and history |
  // study tools | your account. A 4th item of 1 marks the last button of a group.
  var NAV = [
    ['index.html','📖','Quran'],['narrations.html','🧵','Narrations'],['tafsir-fidelity.html','🔍','Tefsir'],['books.html','📕','Books'],['fatwas.html','🧾','Fatwa',1],
    ['muhammad.html','☪️','Muhammad'],['sira.html','🕌','Sīra'],['campaigns.html','⚔️','Campaigns'],['stories.html','📚','Stories',1],
    ['themes.html','🗂️','Themes'],['madhhab.html','⚖️','Madhhab'],['contradiction.html','⚡','Tensions'],['research.html','🔬','Research'],['knowledge-graph.html','🕸️','Graph',1],
    ['marketplace.html','🛒','Market'],['my-pages.html','🗃️','My Page'],['my-research.html','🗄️','Saved']
  ];
  function file() { var f = location.pathname.split('/').pop(); return f || 'index.html'; }

  function loadModal() {
    if (typeof window.qhikmaOpenModal === 'function' || document.getElementById('qh-modal-js')) return;
    var s = document.createElement('script'); s.id = 'qh-modal-js'; s.src = '/activity-history.js'; document.head.appendChild(s);
    if (!document.querySelector('link[href$="activity-history.css"]')) {
      var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/activity-history.css'; document.head.appendChild(l);
    }
  }

  var PARENT = {'campaign-detail.html':'campaigns.html','verse-detail.html':'index.html','narration.html':'narrations.html','theme-reader.html':'themes.html','theme-analysis.html':'themes.html','study_page.html':'index.html','qiraat-comparison.html':'index.html','quran-crossref.html':'index.html'};
  function navHtml() {
    var cur = PARENT[file()] || file();
    return NAV.map(function (n) {
      return '<a class="bnav-btn' + (n[3] ? ' bnav-grp-end' : '') + (n[0] === cur ? ' active' : '') + '" href="/' + n[0] + '"' + (n[0] === cur ? ' aria-current="page"' : '') + '><span class="bni">' + n[1] + '</span><span>' + n[2] + '</span></a>';
    }).join('') +
      // Donate is pinned to the right end of the bar on phones (see CSS), so it
      // is always one tap away without floating over the page content.
      '<a class="bnav-btn bnav-donate' + (file() === 'support.html' ? ' active' : '') + '" href="/support.html" data-qh-money="donate" aria-label="Support Quran Hikma with a donation"><span class="bni">💛</span><span>Donate</span></a>';
  }

  function addNav() {
    // Centralized, consistent navigation: overrides legacy page-specific nav markup
    // without allowing multiple bars to overlap.
    var st = document.getElementById('qh-unified-nav-style');
    if (!st) {
      st = document.createElement('style'); st.id = 'qh-unified-nav-style';
      st.textContent =
        '#bottom-nav{position:fixed!important;bottom:0!important;left:0!important;right:0!important;top:auto!important;width:100%!important;height:calc(60px + env(safe-area-inset-bottom,0px))!important;min-height:60px!important;background:#FDFAF4!important;border-top:1px solid #D4C7AA!important;display:flex!important;flex-direction:row!important;z-index:2147483000!important;overflow-x:auto!important;overflow-y:hidden!important;scrollbar-width:none!important;box-shadow:0 -2px 9px rgba(0,0,0,.12)!important;padding:0!important;margin:0!important;white-space:nowrap!important;}' +
        '#bottom-nav::-webkit-scrollbar{display:none!important}' +
        '#bottom-nav .bnav-btn{box-sizing:border-box!important;flex:0 0 66px!important;min-width:66px!important;max-width:66px!important;width:66px!important;height:56px!important;min-height:56px!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:1px!important;padding:2px 1px!important;margin:0!important;background:transparent!important;border:0!important;border-right:1px solid #EEE5D7!important;border-radius:0!important;color:#524a3b!important;font:600 10px/1.2 Arial,sans-serif!important;letter-spacing:0!important;text-transform:none!important;text-decoration:none!important;text-align:center!important;overflow:hidden!important;white-space:nowrap!important;cursor:pointer!important;}' +
        '#bottom-nav .bnav-btn .bni{font-size:19px!important;line-height:23px!important;display:block!important;margin:0!important}' +
        '#bottom-nav .bnav-btn.bnav-grp-end{border-right:2px solid #D4C7AA!important}' +
        '#bottom-nav .bnav-btn.active{background:#F3E8CF!important;color:#754e0c!important;box-shadow:inset 0 3px #886a1f!important}' +
        '#bottom-nav .bnav-btn:focus-visible{outline:2px solid #9c742a!important;outline-offset:-3px!important}' +
        'body{padding-bottom:calc(72px + env(safe-area-inset-bottom,0px))!important}' +
        '#bnav,.fatwa-bottom-nav{display:none!important}' +
        '@media(min-width:900px){#bottom-nav .bnav-btn{flex-basis:56px!important;min-width:56px!important;max-width:56px!important;width:56px!important}}' +
        '#bottom-nav .bnav-donate{position:sticky!important;right:0!important;margin-left:auto!important;z-index:1!important;background:#7d5f14!important;color:#fff!important;border-right:0!important;box-shadow:-3px 0 8px rgba(0,0,0,.14)!important}' +
        '#bottom-nav .bnav-donate.active{background:#5e470f!important;color:#fff!important}' +
        '#bottom-nav .bnav-tool{cursor:pointer!important;font-family:Arial,sans-serif!important}' +
        // Floating controls now live in this bar, so none sit over the page.
        'body:has(#bottom-nav .bnav-donate) #quranhikma-global-donate,body.qh-nav-history #qhist-btn,body.qh-nav-history #fab-menu{display:none!important}';
      document.head.appendChild(st);
    }
    var existing = document.getElementById('bottom-nav');
    if (!existing) { existing=document.createElement('nav');existing.id='bottom-nav';document.body.appendChild(existing); }
    existing.setAttribute('aria-label','QuranHikma site navigation');
    existing.innerHTML=navHtml();
    // Make the newly active item visible on narrow screens.
    var active=existing.querySelector('.active');
    if (active && active.offsetLeft > existing.clientWidth-90) {
      existing.scrollLeft=Math.max(0,active.offsetLeft-existing.clientWidth/2+40);
    }
  }

  // Bottom-menu item for site-wide tools (History, Account), placed just before
  // Donate so it never floats over the page.
  function navTool(id, icon, text, label) {
    var nav = document.getElementById('bottom-nav');
    if (!nav) return null;
    var el = document.createElement(id === 'qh-account-btn' ? 'a' : 'button');
    if (el.tagName === 'BUTTON') el.type = 'button';
    el.id = id;
    el.className = 'bnav-btn bnav-tool';
    el.setAttribute('aria-label', label);
    el.innerHTML = '<span class="bni">' + icon + '</span><span class="bnav-tool-text"></span>';
    el.querySelector('.bnav-tool-text').textContent = text;
    var donate = nav.querySelector('.bnav-donate');
    nav.insertBefore(el, donate || null);
    return el;
  }

  function addClock() {
    if (document.querySelector('#qh-clock-btn, [onclick*="qhikmaOpenModal"], [onclick*="toggleHistory"]')) return;
    var h = document.querySelector('header');
    // Pages with their own history drawer (#qhist-btn) used a floating circle; the
    // drawer now opens from the bottom menu instead.
    if (h && !document.getElementById('qhist-btn')) {
      var b = document.createElement('button');
      b.id = 'qh-clock-btn'; b.type = 'button'; b.title = 'Activity History'; b.textContent = '🕐';
      b.setAttribute('aria-label', 'Activity History');
      b.style.cssText = 'background:none;border:1px solid #E8C97B;border-radius:50%;width:36px;height:36px;cursor:pointer;font-size:18px;color:#C9A84C;display:flex;align-items:center;justify-content:center;flex-shrink:0;';
      b.onclick = function () { if (window.qhikmaOpenModal) window.qhikmaOpenModal(); };
      h.appendChild(b);
      return;
    }
    var t = navTool('qh-clock-btn', '🕐', 'History', 'Activity History');
    if (!t) return;
    document.body.classList.add('qh-nav-history');
    t.addEventListener('click', function (e) {
      e.stopPropagation();
      if (document.getElementById('qhist-drawer') && typeof window.qnavToggleHist === 'function') window.qnavToggleHist();
      else if (window.qhikmaOpenModal) window.qhikmaOpenModal();
    });
  }

  // Accessibility: skip link to the main landmark and a visible keyboard focus ring.
  function addA11y() {
    if (document.getElementById('qh-skip')) return;
    var st = document.createElement('style');
    st.textContent = '#qh-skip{position:absolute;left:8px;top:-60px;z-index:10000;background:#17130c;color:#fff;padding:10px 14px;border-radius:6px;font-weight:700;text-decoration:none}#qh-skip:focus{top:8px}' +
      'a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,[tabindex]:focus-visible{outline:3px solid #9c742a;outline-offset:2px}';
    document.head.appendChild(st);
    var m = document.querySelector('main');
    if (!m) return;
    if (!m.id) m.id = 'main';
    if (!m.hasAttribute('tabindex')) m.setAttribute('tabindex', '-1');
    var k = document.createElement('a'); k.id = 'qh-skip'; k.href = '#' + m.id; k.textContent = 'Skip to main content';
    var kn = document.createElement('nav'); kn.setAttribute('aria-label', 'Skip link'); kn.appendChild(k);
    document.body.insertBefore(kn, document.body.firstChild);
  }

  function addAccount() {
    if (document.getElementById('qh-account-btn')) return;
    var h = document.querySelector('header');
    var a;
    if (h) {
      a = document.createElement('a');
      a.id = 'qh-account-btn'; a.textContent = '👤';
      a.style.cssText = 'text-decoration:none;border:1px solid #E8C97B;border-radius:50%;width:36px;height:36px;font-size:18px;color:#C9A84C;display:flex;align-items:center;justify-content:center;flex-shrink:0;background:none;';
      h.appendChild(a);
    } else {
      a = navTool('qh-account-btn', '👤', 'Log in', 'Log in or open your account');
      if (!a) return;
    }
    a.href = '/account.html';
    // Signed-in visitors see "My account", not a login prompt next to "Log out".
    function label() {
      var signedIn = false;
      try { var raw = localStorage.getItem('sb-ylosytbxpzxzwfzjpaej-auth-token'); var t = raw && JSON.parse(raw); signedIn = !!(t && t.access_token && (!t.expires_at || t.expires_at * 1000 > Date.now() || t.refresh_token)); } catch (e) {}
      a.title = signedIn ? 'My account' : 'Log in / My account';
      a.setAttribute('aria-label', signedIn ? 'Open my account' : 'Log in or open your account');
      var txt = a.querySelector('.bnav-tool-text');
      if (txt) txt.textContent = signedIn ? 'Account' : 'Log in';
    }
    label();
    window.addEventListener('storage', function (e) { if (!e.key || e.key.indexOf('auth-token') !== -1) label(); });
    setInterval(label, 5000);
  }

  function addSchoolNav() {
    var path = location.pathname.charAt(0)==='/' ? location.pathname.slice(1) : location.pathname;
    if (!["courses.html","course.html","lesson.html","student-dashboard.html","instructor-dashboard.html","faculty.html","faculty-profile.html","faculty-admin.html","apply.html","academic-hub.html","account.html","login.html","my-pages.html","my-research.html","quiz-results.html","sample-course.html","sample-video-class.html","admin-dashboard.html","admin-users.html","admin-evaluation-manager.html","instructor-welcome.html","student-welcome.html","instructor-guide.html","admin/lms.html","admin/courses.html","admin/lesson-manager.html","admin/quiz-builder.html","admin/grading.html","admin/bulk-enrollment.html","admin/analytics.html","admin/deleted-accounts.html"].includes(path)) return;
    if (document.getElementById('qh-school-topnav')) return;
    var s = document.createElement('style');
    s.id='qh-school-topnav-css';
    s.textContent =
      '#qh-school-topnav{min-width:0;max-width:100%;box-sizing:border-box;position:sticky;top:0;z-index:10001;background:#fbf8f0;border-bottom:1px solid #d9cdb7;box-shadow:0 2px 7px #1c211914;font:500 13px/1.4 Arial,sans-serif;color:#382f24}' +
      '#qh-school-topnav .qh-school-inner{max-width:1400px;margin:auto;display:flex;align-items:center;gap:4px;padding:6px 14px;overflow-x:auto;scrollbar-width:thin}' +
      '#qh-school-topnav .qh-school-brand{font-weight:750;color:#694a20;text-decoration:none;white-space:nowrap;padding:8px 11px;margin-right:12px;border-right:1px solid #ddd0b7}' +
      '#qh-school-topnav details{position:relative;flex:0 0 auto}' +
      '#qh-school-topnav summary,#qh-school-topnav .qh-school-link{display:inline-flex;align-items:center;gap:6px;padding:9px 12px;border-radius:6px;color:#3f372d;text-decoration:none;white-space:nowrap;cursor:pointer;list-style:none;font-weight:600}' +
      '#qh-school-topnav summary::-webkit-details-marker{display:none}' +
      '#qh-school-topnav summary::after{content:"⌄";font-size:14px;color:#866c3f}' +
      '#qh-school-topnav summary:hover,#qh-school-topnav .qh-school-link:hover,#qh-school-topnav details[open]>summary{background:#f0e6d3}' +
      '#qh-school-topnav .qh-school-menu{position:fixed;z-index:10002;min-width:220px;max-width:calc(100vw - 24px);max-height:min(65vh,500px);overflow-y:auto;background:#fff;border:1px solid #ded0b8;border-radius:9px;padding:6px;box-shadow:0 12px 30px #20201b28}' +
      '#qh-school-topnav .qh-school-menu a{display:block;text-decoration:none;border-radius:5px;padding:10px 12px;color:#393126;white-space:normal;font-size:13px}' +
      '#qh-school-topnav .qh-school-menu a:hover,#qh-school-topnav .qh-school-menu a:focus-visible{background:#f7eddb;color:#653e06}' +
      '#qh-school-topnav .qh-current{color:#855b1a!important;background:#f5ead5}' +
      '@media(max-width:650px){#qh-school-topnav .qh-school-inner{padding:3px 7px;gap:0}#qh-school-topnav .qh-school-brand{padding:8px 7px;margin-right:5px;font-size:12px}#qh-school-topnav summary,#qh-school-topnav .qh-school-link{padding:8px 9px;font-size:12px}}';
    document.head.appendChild(s);
    var root = document.createElement('nav'); root.id='qh-school-topnav'; root.setAttribute('aria-label','School navigation');
    var groups = [
      ['Explore',[['Courses','/courses.html'],['Sample class','/sample-video-class.html'],['Apply to study','/apply.html'],['Faculty directory','/faculty.html'],['Academic calendar','/calendar.html'],['Contact','/contact.html']]],
      ['My Learning',[['Student dashboard','/student-dashboard.html'],['My courses','/academic-hub.html?tab=courses'],['Learning groups','/academic-hub.html?tab=groups'],['Live classes','/academic-hub.html?tab=live'],['Quiz results','/quiz-results.html'],['My progress','/my-progress.html'],['Transcript & certificates','/transcript.html']]],
      ['Teaching',[['Instructor dashboard','/instructor-dashboard.html'],['Manage courses','/admin/courses.html'],['Grading','/admin/grading.html'],['Bulk enrollment','/admin/bulk-enrollment.html'],['Instructor guide','/instructor-guide.html'],['Faculty profile','/faculty-profile.html']]],
      ['Community',[['Faculty','/faculty.html'],['Messages','/academic-hub.html?tab=messages'],['Research workspace','/my-research.html'],['Join our WhatsApp group',WHATSAPP_GROUP]]],
      ['Administration',[['Admin dashboard','/admin-dashboard.html'],['School administration','/admin/lms.html'],['Student applications','/admin/lms.html'],['Manage users','/admin-users.html'],['Analytics','/admin/analytics.html']]]
    ];
    var inner=document.createElement('div');inner.className='qh-school-inner';
    var brand=document.createElement('a');brand.className='qh-school-brand';brand.href='/courses.html';brand.textContent='QuranHikma School';inner.appendChild(brand);
    groups.forEach(function(g){var d=document.createElement('details'),sm=document.createElement('summary'),m=document.createElement('div');sm.textContent=g[0];m.className='qh-school-menu';m.hidden=false;g[1].forEach(function(link){var a=document.createElement('a');a.href=link[1];a.textContent=link[0];if(/^https?:\/\//.test(link[1])){a.target='_blank';a.rel='noopener';a.className='qh-whatsapp-join';}if((location.pathname+location.search)===link[1] || (location.pathname===link[1] && !location.search))a.classList.add('qh-current');m.appendChild(a);});d.appendChild(sm);d.appendChild(m);d.addEventListener('toggle',function(){if(d.open){root.querySelectorAll('details').forEach(function(other){if(other!==d)other.open=false;});var rect=sm.getBoundingClientRect();m.style.top=Math.min(rect.bottom+4,window.innerHeight-75)+'px';m.style.left=Math.max(8,Math.min(rect.left,window.innerWidth-236))+'px';}});inner.appendChild(d);});
    var account=document.createElement('a');account.href='/account.html';account.className='qh-school-link';account.textContent='Account';inner.appendChild(account);
    root.appendChild(inner);document.body.insertBefore(root,document.body.firstChild);
    document.addEventListener('click',function(e){if(!root.contains(e.target))root.querySelectorAll('details').forEach(function(d){d.open=false;});});
    document.addEventListener('keydown',function(e){if(e.key==='Escape')root.querySelectorAll('details').forEach(function(d){d.open=false;});});
  }


  function addWhatsAppFooter() {
    if (document.getElementById('qh-site-footer') || document.getElementById('ac-footer') || document.body.classList.contains('ac')) return;
    if (!document.getElementById('qh-site-footer-css')) {
      var st=document.createElement('style');st.id='qh-site-footer-css';
      st.textContent='#qh-site-footer{border-top:1px solid #d9cdb7;background:#f4ecd8;font:500 13px/1.7 Arial,sans-serif;color:#5a4612;margin-top:40px;padding:14px 16px;text-align:center}'+
        '#qh-site-footer a{color:#5a4612;text-decoration:none}'+
        '#qh-site-footer a:hover{text-decoration:underline}'+
        '@media print{#qh-site-footer{display:none!important}}';
      document.head.appendChild(st);
    }
    var f=document.createElement('footer');f.id='qh-site-footer';
    var a=document.createElement('a');a.className='qh-whatsapp-join';a.href=WHATSAPP_GROUP;a.target='_blank';a.rel='noopener';a.textContent='Join our WhatsApp group';
    f.appendChild(a);document.body.appendChild(f);
  }

  function init() {
    // Shared cinematic visual system: page-specific imagery and palette, with no changes
    // to verse content, search handlers, personal workspaces or scroll geometry.
    if (!document.getElementById('qh-cinematic-css')) {
      var cinemaCss=document.createElement('link');cinemaCss.id='qh-cinematic-css';
      cinemaCss.rel='stylesheet';cinemaCss.href='/qh-cinematic-theme.css?v=20261105-lab1';
      document.head.appendChild(cinemaCss);
    }
    if (!document.getElementById('qh-cinematic-js')) {
      var cinemaJs=document.createElement('script');cinemaJs.id='qh-cinematic-js';
      cinemaJs.src='/qh-cinematic-theme.js?v=20261105-lab1';
      document.body.appendChild(cinemaJs);
    }
    loadModal(); addSchoolNav(); addA11y(); addNav(); addWhatsAppFooter(); setTimeout(addClock, 400); setTimeout(addAccount, 400);
    // Desktop Quran reader: dedicate the right edge to the existing approved
    // advertising slot while leaving phone and tablet layouts unchanged.
    if (file() === 'index.html' && !document.getElementById('qh-desktop-reader-rail-js')) {
      var readerRail = document.createElement('script');
      readerRail.id = 'qh-desktop-reader-rail-js';
      readerRail.src = '/desktop-reader-rail.js?v=20261103';
      readerRail.defer = true;
      document.head.appendChild(readerRail);
    }
    // Legacy Research buttons and book pickers must share the private My Research
    // destination instead of continuing anonymous writes to ownerless tables.
    if (!document.getElementById('qh-research-bridge') && ['research-classic.html','sira.html','stories.html','madhhab.html','books.html'].includes(file())) {
      var bridge=document.createElement('script');bridge.id='qh-research-bridge';bridge.src='/research-workspace-bridge.js';document.body.appendChild(bridge);
    }
    if (['/course.html','/lesson.html','/student-dashboard.html','/instructor-dashboard.html','/academic-hub.html'].includes(location.pathname) && !document.getElementById('qh-learning-activity-script')) {
      var tracker=document.createElement('script');tracker.id='qh-learning-activity-script';tracker.type='module';tracker.src='/accounts/learning-activity.js';document.head.appendChild(tracker);
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
