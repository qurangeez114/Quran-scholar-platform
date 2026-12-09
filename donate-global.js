(function(){
  // The floating button opens the Support page, which explains what gifts pay for
  // and then hands off to PayPal. Visitors who read why are more likely to give.
  const SUPPORT_URL = '/support.html';
  const NO_FLOAT_PATHS = /^\/(support|thank-you)(\.html)?\/?$/;

  function addDonateButton(){
    if (document.getElementById('quranhikma-global-donate')) return;
    if (NO_FLOAT_PATHS.test(location.pathname)) return;

    // Donate lives in the bottom menu (site-chrome.js) at every width, so it never
    // floats over the page. Pages without that menu get a plain link at the end of
    // the page instead of a floating pill.
    if (document.querySelector('#bottom-nav .bnav-donate')) return;

    const a = document.createElement('a');
    a.id = 'quranhikma-global-donate';
    a.href = SUPPORT_URL;
    a.textContent = '💛 Support Quran Hikma';
    a.setAttribute('aria-label', 'Support Quran Hikma with a donation');
    a.style.cssText = [
      'display:block',
      'width:max-content',
      'max-width:calc(100% - 32px)',
      'margin:24px auto 32px',
      'background:#7d5f14',
      'color:#fff',
      'text-decoration:none',
      'font:700 14px -apple-system,BlinkMacSystemFont,Segoe UI,sans-serif',
      'padding:10px 18px',
      'border-radius:8px',
      'text-align:center'
    ].join(';');
    document.body.appendChild(a);
  }

  // Keep only one "Save to Research" control on each Quran verse card.
  // The first button is the verse action-row control; any later copy is redundant.
  function removeDuplicateResearchButtons(){
    document.querySelectorAll('.verse-card').forEach(function(card){
      const buttons = Array.from(card.querySelectorAll('button, a')).filter(function(el){
        return (el.textContent || '').replace(/\s+/g, ' ').trim().toLowerCase().includes('save to research');
      });
      buttons.slice(1).forEach(function(el){ el.remove(); });
    });
  }

  function init(){
    // Wait for site-chrome.js to build the bottom menu first.
    setTimeout(addDonateButton, 700);
    removeDuplicateResearchButtons();

    // Verse cards can be rendered/re-rendered dynamically after page load.
    const observer = new MutationObserver(function(){
      removeDuplicateResearchButtons();
    });
    observer.observe(document.body, { childList: true, subtree: true });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
