// Main reading-page script for index.html, kept in its own file so browsers can
// reuse it between visits (index.html itself is never cached). Loaded with a
// plain <script src> at the same place, so it still runs in the same order.
// deploy: 2
const SUPABASE_URL = 'https://ylosytbxpzxzwfzjpaej.supabase.co';
const SUPABASE_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inlsb3N5dGJ4cHp4endmempwYWVqIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzYxNDY1MjcsImV4cCI6MjA5MTcyMjUyN30.yqigL9ILlXkQ7zi37rX3AUs7vjQBobTKuV-KzkSsAAs';

// Arabic to Latin transliteration using character codes
function transliterateArabic(text) {
  if (!text) return '';
  const map = {};
  // Consonants
  map[0x0628]='b'; map[0x062A]='t'; map[0x062B]='th'; map[0x062C]='j';
  map[0x062D]='h'; map[0x062E]='kh'; map[0x062F]='d'; map[0x0630]='dh';
  map[0x0631]='r'; map[0x0632]='z'; map[0x0633]='s'; map[0x0634]='sh';
  map[0x0635]='s'; map[0x0636]='d'; map[0x0637]='t'; map[0x0638]='z';
  map[0x0639]="'"; map[0x063A]='gh'; map[0x0641]='f'; map[0x0642]='q';
  map[0x0643]='k'; map[0x0644]='l'; map[0x0645]='m'; map[0x0646]='n';
  map[0x0647]='h'; map[0x0648]='w'; map[0x064A]='y'; map[0x0649]='a';
  // Alef forms
  map[0x0627]='a'; map[0x0623]='a'; map[0x0625]='i'; map[0x0622]='aa';
  map[0x0621]="'"; map[0x0626]='y'; map[0x0624]='w';
  // Ta marbuta and other
  map[0x0629]='a'; map[0x0644]='l';
  // Vowel marks (harakat)
  map[0x064E]='a'; map[0x064F]='u'; map[0x0650]='i';
  map[0x0651]=''; map[0x0652]=''; map[0x0670]='a'; map[0x0653]='';
  map[0x064B]='an'; map[0x064C]='un'; map[0x064D]='in';
  map[0x0654]=''; map[0x0655]=''; map[0x0656]=''; map[0x0657]='';
  map[0x0658]=''; map[0x065C]='u'; map[0x065D]='u'; map[0x065E]='a';
  map[0x065F]='i'; map[0x0610]=''; map[0x0611]=''; map[0x0612]='';
  map[0x0613]=''; map[0x0614]=''; map[0x0615]=''; map[0x0616]='';
  map[0x0617]='a'; map[0x0618]='a'; map[0x0619]='u'; map[0x061A]='i';

  let result = '';
  for (let i = 0; i < text.length; i++) {
    const code = text.charCodeAt(i);
    if (map[code] !== undefined) {
      result += map[code];
    } else if (code === 32) {
      result += ' ';
    }
  }
  return result.replace(/ +/g, ' ').trim();
}

const HEADERS = {
  'apikey': SUPABASE_KEY,
  'Authorization': 'Bearer ' + SUPABASE_KEY
};

// Generate likely variants of a search term to handle morphology
// (Tigrinya/Amharic suffixes, Arabic prefixes/suffixes, etc.).
// Returns a deduped list of candidate substrings, sorted longest first
// so the most specific match wins.
function searchVariants(query) {
  const q = String(query || '').trim();
  if (!q) return [];
  const out = new Set([q]);

  // Detect script
  const isGeez = /[\u1200-\u137F]/.test(q);   // Tigrinya / Amharic
  const isArabic = /[\u0600-\u06FF]/.test(q);
  const isLatin = /^[\x00-\x7F]+$/.test(q);

  // ───── Ge'ez (Tigrinya / Amharic) ─────
  if (isGeez) {
    // Common suffixes/particles
    const suffixes = [
      'ኛን', 'ኛ', 'ኞች', 'ነት', 'ታት', 'ኦች', 'ዎች', 'ና', 'ን', 'ም',
      'ዊ', 'ዊት', 'ኒ', 'ሲ', 'ሎ', 'ና', 'ል', 'ላ', 'ሉ',
      'ት', 'ስ', 'ህ', 'ሃ', 'ኩ', 'ካ', 'ኪ', 'ኮ', 'ኒ'
    ];
    suffixes.forEach(s => {
      if (q.endsWith(s) && q.length - s.length >= 2) {
        out.add(q.slice(0, q.length - s.length));
      }
    });
    // Common prefixes
    const prefixes = ['ብ', 'በ', 'ከ', 'ለ', 'ን', 'እ', 'ኣ', 'ይ', 'ት', 'ም'];
    prefixes.forEach(p => {
      if (q.startsWith(p) && q.length - p.length >= 2) {
        out.add(q.slice(p.length));
      }
    });
    // Trailing punctuation often attached in databases
    out.add(q.replace(/[።፣፤፥፦፧፨\.,;:!?]+$/g, ''));
  }

  // ───── Arabic ─────
  if (isArabic) {
    // Strip diacritics (harakat)
    const noHarakat = q.replace(/[\u064B-\u0652\u0670\u06D6-\u06ED]/g, '');
    if (noHarakat && noHarakat !== q) out.add(noHarakat);
    // Strip definite article ال
    if (noHarakat.startsWith('ال') && noHarakat.length > 4) {
      out.add(noHarakat.slice(2));
    }
    // Strip common prefix particles ب و ف ل ك
    if (noHarakat.length > 3 && /^[وفبكل]/.test(noHarakat)) {
      out.add(noHarakat.slice(1));
    }
    // Strip pronominal suffixes ه ها هم هن ك ي نا كم كن
    [/ها$/, /هم$/, /هن$/, /كم$/, /كن$/, /نا$/, /ه$/, /ك$/, /ي$/, /ة$/].forEach(re => {
      if (re.test(noHarakat)) {
        const trimmed = noHarakat.replace(re, '');
        if (trimmed.length >= 2) out.add(trimmed);
      }
    });
  }

  // ───── Latin (English / transliteration) ─────
  if (isLatin) {
    const lower = q.toLowerCase();
    out.add(lower);
    // Plural / verb forms
    [/ies$/, /es$/, /s$/, /ed$/, /ing$/, /ly$/].forEach(re => {
      if (re.test(lower) && lower.length > 4) {
        out.add(lower.replace(re, ''));
      }
    });
  }

  // Sort longest-first; cap at 6 variants to keep API calls reasonable
  return Array.from(out)
    .filter(v => v && v.length >= 2)
    .sort((a, b) => b.length - a.length)
    .slice(0, 6);
}


// ═══════════════════════════════════════════════════════════
// RESEARCH DEPTH BADGE
// ═══════════════════════════════════════════════════════════
async function loadDepthBadge(sura, aya) {
  const badge = document.getElementById(`depth-badge-${aya}`);
  if (!badge || badge.dataset.loaded) return;
  badge.dataset.loaded = '1';
  try {
    const [xrefs, hadith, tafsirR, siraMap, lexR] = await Promise.all([
      sbFetch('cross_references',{select:'id',source_surah:`eq.${sura}`,source_ayah:`eq.${aya}`,limit:1}),
      sbFetch('hadith_connections',{select:'id',sura_id:`eq.${sura}`,aya_number:`eq.${aya}`,limit:1}),
      sbFetch('tafsir_entries',{select:'id',sura:`eq.${sura}`,aya:`eq.${aya}`,limit:1}),
      sbFetch('sira_verse_map',{select:'sira_id',sura:`eq.${sura}`,aya:`eq.${aya}`,limit:1}),
      sbFetch('word_analysis',{select:'id',sura_id:`eq.${sura}`,aya_number:`eq.${aya}`,limit:1})
    ]);
    const score = [xrefs.length,hadith.length,tafsirR.length,siraMap.length,lexR.length].filter(Boolean).length;
    if (score > 0) {
      const stars = '★'.repeat(score) + '☆'.repeat(5-score);
      badge.textContent = `${stars} Research Depth`;
      badge.style.display = 'inline-block';
      badge.dataset.detail = JSON.stringify({
        'Cross-Refs': xrefs.length > 0,
        'Hadith': hadith.length > 0,
        'Tafsir': tafsirR.length > 0,
        'Sīra': siraMap.length > 0,
        'Lexicon': lexR.length > 0
      });
    }
  } catch(e) {}
}

function showDepthDetail(aya) {
  const badge = document.getElementById(`depth-badge-${aya}`);
  if (!badge || !badge.dataset.detail) return;
  const d = JSON.parse(badge.dataset.detail);
  const lines = Object.entries(d).map(([k,v]) => `${v?'✅':'—'} ${k}`).join('\n');
  alert(`Research Depth for verse ${aya}:\n\n${lines}`);
}

// ═══════════════════════════════════════════════════════════
// PER-VERSE SIRA CONTEXT (shown in Asbāb tab)
// ═══════════════════════════════════════════════════════════
async function loadVerseSliraContext(sura, aya) {
  try {
    const maps = await sbFetch('sira_verse_map', {
      select: 'sira_id',
      sura: `eq.${sura}`,
      aya: `eq.${aya}`
    });
    if (!maps.length) return;
    const siraIds = [...new Set(maps.map(m => m.sira_id))];
    const events = await Promise.all(siraIds.slice(0,3).map(id =>
      sbFetch('sira_events', {
        select: 'id,title_en,title_ar,year_ce,period,location,story_en',
        id: `eq.${id}`
      }).then(r => r[0]).catch(() => null)
    ));
    const valid = events.filter(Boolean);
    if (!valid.length) return;

    const asbabPanel = document.getElementById(`tp-${aya}-asbab`);
    if (!asbabPanel) return;
    const siraHtml = `<div style="margin-bottom:14px;padding:12px;background:#F8F5EE;border:1px solid #E8C97B;border-radius:10px;">
      <div style="font-size:11px;font-weight:800;color:#7d5f14;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:8px;">🌙 Sīra Context</div>
      ${valid.map(e => `<div style="margin-bottom:10px;">
        <div style="font-weight:700;font-size:13px;color:#2A3F4E;">${escapeHtml(e.title_en||'')}</div>
        <div style="font-size:11px;color:#5f6f81;margin-bottom:4px;">${escapeHtml(e.period||'')} · ${escapeHtml(e.location||'')} · ${e.year_ce ? e.year_ce+' CE' : ''}</div>
        ${e.story_en ? `<div style="font-size:12px;color:#444;line-height:1.6;">${escapeHtml(e.story_en.slice(0,300))}${e.story_en.length>300?'…':''}</div>` : ''}
      </div>`).join('')}
    </div>`;

    // Prepend sira context to asbab panel
    if (!asbabPanel.querySelector('.sira-context-injected')) {
      const div = document.createElement('div');
      div.className = 'sira-context-injected';
      div.innerHTML = siraHtml;
      asbabPanel.insertBefore(div, asbabPanel.firstChild);
    }
  } catch(e) { console.warn('Sira context:', e); }
}

// ═══════════════════════════════════════════════════════════
// PER-VERSE QIRAAT VARIANTS (shown at top of Riwayat tab)
// ═══════════════════════════════════════════════════════════
async function loadVerseQiraat(sura, aya) {
  try {
    const variants = await sbFetch('qiraat_variants', {
      // Live schema: surah_number, ayah_number, variant_text, base_text, explanation, source, word_position.
      select: 'id,variant_text,base_text,explanation,source,word_position',
      surah_number: `eq.${sura}`,
      ayah_number: `eq.${aya}`
    });
    if (!variants.length) return;

    const riwayatPanel = document.getElementById(`tp-${aya}-riwayat`);
    if (!riwayatPanel || riwayatPanel.querySelector('.qiraat-injected')) return;

    const qHtml = `<div class="qiraat-injected" style="margin-bottom:14px;padding:12px;background:#F0F7F0;border:1px solid #7A9A7A;border-radius:10px;">
      <div style="font-size:11px;font-weight:800;color:#2E7D32;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:8px;">📖 Qirāʾāt Variants (${variants.length})</div>
      ${variants.map(v => `<div style="margin-bottom:10px;padding:8px;background:#fff;border-radius:8px;border:1px solid #B0CDB0;">
        <div style="font-family:'Amiri',serif;font-size:18px;direction:rtl;text-align:right;margin-bottom:4px;">${escapeHtml(v.variant_text||'')}</div>
        ${v.base_text ? `<div style="font-size:12px;color:#2E7D32;font-weight:600;">Ḥafṣ reading: <span style="font-family:'Amiri',serif;font-size:15px;">${escapeHtml(v.base_text)}</span></div>` : ''}
        ${v.explanation ? `<div style="font-size:12px;color:#444;">${escapeHtml(v.explanation)}</div>` : ''}
        ${v.source ? `<div style="font-size:11px;color:#6b6b6b;">Source: ${escapeHtml(v.source)}</div>` : ''}
      </div>`).join('')}
    </div>`;

    riwayatPanel.insertAdjacentHTML('afterbegin', qHtml);
  } catch(e) { console.warn('Qiraat:', e); }
}

// ─── loadAIAnalysis (theme-based join) ────────────────────────────
async function loadAIAnalysis(sura, aya) {
  const panel = document.getElementById('tp-' + aya + '-ai');
  if (!panel) return;
  try {
    const themeRows = await sbFetch('thematic_cross_references_v2', {
      select: 'theme', sura: 'eq.' + sura, aya: 'eq.' + aya
    });
    const themes = [...new Set(themeRows.map(r => r.theme))];
    if (!themes.length) return;
    const analyses = await Promise.all(themes.slice(0,5).map(t =>
      sbFetch('ai_analysis', { select: '*', theme: 'eq.' + t, sura: 'eq.0' })
    ));
    const rows = analyses.flat();
    if (!rows.length) return;
    const seen = new Set();
    const unique = rows.filter(r => {
      if (seen.has(r.analysis_title)) return false;
      seen.add(r.analysis_title); return true;
    });
    const existingContent = panel.innerHTML;
    let html = '<div style="margin-bottom:16px;">';
    html += '<div style="font-size:11px;font-weight:800;color:#5A3A10;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:10px;padding:8px 14px;background:#FDF5DE;border-radius:8px;">📊 Thematic Analysis (' + unique.length + ' theme' + (unique.length>1?'s':'') + ')</div>';
    unique.forEach(function(r) {
      html += '<div style="background:#fff;border:1px solid #E8E4DC;border-radius:10px;margin-bottom:10px;overflow:hidden;">';
      html += '<div style="padding:10px 14px;border-bottom:1px solid #F0EAD8;">';
      if (r.theme) html += '<div style="font-size:10px;font-weight:700;color:#7d5f14;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:4px;">🗂 ' + escapeHtml(r.theme) + '</div>';
      html += '<div style="font-size:13px;font-weight:800;color:#1a1a1a;">' + escapeHtml(r.analysis_title||'') + '</div>';
      html += '</div>';
      html += '<div style="padding:10px 14px;font-size:12px;color:#333;line-height:1.75;">' + escapeHtml(r.analysis_body||'') + '</div>';
      if (r.critical_note) html += '<div style="margin:0 14px 8px;padding:8px 12px;background:#FFF0F0;border-left:3px solid #C0392B;border-radius:0 6px 6px 0;font-size:12px;color:#C0392B;line-height:1.6;"><b>⚡ Critical Note:</b> ' + escapeHtml(r.critical_note) + '</div>';
      if (r.contradiction_note) html += '<div style="margin:0 14px 8px;padding:8px 12px;background:#FFF8DC;border-left:3px solid #886a1f;border-radius:0 6px 6px 0;font-size:12px;color:#8B6914;line-height:1.6;"><b>⚠️ Tension:</b> ' + escapeHtml(r.contradiction_note) + '</div>';
      if (r.apologetic_note) html += '<div style="margin:0 14px 10px;padding:8px 12px;background:#F0FFF4;border-left:3px solid #2E7D32;border-radius:0 6px 6px 0;font-size:12px;color:#2E7D32;line-height:1.6;"><b>🛡 Traditional Response:</b> ' + escapeHtml(r.apologetic_note) + '</div>';
      html += '</div>';
    });
    html += '</div><div style="border-top:2px solid #E8E4DC;padding-top:10px;margin-bottom:6px;font-size:11px;font-weight:700;color:#5f6f81;text-transform:uppercase;letter-spacing:0.5px;">🤖 AI Research Tools</div>';
    panel.innerHTML = html + existingContent;
  } catch(e) { console.warn('loadAIAnalysis:', e); }
}

let wordStudySura = null;
let wordStudyAya = null;

function closeWordStudy() {
  window._wsCurrentData = null;
  const overlay = document.getElementById('word-study-overlay');
  if (!overlay) return;
  overlay.classList.remove('ws-open');
  setTimeout(() => { overlay.style.display = 'none'; }, 300);
  document.querySelectorAll('.ws-highlighted').forEach(el => {
    el.classList.remove('ws-highlighted');
    el.style.background = '';
    el.style.borderRadius = '';
    el.style.outline = '';
  });
}

async function openWordStudy(word, sura, aya, position) {
  wordStudySura = sura;
  wordStudyAya = aya;
  const overlay = document.getElementById('word-study-overlay');
  const wsWord = document.getElementById('ws-word');
  const wsContent = document.getElementById('ws-content');
  if (!overlay) return;

  wsWord.textContent = word;
  wsWord.dataset.pos = Number.isInteger(Number(position)) && Number(position) > 0 ? String(position) : '';
  // Set transliteration from quran_words.json if available
  const wsTranslit = document.getElementById('ws-translit');
  if (wsTranslit) {
    wsTranslit.textContent = '';
    const verseKey = sura + ':' + aya;
    if (QURAN_WORDS_READY && QURAN_WORDS && QURAN_WORDS[verseKey]) {
      const qwords = QURAN_WORDS[verseKey];
      // Find matching word by Arabic text
      const match = qwords.find(function(w) { return w.a === word; });
      if (match && match.t) wsTranslit.textContent = match.t;
    }
  }
  wsContent.innerHTML = '<div style="text-align:center;padding:20px;"><span class="spinner"></span></div>';
  overlay.style.display = 'flex';
  requestAnimationFrame(() => { requestAnimationFrame(() => overlay.classList.add('ws-open')); });

  try {
    const res = await fetch(`${SUPABASE_URL}/rest/v1/rpc/get_word_analysis`, {
      method: 'POST',
      headers: { ...HEADERS, 'Content-Type': 'application/json' },
      body: JSON.stringify({ p_sura: sura, p_aya: aya, p_word: word })
    });
    const rows = res.ok ? await res.json() : [];
    const d = rows && rows.length > 0 ? rows[0] : null;

    if (!d) {
      window._wsCurrentData = null;
      wsContent.innerHTML = `<div style="color:#595959;font-style:italic;">No analysis recorded for this word yet.</div>`;
      return;
    }
    // Store for wsReadMeaning to use
    window._wsCurrentData = d;

    // Load root occurrences
    let rootHtml = '';
    if (d.root_word) {
      const rRes = await fetch(`${SUPABASE_URL}/rest/v1/rpc/get_root_occurrences`, {
        method: 'POST',
        headers: { ...HEADERS, 'Content-Type': 'application/json' },
        body: JSON.stringify({ p_root: d.root_word })
      });
      const rRows = rRes.ok ? await rRes.json() : [];
      if (rRows && rRows.length > 0) {
        rootHtml = `
          <div style="margin-top:4px;padding:12px;background:#FDF8EC;border:1px solid #E0C880;border-radius:8px;">
            <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;">
              <div style="font-size:10px;font-weight:700;color:#7A5C10;text-transform:uppercase;letter-spacing:.1em;">Quran Occurrences</div>
              <span style="font-size:12px;font-weight:700;color:#7A5C10;background:#FDF0D0;border:1px solid #C8A84C;padding:2px 8px;border-radius:10px;">${rRows.length} verses</span>
            </div>
            <div style="display:flex;flex-wrap:wrap;gap:5px;">
              ${rRows.slice(0,12).map(r => `<span onclick="navToVerse(${r.sura_id},${r.aya_number});closeWordStudy()" style="font-size:11px;background:#fff;border:1px solid #C8A84C;color:#7A5C10;padding:3px 9px;border-radius:10px;cursor:pointer;font-family:'IBM Plex Mono',monospace;">${r.sura_id}:${r.aya_number}</span>`).join('')}
              ${rRows.length > 12 ? `<button onclick="this.previousElementSibling && (this.previousElementSibling.style.display='flex');this.style.display='none'" style="font-size:11px;background:#C8A84C;border:none;color:#fff;padding:3px 9px;border-radius:10px;cursor:pointer;">+${rRows.length-12} more →</button>` : ''}
            </div>
          </div>`;
      }
    }

    wsContent.innerHTML = `
      ${d.root_word ? `<div style="margin-bottom:10px;"><span style="font-size:11px;color:#595959;">Root: </span><span style="font-family:'Amiri',serif;font-size:18px;color:#846e32;direction:rtl;">${d.root_word}</span></div>` : ''}
      ${d.part_of_speech ? `<div style="margin-bottom:6px;"><span style="font-size:11px;color:#595959;">Part of Speech: </span><span style="font-size:12px;color:#ccc;">${d.part_of_speech}</span></div>` : ''}
      ${d.original_meaning ? `
        <div style="margin-bottom:8px;padding:8px 10px;background:#FDF8EC;border-left:3px solid #C8A84C;border-radius:0 4px 4px 0;">
          <div style="font-size:10px;color:#595959;margin-bottom:2px;">Original Meaning</div>
          <div style="font-size:13px;color:#2A1A0A;line-height:1.6;">${d.original_meaning}</div>
        </div>` : ''}
      ${d.modern_meaning ? `
        <div style="margin-bottom:8px;padding:8px 10px;background:#EEF5FA;border-left:3px solid #6A9FC9;border-radius:0 4px 4px 0;">
          <div style="font-size:10px;color:#595959;margin-bottom:2px;">Modern Meaning</div>
          <div style="font-size:13px;color:#1A2A3A;line-height:1.6;">${d.modern_meaning}</div>
        </div>` : ''}
      ${d.meaning_evolution ? `
        <div style="margin-bottom:8px;padding:8px 10px;background:#F5EEF8;border-left:3px solid #8A6AB8;border-radius:0 4px 4px 0;">
          <div style="font-size:10px;color:#595959;margin-bottom:2px;">Meaning Evolution</div>
          <div style="font-size:12px;color:#2A1A3A;line-height:1.6;">${d.meaning_evolution}</div>
        </div>` : ''}
      ${d.scholarly_explanation ? `
        <div style="margin-bottom:8px;">
          <div style="font-size:10px;color:#595959;margin-bottom:3px;">Scholarly Notes</div>
          <div style="font-size:12px;color:#333;line-height:1.65;">${d.scholarly_explanation}</div>
        </div>` : ''}
      ${d.lexicon_sources ? `<div style="font-size:11px;color:#595959;margin-top:6px;border-top:1px solid #E8D8B8;padding-top:6px;">Sources: ${d.lexicon_sources}</div>` : ''}
      ${rootHtml}`;
  } catch(e) {
    wsContent.innerHTML = `<div style="color:#c97a7a;font-size:13px;">Error: ${e.message}</div>`;
  }
}

// Make Arabic words in verse cards tappable
function makeWordsTappable(container, sura, aya) {
  const arabicDivs = container.querySelectorAll('.lang-arabic [lang="ar"], .arabic-text, .aya-arabic, .word-arabic');
  arabicDivs.forEach(div => {
    if (div.dataset.wordTap) return;
    div.dataset.wordTap = '1';
    // Wrap individual words
    const text = div.textContent;
    const words = text.split(/\s+/).filter(w => w.trim());
    if (words.length > 1) {
      div.innerHTML = words.map(w =>
        `<span onclick="openWordStudy('${w.replace(/'/g,"\'")}',${sura},${aya})" style="cursor:pointer;border-radius:3px;transition:background .15s;display:inline;" onmouseover="this.style.background='rgba(201,168,76,0.15)'" onmouseout="this.style.background=''">${w}</span>`
      ).join(' ');
    } else {
      div.style.cursor = 'pointer';
      div.onclick = () => openWordStudy(text.trim(), sura, aya);
    }
  });
}


var QURAN_WORDS = null;        // full dataset once loaded
var QURAN_WORDS_LOADING = false;
var QURAN_WORDS_READY = false;
var QURAN_WORDS_CALLBACKS = [];

async function ensureQuranWords() {
  if (QURAN_WORDS_READY) return QURAN_WORDS;
  if (QURAN_WORDS_LOADING) {
    return new Promise(function(resolve) {
      QURAN_WORDS_CALLBACKS.push(resolve);
    });
  }
  QURAN_WORDS_LOADING = true;
  try {
    const resp = await fetch('/quran_words.json');
    QURAN_WORDS = await resp.json();
    QURAN_WORDS_READY = true;
    QURAN_WORDS_CALLBACKS.forEach(function(cb) { cb(QURAN_WORDS); });
    QURAN_WORDS_CALLBACKS = [];
    console.log('quran_words.json loaded:', Object.keys(QURAN_WORDS).length, 'verses');
  } catch(e) {
    console.warn('quran_words.json load failed:', e);
    QURAN_WORDS = {};
    QURAN_WORDS_READY = true;
  }
  return QURAN_WORDS;
}

function wbwTap(el) {
  var word = el.dataset.word || el.querySelector('.wbw-arabic').textContent || '';
  var sura = parseInt(el.dataset.sura || 0);
  var aya  = parseInt(el.dataset.aya || 0);
  // Mark active card for audio position lookup
  document.querySelectorAll('.wbw-word').forEach(function(s) { s.classList.remove('ws-active'); });
  el.classList.add('ws-active');
  if (word && sura && aya) openWordStudy(word, sura, aya, Number(el.dataset.pos));
}

function toggleWordByWord(sura, aya, btn) {
  const div = document.getElementById(`arabic-${sura}-${aya}`);
  if (!div) return;
  const raw = div.dataset.rawArabic || div.textContent || '';
  const isOn = div.dataset.wbw === 'on';
  if (isOn) {
    div.dataset.wbw = 'off';
    div.classList.remove('wbw-grid', 'study');
    div.textContent = raw;
    if (btn) {
      btn.classList.remove('active');
      btn.textContent = '🔤 Words';
    }
    return;
  }
  // Pause signs are not spoken words and must not consume audio positions.
  const isSpokenQuranWord = value => /[\u0621-\u063A\u0641-\u064A\u066E-\u066F\u0671-\u06D3\u06FA-\u06FC]/.test(String(value || ''));
  const words = raw.split(/\s+/).filter(Boolean);
  div.dataset.wbw = 'on';
  div.classList.add('wbw-grid', 'study');

  // Use quran_words.json for word-level transliteration + meaning
  var verseKey = Number(sura) + ':' + Number(aya);
  var qwords = (QURAN_WORDS_READY && QURAN_WORDS && QURAN_WORDS[verseKey]) ? QURAN_WORDS[verseKey] : null;

  if (qwords && qwords.length) {
    var speechPos = 0;
    div.innerHTML = qwords.map(function(w) {
      const arabic = w.a || '';
      if (!isSpokenQuranWord(arabic)) {
        return '<span class="wbw-pause-mark" aria-hidden="true">' + escapeHtml(arabic) + '</span>';
      }
      const pos = ++speechPos;
      const tSpan = w.t ? '<span class="wbw-translit">' + escapeHtml(w.t) + '</span>' : '';
      const eSpan = w.e ? '<span class="wbw-english">' + escapeHtml(w.e) + '</span>' : '<span class="wbw-english"></span>';
      return '<span class="wbw-word" data-pos="' + pos + '" data-aya="' + Number(aya) + '" data-word="' + escapeHtml(arabic) + '" data-sura="' + Number(sura) + '" onclick="event.stopPropagation();wbwTap(this)">'
        + '<span class="wbw-arabic">' + escapeHtml(arabic) + '</span>'
        + tSpan + eSpan
        + '</span>';
    }).join('');
  } else {
    // Fallback source: retain standalone waqf signs as non-clickable punctuation.
    var speechPos = 0;
    div.innerHTML = words.map(function(w) {
      if (!isSpokenQuranWord(w)) {
        return '<span class="wbw-pause-mark" aria-hidden="true">' + escapeHtml(w) + '</span>';
      }
      const pos = ++speechPos;
      return '<span class="wbw-word" data-pos="' + pos + '" data-word="' + escapeHtml(w) + '" data-sura="' + Number(sura) + '" data-aya="' + Number(aya) + '" onclick="event.stopPropagation();wbwTap(this)">'
        + '<span class="wbw-arabic">' + escapeHtml(w) + '</span>'
        + '<span class="wbw-translit" style="font-size:9px;color:#7d5f14;text-align:center;display:block;"></span>'
        + '<span class="wbw-english" style="font-size:10px;color:#555;text-align:center;display:block;"></span>'
        + '</span>';
    }).join('');
    // Load meanings from word_analysis
    (async function() {
      try {
        var wRows = await sbFetch('word_analysis', {
          select: 'word_position,original_meaning,root_word',
          sura_id: 'eq.' + Number(sura), aya_number: 'eq.' + Number(aya), order: 'word_position'
        });
        var labels = {};
        wRows.forEach(function(r) {
          var m = (r.original_meaning||'').split(/[,;.(]/)[0].trim().split(' ').slice(0,3).join(' ');
          if (!labels[r.word_position] || m.length < labels[r.word_position].length) labels[r.word_position] = m;
        });
        div.querySelectorAll('.wbw-word').forEach(function(span) {
          var p = parseInt(span.dataset.pos);
          var el = span.querySelector('.wbw-english');
          if (el && labels[p]) el.textContent = labels[p];
        });
      } catch(e) {}
    })();
  }

  // Load quran_words.json in background if not ready
  if (!QURAN_WORDS_READY) {
    ensureQuranWords().then(function() {
      // Refresh if still showing this verse
      if (div.dataset.wbw === 'on') {
        var curKey = Number(sura) + ':' + Number(aya);
        if (QURAN_WORDS && QURAN_WORDS[curKey]) {
          var qw = QURAN_WORDS[curKey].filter(function(w) { return isSpokenQuranWord(w.a); });
          div.querySelectorAll('.wbw-word').forEach(function(span) {
            var w = qw[Number(span.dataset.pos) - 1];
            if (!w) return;
            var tEl = span.querySelector('.wbw-translit');
            var eEl = span.querySelector('.wbw-english');
            if (tEl) tEl.textContent = w.t || '';
            if (eEl) eEl.textContent = w.e || '';
          });
        }
      }
    }).catch(function(){});
  }
  if (btn) {
    btn.classList.add('active');
    btn.textContent = '↩ Normal';
  }
}

// ============================================================
// RESEARCH DEPTH BADGE
// ============================================================
// ─── loadCrossReferences ────────────────────────────────────────────
// Cross-ref 📱 -> the shared social card in social-card.js, carrying the
// theme's verse list so its arrows walk the theme, not the surah.
// index.html's own inline modal is no longer used for cross-references.
function qhXrefCard(listId, verseIdx) {
  var list = (window._xrefLists || [])[listId];
  if (!list || !list[verseIdx]) return;
  var parts = String(list[verseIdx]).split(':');
  openSocialCard(Number(parts[0]), Number(parts[1]), list, verseIdx);
}

// ── Cross-reference relevance ranking ────────────────────────────────
// thematic_cross_references_v2 was bulk-generated: every verse in a theme
// was linked to every other verse in it, with a constant "Thematic
// cross-reference" reason. Some verses carry 500+ links, which buries the
// ones that matter. These helpers rank links by shared Arabic word-stems
// between the source verse and each target, so the strongest surface first.
// Nothing is deleted — the full list stays one tap away.

var QH_XREF_SHOW = 10;      // how many chips to show unranked-collapsed
var QH_XREF_MAX_SCORE = 140; // cap candidates scored, to bound the fetch
var _qhAyaCache = {};

// Arabic particles/pronouns that co-occur everywhere and carry no signal.
var QH_STOP = {'من':1,'في':1,'على':1,'الي':1,'عن':1,'ما':1,'لا':1,'ان':1,'الا':1,'ثم':1,'قد':1,'كل':1,'هم':1,'هو':1,'هي':1,'ذلك':1,'الذي':1,'الذين':1,'التي':1,'كان':1,'لم':1,'لن':1,'او':1,'بل':1,'يا':1,'اذا':1,'عند':1,'بين':1,'بعد':1,'قبل':1,'غير':1,'كما':1,'حتي':1,'هذا':1,'هذه':1,'شيء':1};

// Quranic text carries harakat, dagger alef, alef wasla and recitation
// marks. These sit OUTSIDE the \u0621-\u064A letter block, so they must be
// removed BEFORE splitting into words - otherwise every word fragments at
// each diacritic and nothing matches.
var QH_MARKS = /[\u064B-\u065F\u0670\u0640\u06D6-\u06ED]/g;

function qhNorm(t) {
  t = String(t || '').replace(QH_MARKS, '');
  return t.replace(/[\u0623\u0625\u0622\u0671\u0672\u0673]/g, '\u0627')
          .replace(/\u0649/g, '\u064A').replace(/\u0629/g, '\u0647')
          .replace(/\u0624/g, '\u0648').replace(/\u0626/g, '\u064A')
          .replace(/\u0621/g, '');
}

// Drop the definite article and common affixes to approximate a root.
function qhStem(w) {
  w = w.replace(/^(وال|فال|بال|كال|ال)/, '').replace(/^[وفبكل]/, '');
  w = w.replace(/(هما|كما|هن|هم|كم|ها|نا|ه)$/, '');
  return w.replace(/(ون|ين|ات|ان|وا|ي)$/, '');
}

function qhTokens(txt) {
  var out = [], seen = {};
  var parts = qhNorm(txt).split(/[^\u0621-\u064A]+/);
  for (var i = 0; i < parts.length; i++) {
    var raw = parts[i];
    if (!raw || QH_STOP[raw]) continue;
    var st = qhStem(raw);
    if (st.length < 3 || QH_STOP[st] || seen[st]) continue;
    seen[st] = 1; out.push(st);
  }
  return out;
}

// Jaccard-style overlap, slightly favouring rarer (longer) stems.
function qhScore(aTok, bTok) {
  if (!aTok.length || !bTok.length) return 0;
  var set = {}, i, hit = 0, weight = 0;
  for (i = 0; i < bTok.length; i++) set[bTok[i]] = 1;
  for (i = 0; i < aTok.length; i++) {
    if (set[aTok[i]]) { hit++; weight += Math.min(aTok[i].length, 6); }
  }
  if (!hit) return 0;
  return weight / Math.sqrt(aTok.length * bTok.length);
}

// Fetch Arabic for a set of "sura:aya" keys, one request per sura.
async function qhFetchAyas(keys) {
  var bySura = {}, k, p;
  for (var i = 0; i < keys.length; i++) {
    if (_qhAyaCache[keys[i]] !== undefined) continue;
    p = keys[i].split(':');
    (bySura[p[0]] = bySura[p[0]] || []).push(p[1]);
  }
  var suras = Object.keys(bySura);
  await Promise.all(suras.map(async function (s) {
    try {
      var url = SUPABASE_URL + '/rest/v1/ayas?select=sura_id,aya_number,arabic&sura_id=eq.'
              + s + '&aya_number=in.(' + bySura[s].join(',') + ')';
      var res = await fetch(url, { headers: { apikey: SUPABASE_KEY, Authorization: 'Bearer ' + SUPABASE_KEY } });
      var rows = await res.json();
      if (Array.isArray(rows)) rows.forEach(function (r) {
        _qhAyaCache[r.sura_id + ':' + r.aya_number] = r.arabic || '';
      });
    } catch (e) { /* leave uncached; scoring falls back to original order */ }
  }));
}

// Rank a theme's verse list against the source verse. Returns the same
// objects, most-relevant first. On any failure returns the input untouched.
async function qhRankVerses(srcSura, srcAya, verses) {
  try {
    if (!verses || verses.length < 3) return verses;
    var cand = verses.slice(0, QH_XREF_MAX_SCORE);
    var keys = [srcSura + ':' + srcAya];
    cand.forEach(function (v) { keys.push(v.related_sura + ':' + v.related_aya); });
    await qhFetchAyas(keys);
    var srcTok = qhTokens(_qhAyaCache[srcSura + ':' + srcAya]);
    if (!srcTok.length) return verses;
    var scored = cand.map(function (v, i) {
      var t = qhTokens(_qhAyaCache[v.related_sura + ':' + v.related_aya]);
      return { v: v, s: qhScore(srcTok, t), i: i };
    });
    scored.sort(function (a, b) { return (b.s - a.s) || (a.i - b.i); });
    var out = scored.map(function (x) { x.v._score = x.s; return x.v; });
    return out.concat(verses.slice(QH_XREF_MAX_SCORE));
  } catch (e) { return verses; }
}

// Toggle a theme's collapsed chip overflow.
function qhXrefHeadToggle(id) {
  const el = document.getElementById(id);
  if (el) el.style.display = el.style.display === 'none' ? 'flex' : 'none';
}
function qhXrefToggle(id, btn) {
  var wrap = document.getElementById(id);
  if (!wrap) return;
  var open = wrap.getAttribute('data-open') === '1';
  wrap.querySelectorAll('[data-overflow="1"]').forEach(function (el) {
    el.style.display = open ? 'none' : 'inline-flex';
  });
  wrap.setAttribute('data-open', open ? '0' : '1');
  btn.textContent = open ? btn.getAttribute('data-more') : 'Show fewer';
}


const QH_XREF_PRES_KEYS={en:'english',ti:'tigrinya',am:'amharic',om:'oromo',so:'somali',de:'german',ur:'urdu',bn:'bengali',ms:'malay',es:'spanish',zh:'chinese',sw:'swahili',ha:'hausa',sv:'swedish',no:'norwegian'};
const QH_XREF_LANGS={
 ar:['Arabic','arabic'],ti:['Tigrinya','tigrinya'],en:['English','english'],am:['Amharic','amharic'],
 om:['Oromo','oromo'],so:['Somali','somali'],de:['German','german'],ur:['Urdu','urdu'],
 bn:['Bengali','bn'],ms:['Malay','ms'],es:['Spanish','es'],zh:['Chinese','zh'],
 sw:['Swahili','sw'],ha:['Hausa','ha'],sv:['Swedish','sv'],no:['Norwegian','no']
};
function qhAddXrefFlowControl(panel,sourceRef){
 if(!panel || panel.querySelector('.qh-xref-flow-tools'))return;
 const refs=[...new Set([...panel.querySelectorAll('.xref-chip-btn')].map(x=>x.textContent.trim()).filter(x=>/^\d+:\d+$/.test(x)))];
 if(!refs.length)return;
 const tools=document.createElement('div');tools.className='qh-xref-flow-tools';
 const label=document.createElement('label');label.textContent='Read cross-references in one language: ';
 const select=document.createElement('select');select.setAttribute('aria-label','Cross-reference reading language');
 for(const [code,item] of Object.entries(QH_XREF_LANGS))select.add(new Option(item[0],code));
 select.value='ti';
 const button=document.createElement('button');button.type='button';button.textContent='Read as flowing text';
 const output=document.createElement('div');output.className='qh-xref-flow-text';output.hidden=true;
 const message=document.createElement('p');message.className='qh-xref-flow-note';message.textContent='References are shown once each in the order listed above. Each number opens its original verse.';
 const addBtn=document.createElement('button');addBtn.type='button';addBtn.className='qh-xref-flow-add';addBtn.hidden=true;addBtn.setAttribute('data-add-presentation','');
 let shown=null;
 tools.append(label,select,button,addBtn,message);panel.prepend(tools);tools.after(output);
 // Adds every verse shown in the flowing text to the presentation, one slide per
 // verse, in the reading language. The presentation page loads the other
 // languages for these slides, so the deck can switch language later.
 addBtn.addEventListener('click',()=>{
   if(!shown)return;
   const key=QH_XREF_PRES_KEYS[shown.code]||'';
   let basket=[];try{basket=JSON.parse(localStorage.getItem('presentationBasket')||'[]');if(!Array.isArray(basket))basket=[];}catch(e){}
   const have=new Set(basket.filter(x=>x&&x.type==='quran').map(x=>x.reference));
   let added=0;
   shown.refs.forEach((ref,i)=>{
     const reference='Quran '+ref;if(have.has(reference))return;
     const value=String(shown.results.get(ref)||'').trim(),parts=ref.split(':');
     const tr={};if(key&&value)tr[key]=value;
     basket.push({type:'quran',id:'xref_'+parts[0]+'_'+parts[1]+'_'+Date.now().toString(36)+i,title:reference,
       slideTitle:reference+(sourceRef?' · cross-reference of '+sourceRef:''),reference,
       text:key==='english'?value:'',arabic:shown.code==='ar'?value:'',translations:tr,
       speakerNotes:sourceRef?'Cross-reference of Quran '+sourceRef+'.':'',
       sourceUrl:'index.html?sura='+parts[0]+'&aya='+parts[1],createdAt:new Date().toISOString()});
     have.add(reference);added++;
   });
   try{
     localStorage.setItem('presentationBasket',JSON.stringify(basket));
     // Open the deck in the language these verses were read in.
     localStorage.setItem('qsOutputLang',shown.code==='ar'?'arabic_only':(key||'english'));
     // Decks can show several languages; put the reading language first, keeping the others (at most 4).
     var langs=null;try{langs=JSON.parse(localStorage.getItem('qsOutputLangs')||'null')}catch(e){}
     if(Array.isArray(langs)){
       if(shown.code==='ar')localStorage.setItem('qsShowArabic','1');
       else{var k=key||'english';langs=[k].concat(langs.filter(function(x){return x!==k})).slice(0,4);}
       localStorage.setItem('qsOutputLangs',JSON.stringify(langs));
     }
   }catch(e){alert('Could not save these verses to the presentation on this device.');return;}
   const name=QH_XREF_LANGS[shown.code][0];
   const msg=added?'✓ '+added+' verse'+(added===1?'':'s')+' added to presentation in '+name:'These verses are already in your presentation';
   if(typeof showToastMsg==='function')showToastMsg(msg);
   addBtn.textContent=added?'✓ Added to presentation':'✓ Already in presentation';
 });
 button.addEventListener('click',async()=>{
   if(!output.hidden){output.hidden=true;addBtn.hidden=true;button.textContent='Read as flowing text';return;}
   button.disabled=true;button.textContent='Loading verses…';output.hidden=false;output.replaceChildren();
   try{
    const code=select.value,field=QH_XREF_LANGS[code][1],results=new Map();
    for(let i=0;i<refs.length;i+=35){
      const batch=refs.slice(i,i+35);
      if(['bn','ms','es','zh','sw','ha','sv','no'].includes(field)){
        const rows=await sbFetch('verse_translations',{select:'verse_key,text',lang:'eq.'+field,verse_key:'in.('+batch.map(x=>'"'+x+'"').join(',')+')',limit:50});
        rows.forEach(v=>results.set(v.verse_key,v.text||''));
      }else{
        const rows=await sbFetch('ayas',{select:'sura_id,aya_number,'+field,
          or:'('+batch.map(x=>{const parts=x.split(':');return 'and(sura_id.eq.'+parts[0]+',aya_number.eq.'+parts[1]+')';}).join(',')+')',limit:50});
        rows.forEach(v=>results.set(v.sura_id+':'+v.aya_number,v[field]||''));
      }
    }
    let missing=0;
    for(const ref of refs){
      const line=document.createElement('div');line.className='qh-xref-flow-line';
      const link=document.createElement('a');link.className='qh-xref-flow-ref';link.href='index.html?sura='+ref.split(':')[0]+'&aya='+ref.split(':')[1];link.textContent=ref;
      const text=document.createElement('span');const value=String(results.get(ref)||'').trim();
      if(!value)missing++;
      if(code==='ar'&&value){
        text.classList.add('qh-xref-arabic');
        text.lang='ar';text.dir='rtl';
        // Keep Arabic words as real text for selection and copying, while
        // reusing Quran Hikma's existing non-destructive harakat overlay.
        for(const word of value.split(/(\\s+)/)){
          if(!word)continue;
          if(/^\\s+$/.test(word)){text.append(document.createTextNode(word));continue;}
          const part=document.createElement('span');part.className='qh-tappable-word qh-xref-ar-word';
          part.textContent=word;text.append(part);
        }
      }else{text.textContent=value||'Translation not available for this verse.';}
      line.append(link,text);output.append(line);
    }
    if(missing){const note=document.createElement('p');note.className='qh-xref-flow-note';note.textContent=missing+' of '+refs.length+' verses do not have stored translations in this language.';output.prepend(note);}
    button.textContent='Hide flowing text';
    shown={code,refs:refs.slice(),results};addBtn.hidden=false;addBtn.textContent='Add these '+refs.length+' verses to presentation';
   }catch(err){output.textContent='Unable to retrieve the selected translation: '+err.message;button.textContent='Retry flowing text';output.hidden=false;}
   finally{button.disabled=false;}
 });
}

// Paginate thematic links when a verse exceeds the default 1,000-row API cap.
async function qhFetchAllThematicXrefs(sura, aya) {
  const all = [], pageSize = 1000;
  for (let offset = 0; offset < 4000; offset += pageSize) {
    const page = await sbFetch('thematic_cross_references_v2', {
      select: 'theme,related_sura,related_aya,reason,category',
      sura: 'eq.' + sura, aya: 'eq.' + aya,
      order: 'theme.asc,related_sura.asc,related_aya.asc',
      limit: pageSize, offset
    });
    if (!Array.isArray(page)) throw new Error('Invalid cross-reference response');
    all.push(...page);
    if (page.length < pageSize) return all;
  }
  throw new Error('Cross-reference result exceeds supported page limit');
}

async function loadCrossReferences(sura, aya) {
  const panel = document.getElementById('tp-' + aya + '-xrefs');
  const tab   = document.getElementById('xref-tab-' + aya);
  if (!panel) return;

  panel.innerHTML = '<div style="padding:20px;font-size:13px;color:#595959;"><span class="spinner"></span> Loading cross-references...</div>';

  try {
    const [v2Result, directResult] = await Promise.allSettled([
      qhFetchAllThematicXrefs(sura, aya),
      sbFetch('cross_references', {
        select: 'ref_surah,ref_ayah_start,ref_ayah_end',
        source_surah: 'eq.' + sura, source_ayah: 'eq.' + aya
      })
    ]);
    if (v2Result.status === 'rejected' && directResult.status === 'rejected')
      throw new Error('Both cross-reference sources were unavailable');
    let rows = v2Result.status === 'fulfilled' ? v2Result.value : [];
    const direct = directResult.status === 'fulfilled' ? directResult.value : [];
    if (v2Result.status === 'rejected') console.warn('Thematic lookup unavailable', v2Result.reason);
    if (directResult.status === 'rejected') console.warn('Direct lookup unavailable', directResult.reason);

    // Fall back to old table if v2 has no data for this verse
    if (!rows.length) {
      const oldThemeRows = await sbFetch('thematic_cross_references', {
        select: 'theme,sura,aya',
        sura: 'eq.' + sura,
        aya:  'eq.' + aya
      }).catch(err => { console.warn('Legacy thematic lookup unavailable', err); return []; });
      const themes = [...new Set(oldThemeRows.map(r => r.theme))];
      if (themes.length) {
        const allThematic = await Promise.all(themes.map(t =>
          sbFetch('thematic_cross_references', {
            select: 'theme,sura,aya',
            theme: 'eq.' + t,
            limit: 50,
            order: 'sura'
          })
        )).catch(err => { console.warn('Legacy thematic expansion unavailable', err); return []; });
        const related = allThematic.flat().filter(r => !(r.sura === sura && r.aya === aya));
        // Convert old format to v2 format
        rows = related.map(r => ({
          theme: r.theme,
          related_sura: r.sura,
          related_aya: r.aya,
          reason: 'Thematic cross-reference',
          category: r.theme
        }));

      }
    }

    // Preserve direct links independently of all thematic memberships.
    direct.forEach(r => {
      const first = Number(r.ref_ayah_start);
      const last = Math.max(first, Number(r.ref_ayah_end ?? first));
      for (let a = first; a <= last; a++) rows.unshift({
        theme: 'Direct Cross-Reference',
        related_sura: r.ref_surah,
        related_aya: a,
        reason: 'Direct reference',
        category: 'Direct Cross-Reference'
      });
    });
    if (!rows.length) {
      if (tab) tab.textContent = 'Cross-Refs (0)';
      panel.innerHTML = '<div style="padding:20px;text-align:center;color:#BBB;font-style:italic;font-size:13px;">No cross-references added yet.</div>';
      return;
    }

    // Group by theme, deduplicate
    const byTheme = {};
    rows.forEach(r => {
      if (!byTheme[r.theme]) byTheme[r.theme] = [];
      const key = r.related_sura + ':' + r.related_aya;
      if (!byTheme[r.theme].find(x => x.related_sura+':'+x.related_aya === key))
        byTheme[r.theme].push(r);
    });
    Object.keys(byTheme).forEach(t => {
      byTheme[t].sort((a,b) => a.related_sura - b.related_sura || a.related_aya - b.related_aya);
    });

    const totalVerses = Object.values(byTheme).reduce((s,v) => s + v.length, 0);
    if (tab) tab.textContent = 'Cross-Refs (' + totalVerses + ')';

    let html = '<div style="padding:12px 16px 4px;font-size:12px;color:#5f6f81;">' +
      (direct.length ? 'Direct references are listed separately. ' : '') +
      'Shared-topic links are broad thematic associations, not independently verified textual parallels. Tap a verse to open it.</div>';

    const _themeEntries = Object.entries(byTheme);
    // Rank each theme's links by Arabic-stem overlap with the source verse
    // so the strongest surface first instead of raw sura order.
    await Promise.all(_themeEntries.map(async function (entry) {
      byTheme[entry[0]] = await qhRankVerses(sura, aya, entry[1]);
      entry[1] = byTheme[entry[0]];
    }));

    _themeEntries.forEach(function(entry) {
      const theme = entry[0], verses = entry[1];
      // Register this theme's verse list under a numeric id. Numeric ids keep
      // the onclick free of quoted theme names, which is what kept breaking.
      if (!window._xrefLists) window._xrefLists = [];
      const _li = window._xrefLists.push(
        verses.map(function(v) { return String(v.related_sura) + ':' + String(v.related_aya); })
      ) - 1;
      html += '<div style="margin:0 12px 16px;">';
      const _wrapId = 'xrefw-' + aya + '-' + _li;
      const _headClick = theme === 'Direct Cross-Reference'
        ? 'openDirectXrefPage(' + Number(sura) + ',' + Number(aya) + ')'
        : 'openThemeAnalysis(\'' + encodeURIComponent(theme) + '\')';
      html += '<div onclick="' + _headClick + '" style="background:linear-gradient(135deg,#FDF5DE,#FAF0C0);border:2px solid #E8C97B;border-radius:10px;padding:10px 14px;margin-bottom:10px;cursor:pointer;">';
      html += '<div style="display:flex;align-items:center;justify-content:space-between;">';
      html += '<div><div style="font-size:13px;font-weight:800;color:#5A3A10;">🗂 ' + escapeHtml(theme) + '</div>';
      html += '<div style="font-size:11px;color:#7d5f14;margin-top:2px;">' + verses.length + ' verse' + (verses.length>1?'s':'') + ' · tap to open full analysis ↗</div></div>';
      html += '<div style="font-size:20px;color:#7d5f14;font-weight:700;">↗</div>';
      html += '</div></div>';
      html += '<div id="' + _wrapId + '" data-open="0" style="display:flex;flex-wrap:wrap;gap:6px;padding:0 4px;">';
      verses.forEach(function(r, _vi) {
        const si = allSuras.find(function(s){ return (s.sura_id||s.id) === r.related_sura; });
        const sn = si ? (si.sura_name_english || si.sura_name_translated || '') : '';
        // Paired control: the reference opens the verse, the 📱 opens the
        // social-card generator for that verse directly, matching the same
        // action available on a verse card itself.
        const _hide = theme !== 'Direct Cross-Reference' && _vi >= QH_XREF_SHOW;
        html += '<span' + (_hide ? ' data-overflow="1"' : '')
          + ' style="' + (_hide ? 'display:none;' : 'display:inline-flex;')
          + 'align-items:stretch;border:2px solid #D4C9A8;border-radius:8px;overflow:visible;background:#fff;">';
        html += '<button onclick="navToVerse(' + r.related_sura + ',' + r.related_aya + ')"'
          + ' title="Open ' + escapeHtml(sn) + ' ' + r.related_sura + ':' + r.related_aya + '"'
          + ' class="xref-chip-btn"'
          + ' style="padding:6px 12px;background:transparent;border:none;border-right:1px solid #E8E4DC;font-size:13px;font-weight:700;color:#2A3F4E;cursor:pointer;min-width:56px;text-align:center;"'
          + '>' + r.related_sura + ':' + r.related_aya + '</button>';
        html += '<button onclick="qhXrefCard(' + _li + ',' + _vi + ')"'
          + ' title="Create social media card for ' + r.related_sura + ':' + r.related_aya + '"'
          + ' aria-label="Create social media card for ' + r.related_sura + ':' + r.related_aya + '"'
          + ' style="padding:6px 9px;background:#FDF8EE;border:none;font-size:13px;line-height:1;cursor:pointer;color:#7d5f14;"'
          + '>📱</button>';
        html += '</span>';
      });
      html += '</div>';
      if (verses.length > QH_XREF_SHOW && theme !== 'Direct Cross-Reference') {
        const _moreLbl = 'Show all ' + verses.length + ' ↓';
        html += '<button data-more="' + _moreLbl + '" onclick="qhXrefToggle(\'' + _wrapId + '\',this)"'
          + ' style="margin:8px 4px 0;padding:5px 12px;background:transparent;border:1px solid #D4C9A8;'
          + 'border-radius:8px;font-size:11px;font-weight:700;color:#7d5f14;cursor:pointer;">'
          + _moreLbl + '</button>';
      }
      html += '</div>';
    });

    panel.innerHTML = html;
    qhAddXrefFlowControl(panel, sura + ':' + aya);

// Global cache of cross-ref verse lists by theme
window._crossRefThemeLists = {};

  } catch(e) {
    console.error('loadCrossReferences error for ' + sura + ':' + aya + ':', e);
    console.error('Error details:', e.message, e.stack);
    panel.innerHTML = '<div style="padding:20px;text-align:center;color:#C0392B;font-size:13px;">Error loading cross-references: ' + e.message + '</div>';
  }
}

// ─── loadRiwayatPanel (alias for qiraat loading) ────────────────────
function loadRiwayatPanel(sura, aya) {
  // Wire to loadVerseQiraat which fetches qiraat_variants
  loadVerseQiraat(sura, aya);
}

async function loadFiqhPanel(num, suraId) {
  const panel = document.getElementById(`fiqh-panel-${num}`);
  if (!panel || panel.dataset.loaded === '1') return;
  panel.dataset.loaded = '1';
  panel.innerHTML = '<div style="padding:20px;text-align:center;color:#BBB;"><span class="spinner"></span> Loading fiqh rulings...</div>';

  try {
    // Load sources table once for link matching
    const sourcesRes = await fetch(`${SUPABASE_URL}/rest/v1/sources?select=title,author,url`, { headers: HEADERS });
    const sourcesDb = sourcesRes.ok ? await sourcesRes.json() : [];

    // Helper: match a source name against sources table and return link HTML
    function renderSourceLinks(sourceNames) {
      if (!sourceNames || !sourceNames.length) return '';
      return '<div style="margin-top:10px;padding-top:8px;border-top:1px solid #E8E0D0;">' +
        '<div style="font-size:10px;font-weight:800;letter-spacing:0.8px;color:#8B6914;text-transform:uppercase;margin-bottom:6px;">📚 Sources</div>' +
        sourceNames.map(name => {
          const match = sourcesDb.find(s =>
            name.toLowerCase().includes(s.author?.split(' ').pop()?.toLowerCase() || '____') ||
            name.toLowerCase().includes(s.title?.toLowerCase().split(' ')[0] || '____') ||
            s.title?.toLowerCase().includes(name.toLowerCase().split('(')[0].trim().toLowerCase()) ||
            s.author?.toLowerCase().includes(name.toLowerCase().split('(')[0].trim().toLowerCase())
          );
          const label = `<span style="font-size:11px;color:#1A1A1A;font-style:italic;">${name}</span>`;
          if (match?.url) {
            return `<a href="${match.url}" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;gap:4px;margin:2px 4px 2px 0;padding:3px 8px;background:#FFF8E8;border:1px solid #D4B84A;border-radius:12px;text-decoration:none;font-size:11px;color:#7A5010;font-weight:600;">🔗 ${name.split('(')[0].trim()}</a>`;
          }
          return `<span style="display:inline-flex;align-items:center;gap:4px;margin:2px 4px 2px 0;padding:3px 8px;background:#F5F0E8;border:1px solid #D0C8B8;border-radius:12px;font-size:11px;color:#5A4A3A;">${name.split('(')[0].trim()}</span>`;
        }).join('') +
        '</div>';
    }

    const res = await fetch(`${SUPABASE_URL}/rest/v1/rpc/get_fiqh_for_verse`, {
      method: 'POST',
      headers: { ...HEADERS, 'Content-Type': 'application/json' },
      body: JSON.stringify({ p_sura: suraId, p_aya: num })
    });
    const rows = res.ok ? await res.json() : [];

    if (!rows || rows.length === 0) {
      await loadFiqhByKeyword(panel, num, suraId);
      return;
    }

    const schools = [
      { key: 'hanafi', label: 'Ḥanafī', color: '#7A5C10', bg: '#FDF8EC', border: '#E8D4A0' },
      { key: 'maliki', label: 'Mālikī', color: '#2A5A7A', bg: '#EEF5FA', border: '#A8C8E0' },
      { key: 'shafii', label: 'Shāfiʿī', color: '#2A5A3A', bg: '#EEF8EE', border: '#A0C8A8' },
      { key: 'hanbali', label: 'Ḥanbalī', color: '#6A2A2A', bg: '#FAF0EE', border: '#D4A8A8' },
      { key: 'jafari', label: 'Jaʿfarī (Shīʿa)', color: '#4A2A6A', bg: '#F5EEF8', border: '#C0A8D8' },
      { key: 'zaydi', label: 'Zaydī', color: '#2A5A5A', bg: '#EEF8F8', border: '#A0C8C8' },
      { key: 'ibadi', label: 'Ibāḍī', color: '#5A4A2A', bg: '#F8F4EE', border: '#C8B888' },
      { key: 'mutazila', label: 'Muʿtazila', color: '#3A5A3A', bg: '#F0F6F0', border: '#A8C0A8' },
      { key: 'salafi', label: 'Salafī', color: '#5A5A2A', bg: '#F6F6EE', border: '#C0C088' },
    ];

    const schoolKeys = ['hanafi','maliki','shafii','hanbali','jafari','zaydi','ibadi','mutazila','salafi'];
    let html = '';

    for (const row of rows) {
      html += `
        <div style="border:1px solid #D0C0A0;border-radius:10px;padding:14px;margin-bottom:16px;background:#FDFAF4;box-shadow:0 1px 4px rgba(0,0,0,0.06);">
          <div style="font-weight:700;font-size:13px;color:#2A1A0A;margin-bottom:6px;">${row.topic}</div>
          <div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px;">
            <span style="font-size:10px;background:#F5EDD8;border:1px solid #C8A84C;color:#7A5C10;padding:2px 8px;border-radius:10px;">${row.category || ''}</span>
            ${row.subcategory ? `<span style="font-size:10px;background:#EEF5EE;border:1px solid #A0C0A0;color:#2A5A3A;padding:2px 8px;border-radius:10px;">${row.subcategory}</span>` : ''}
            ${row.controversy_level ? `<span style="font-size:10px;background:#FAF0EE;border:1px solid #D4A0A0;color:#6A2A2A;padding:2px 8px;border-radius:10px;">⚡ ${row.controversy_level}</span>` : ''}
          </div>
          ${row.brief_description ? `<div style="font-size:12px;color:#666;line-height:1.65;margin-bottom:12px;font-style:italic;padding:8px 10px;background:#F8F4EE;border-radius:6px;">${row.brief_description}</div>` : ''}

          ${schools.filter(s => row[s.key + '_position']).map((s,i) => {
            const cardId = `fiqh-${row.id || num}-${s.key}`;
            return `
            <div style="border:1px solid ${s.border};border-left:3px solid ${s.color};border-radius:6px;margin-bottom:6px;overflow:hidden;">
              <button onclick="toggleFiqhCard('${cardId}')" style="width:100%;display:flex;align-items:center;justify-content:space-between;padding:9px 12px;background:${s.bg};border:none;cursor:pointer;text-align:left;">
                <span style="font-size:12px;font-weight:700;color:${s.color};">${s.label}</span>
                <span id="${cardId}-arrow" style="font-size:11px;color:${s.color};transition:transform .2s;">▼</span>
              </button>
              <div id="${cardId}" style="display:none;padding:10px 12px;background:#fff;border-top:1px solid ${s.border};">
                <div style="font-size:13px;color:#1A1A1A;line-height:1.75;">${row[s.key + '_position']}</div>
                ${row[s.key + '_evidence'] ? `<div style="font-size:12px;color:#444;margin-top:8px;padding:8px 10px;background:#F8F4EE;border-radius:6px;border-left:3px solid #C8A84C;line-height:1.65;">📎 ${row[s.key + '_evidence']}</div>` : ''}
                ${renderSourceLinks(row[s.key + '_sources'])}
              </div>
            </div>`;
          }).join('')}

          ${row.consensus ? `
            <div style="margin-top:10px;padding:10px 12px;background:#EEF8EE;border:1px solid #A0C8A0;border-radius:6px;">
              <div style="font-size:11px;font-weight:700;color:#2A5A3A;margin-bottom:4px;">Scholarly Consensus</div>
              <div style="font-size:13px;color:#1A2A1A;line-height:1.65;">${row.consensus}</div>
            </div>` : ''}

          ${row.key_disagreement ? `
            <div style="margin-top:8px;padding:10px 12px;background:#FAF0EE;border:1px solid #D4A0A0;border-radius:6px;">
              <div style="font-size:11px;font-weight:700;color:#6A2A2A;margin-bottom:4px;">Key Disagreement</div>
              <div style="font-size:13px;color:#2A1A1A;line-height:1.65;">${row.key_disagreement}</div>
            </div>` : ''}

          ${row.reflection_questions && row.reflection_questions.length > 0 ? `
            <div style="margin-top:8px;padding:10px 12px;background:#EEF0FA;border:1px solid #A8B8D8;border-radius:6px;">
              <div style="font-size:11px;font-weight:700;color:#2A3A6A;margin-bottom:6px;">Study Questions</div>
              ${row.reflection_questions.map(q => `<div style="font-size:12px;color:#2A2A2A;margin-bottom:4px;line-height:1.6;">• ${q}</div>`).join('')}
            </div>` : ''}
          </div>
        </div>`;
    }

    panel.innerHTML = html;
  } catch(e) {
    panel.innerHTML = `<div style="color:#c97a7a;font-size:13px;padding:16px;">Could not load fiqh rulings: ${e.message}</div>`;
  }
}

// ============================================================
// WORD STUDY — tap any Arabic word to see root and analysis
// ============================================================


function openDirectXrefPage(sura, aya) {
  const url = 'theme-analysis.html?theme=Direct%20Cross-Reference&sura=' + sura + '&aya=' + aya;
  if (window.qnavGoTo) { qnavGoTo(url); } else { window.location.href = url; }
}
function openThemeAnalysis(encodedTheme) {
  const theme = decodeURIComponent(encodedTheme);
  const url = 'theme-analysis.html?theme=' + encodeURIComponent(theme);
  if (window.qnavGoTo) { qnavGoTo(url); } else { window.location.href = url; }
}


// ═══ THEMES PANEL ══════════════════════════════════════════════════
window.suraThemeMap = {};
var _allThemesList  = [];
var _themesLoaded   = false;

var QH_THEME_MAP_CACHE_KEY = 'qh_sura_theme_map_v1';
var QH_THEME_MAP_TTL_MS = 12 * 3600 * 1000;
function qhApplySuraThemeMap(tm, list) {
  window.suraThemeMap = tm;
  _allThemesList = list;
  if (typeof allSuras !== 'undefined' && allSuras.length) renderSuraList(allSuras);
}
async function loadSuraThemeMap() {
  try {
    // Reuse the summary saved on this device for 12 hours: the theme table
    // changes rarely, and rebuilding it means downloading ~10,000 rows.
    try {
      var cached = JSON.parse(localStorage.getItem(QH_THEME_MAP_CACHE_KEY) || 'null');
      if (cached && cached.t && (Date.now() - cached.t) < QH_THEME_MAP_TTL_MS && cached.themes && cached.pairs) {
        var ctm = {};
        cached.pairs.forEach(function(p) { var su = p[0]; (ctm[su] = ctm[su] || []).push(cached.themes[p[1]].theme); });
        qhApplySuraThemeMap(ctm, cached.themes);
        return;
      }
    } catch (e) {}

    // Fetch the first page with a total count, then the remaining pages at
    // the same time instead of one after another.
    var pageSize = 1000;
    var base = SUPABASE_URL + '/rest/v1/thematic_cross_references?select=theme,sura&order=theme,sura,aya&limit=' + pageSize + '&offset=';
    var r0 = await fetch(base + 0, { headers: Object.assign({}, HEADERS, { Prefer: 'count=exact' }) });
    if (!r0.ok) { console.warn('loadSuraThemeMap: no data'); return; }
    var allRows = await r0.json();
    if (!Array.isArray(allRows)) allRows = [];
    var total = Number(((r0.headers.get('content-range') || '').split('/')[1]) || 0);
    if (allRows.length === pageSize) {
      var rest = [];
      if (total > pageSize) {
        for (var off = pageSize; off < total; off += pageSize) {
          rest.push(fetch(base + off, { headers: HEADERS }).then(function(r) { return r.ok ? r.json() : []; }).catch(function() { return []; }));
        }
        (await Promise.all(rest)).forEach(function(pg) { if (Array.isArray(pg)) allRows = allRows.concat(pg); });
      } else {
        // No total returned: fall back to reading page by page.
        for (var off2 = pageSize; ; off2 += pageSize) {
          var rp = await fetch(base + off2, { headers: HEADERS });
          if (!rp.ok) break;
          var pg2 = await rp.json();
          if (!Array.isArray(pg2) || !pg2.length) break;
          allRows = allRows.concat(pg2);
          if (pg2.length < pageSize) break;
        }
      }
    }
    if (!allRows.length) { console.warn('loadSuraThemeMap: no data'); return; }

    var tm = {}, themeV = {}, themeS = {};
    allRows.forEach(function(row) {
      if (!row || !row.theme || !row.sura) return;
      if (!tm[row.sura]) tm[row.sura] = [];
      if (tm[row.sura].indexOf(row.theme) === -1) tm[row.sura].push(row.theme);
      themeV[row.theme] = (themeV[row.theme] || 0) + 1;
      if (!themeS[row.theme]) themeS[row.theme] = new Set();
      themeS[row.theme].add(row.sura);
    });

    var list = Object.keys(themeV)
      .map(function(t) { return { theme: t, verse_count: themeV[t], sura_count: themeS[t].size }; })
      .sort(function(a,b) { return b.verse_count - a.verse_count; });

    try {
      var idx = {}; list.forEach(function(x, i) { idx[x.theme] = i; });
      var pairs = [];
      Object.keys(tm).forEach(function(su) { tm[su].forEach(function(t) { pairs.push([Number(su), idx[t]]); }); });
      localStorage.setItem(QH_THEME_MAP_CACHE_KEY, JSON.stringify({ t: Date.now(), themes: list, pairs: pairs }));
    } catch (e) {}

    console.log('Themes loaded:', list.length, 'themes from', allRows.length, 'rows');
    qhApplySuraThemeMap(tm, list);
  } catch(e) { console.warn('loadSuraThemeMap error:', e); }
}

function loadThemesPanel() {
  if (!_allThemesList.length) {
    document.getElementById('themes-list').innerHTML = '<div style="padding:20px;text-align:center;color:#595959;"><span class="spinner"></span> Loading...</div>';
    loadSuraThemeMap().then(function() { renderThemesList(_allThemesList); _themesLoaded = true; });
  } else {
    renderThemesList(_allThemesList);
  }
}

var THEME_CATS = [
  { pat: /Women/i,                                                                          icon: '👩', label: 'Women & Gender' },
  { pat: /Fight|War|Jihad|Warfare|Disbeliever|Allian|Religious Freedom/i,                  icon: '⚔️', label: 'Warfare & Jihad' },
  { pat: /Moses|Abraham|Noah|Jesus|Joseph|Solomon|Prophet|Pharaoh|Khidr|David|Hud|Salih|Shuayb|Lot|Zachariah|Isaac|Ishmael|Aaron|Thamud|Midian|Dhul/i, icon: '🕌', label: 'Prophets & Stories' },
  { pat: /Judgment|Hell|Paradise|Resurrect|Afterlife|Barzakh|Day of|Hellfire|Martyrdom|Hour|Scale/i, icon: '⚖️', label: 'Afterlife' },
  { pat: /Monotheism|Tawhid|Shirk|Sonship|Polytheist|Idolater|Divine Attr|Names of Allah|Sovereignty|Omniscience/i, icon: '☝️', label: 'Theology' },
  { pat: /Prayer|Worship|Fasting|Hajj|Charity|Zakat|Ritual|Purif/i,                        icon: '🤲', label: 'Worship' },
  { pat: /Quran|Scripture|Torah|Gospel|People of the Book|Covenant|Revelation|Prophethood/i,icon: '📖', label: 'Scripture & Revelation' },
  { pat: /Hypocrites|Apostasy|Opposition|Nifaq|Social|Political|Persecution|Brotherhood|Community|Governance|Migration|Hijra|Peace|Coexistence/i, icon: '⚠️', label: 'Social & Political' },
  { pat: /Creation|Signs|Nature|Gratitude|Ingratitude|Sustenance|Provision/i,               icon: '🌿', label: 'Creation & Signs' },
  { pat: /Patience|Trial|Tawbah|Repentance|Forgiveness|Mercy|Piety|Righteous|Obedience|Guidance|Predestination|Straight Path|Moral|Virtue|Humility|Truthfulness|Accountability/i, icon: '💎', label: 'Faith & Character' },
  { pat: /Family|Marriage|Divorce|Inheritance|Orphan|Slavery|Captive|Testimony|Witness|Trade|Usury|Riba|Food|Halal|Intoxicant|Gambling|Privacy/i, icon: '📜', label: 'Law & Ethics' },
  { pat: /Satan|Iblis|Intercession|Abrogation|Muhkam|Mutashabih/i,                          icon: '🌀', label: 'Theology & Unseen' },
  { pat: /Punishment|Wrath|Destroyed|Consequence|Warning/i,                                 icon: '🔥', label: 'Punishment & Warning' },
  { pat: /Monotheism|Tawhid|Divine|Shirk|Sonship/i,                       icon: '☝️', label: 'Theology' },
  { pat: /Prayer|Worship|Fasting|Hajj|Charity|Zakat/i,                    icon: '🤲', label: 'Worship' },
  { pat: /Quran|Scripture|Torah|Gospel|People of the Book|Covenant/i,     icon: '📖', label: 'Scripture' },
  { pat: /Hypocrites|Apostasy|Opposition|Nifaq/i,                         icon: '⚠️', label: 'Social' },
  { pat: /Creation|Signs|Nature|Gratitude/i,                              icon: '🌿', label: 'Creation & Signs' },
];
function getThemeCat(t) {
  for (var i=0;i<THEME_CATS.length;i++) { if (THEME_CATS[i].pat.test(t)) return THEME_CATS[i]; }
  return { icon:'📚', label:'Other' };
}

function renderThemesList(themes) {
  var countEl = document.getElementById('themes-count');
  var listEl  = document.getElementById('themes-list');
  if (!listEl) return;
  if (countEl) countEl.textContent = themes.length + ' themes';
  if (!themes.length) { listEl.innerHTML = '<div style="color:#BBB;font-style:italic;font-size:12px;padding:20px;text-align:center;">No themes found.</div>'; return; }

  var byCategory = {};
  themes.forEach(function(t) {
    var c = getThemeCat(t.theme);
    var key = c.icon + ' ' + c.label;
    if (!byCategory[key]) byCategory[key] = [];
    byCategory[key].push(t);
  });

  var html = '';
  Object.keys(byCategory).sort().forEach(function(cat) {
    var items = byCategory[cat];
    html += '<div style="padding:5px 12px 2px;font-size:10px;font-weight:800;color:#7d5f14;text-transform:uppercase;letter-spacing:0.4px;background:#FBF6E8;border-top:1px solid #E8DDC0;border-bottom:1px solid #E8DDC0;">' + escapeHtml(cat) + '</div>';
    items.forEach(function(t) {
      html += '<div onclick="openThemeAnalysis(\'' + encodeURIComponent(t.theme) + '\')" style="display:flex;align-items:center;gap:6px;padding:8px 14px;cursor:pointer;border-bottom:1px solid #F5F0E8;" onmouseover="this.style.background=\'#FDF5DE\'" onmouseout="this.style.background=\'\'">'
        + '<div style="font-size:12px;font-weight:600;color:#2A3F4E;flex:1;line-height:1.4;">' + escapeHtml(t.theme) + '</div>'
        + '<div style="font-size:10px;color:#7d5f14;font-weight:700;white-space:nowrap;">' + t.verse_count + 'v</div>'
        + '<div style="font-size:11px;color:#7d5f14;">↗</div>'
        + '</div>';
    });
  });
  listEl.innerHTML = html;
}

function filterThemesList(q) {
  var cat = document.getElementById('themes-cat-filter') ? window._catFilterVal || '' : '';
  var filtered = _allThemesList;
  if (q) filtered = filtered.filter(function(t) { return t.theme.toLowerCase().includes(q.toLowerCase()); });
  if (cat) filtered = filtered.filter(function(t) { return new RegExp(cat,'i').test(t.theme); });
  renderThemesList(filtered);
}

document.addEventListener('DOMContentLoaded', function() { setTimeout(loadSuraThemeMap, 1500); });
// ═══════════════════════════════════════════════════════════════════


function escapeHtml(value) {
  return String(value ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function detectRoot(word) {
  const plain = (word || '').replace(/[\u064B-\u065F\u0670\u06D6-\u06ED]/g, '');
  const letters = [...plain].filter(ch => /[\u0621-\u064A]/.test(ch));
  return letters.slice(0, 3).join('') || plain;
}

function simpleVerseAnalysis(question, verseText, english, tigrinya) {
  const q = (question || '').toLowerCase();
  const notes = [];
  if (verseText) notes.push(`Arabic text: ${verseText.slice(0, 160)}${verseText.length > 160 ? '…' : ''}`);
  if (english) notes.push(`English rendering: ${english.slice(0, 180)}${english.length > 180 ? '…' : ''}`);
  if (tigrinya) notes.push(`Tigrinya rendering: ${tigrinya.slice(0, 180)}${tigrinya.length > 180 ? '…' : ''}`);

  let focus = 'This verse can be studied through its wording, theme, and how the translations present the same idea.';
  if (q.includes('root')) focus = 'For root-word study, use the highlighted Arabic terms and compare repeated consonants across related words in the verse.';
  else if (q.includes('grammar') || q.includes("i'rab") || q.includes('structure')) focus = 'For grammar, start by identifying particles, verbs, and nouns, then compare how the English translation resolves the sentence flow.';
  else if (q.includes('rhetoric') || q.includes('device')) focus = 'Rhetorically, Quranic verses often use parallelism, contrast, emphasis, and sound patterning to intensify meaning.';
  else if (q.includes('sunni') || q.includes('shia')) focus = 'A comparison of interpretive traditions usually centers on emphasis and application, while the core wording of the verse remains the same.';
  else if (q.includes('origin') || q.includes('pre-islamic')) focus = 'Historical word-origin questions usually require a specialized lexicon, but the first step is to isolate the key noun or verb in the Arabic line.';

  return `<div class="ai-response"><strong>Study note</strong><br>${escapeHtml(focus)}<br><br>${notes.map(n => escapeHtml(n)).join('<br><br>')}<br><br><em>Client-side mode:</em> advanced AI calls were removed so the page works directly as a standalone HTML file.</div>`;
}

function localRiwayatExplanation(word, hafs, warsh, qalun) {
  const root = detectRoot(word);
  return {
    root: `Possible root: ${root || 'not clear from the surface form'}. Compare the consonants in the three readings and check whether the difference is mainly vocalization or an actual lexical change.`,
    difference: `Hafs: ${hafs || '—'} | Warsh: ${warsh || '—'} | Qalun: ${qalun || '—'}. When one reading changes vowels only, the meaning is often closely related; when a consonant changes, the nuance can be stronger.`,
    significance: 'This riwayat panel now gives a direct comparison that works offline. For deeper philological analysis, the wording can be checked later against a dedicated qira’at source.'
  };
}

function buildLexiconSections(word) {
  const root = word.root || detectRoot(word.word || '');
  return [
    { label: 'Root & Core Meaning', color: '#846e32', bg: '#FDF8EE', content: root ? `Root: ${root}. Start with the base consonants and compare them with related Quranic forms.` : 'Root data is not available in this entry.' },
    { label: 'Quranic Meaning', color: '#8B7355', bg: '#F8F5F0', content: word.quranic_meaning || 'No Quranic meaning was stored for this lexicon item.' },
    { label: 'Modern Arabic Meaning', color: '#7B9EC9', bg: '#F0F6FF', content: 'Modern usage can shift by context and region. This standalone version keeps the classical entry visible without making a remote AI request.' },
    { label: 'Pre-Islamic Origin', color: '#999', bg: '#FAFAF7', content: 'Etymology is not guaranteed from the local data alone. Use the stored root and verse location as the starting point for deeper comparison.' },
    { label: 'Grammatical Structure', color: '#9B7EC9', bg: '#F8F0FF', content: word.transliteration ? `Transliteration: ${word.transliteration}. Morphology still needs a dedicated grammar source for full precision.` : 'Morphological detail was not stored for this entry.' },
    { label: 'Tafsir Connection', color: '#C97B7B', bg: '#FFF0F0', content: 'Use the linked verse to compare how tafsir material explains the word in context.' },
    { label: 'Cross-Language (Tigrinya & Amharic)', color: '#6B8E6B', bg: '#F5F8F5', content: 'Cross-language meaning should be checked against the verse translations already available in the app.' },
  ];
}

function buildCompareSummary(topic, verses) {
  const suraCount = new Set((verses || []).map(v => v.sura_id)).size;
  const verseCount = (verses || []).length;
  return `This topic appears in ${suraCount} suras and ${verseCount} displayed verses. Compare repeated motifs, then note what each sura adds by context, audience, or emphasis.`;
}

const ARABIC_NAMES = {
  1:'الفَاتِحَة',2:'البَقَرَة',3:'آل عِمْرَان',4:'النِّسَاء',5:'المَائِدَة',
  6:'الأَنْعَام',7:'الأَعْرَاف',8:'الأَنفَال',9:'التَّوبَة',10:'يُونُس',
  11:'هُود',12:'يُوسُف',13:'الرَّعْد',14:'إِبْرَاهِيم',15:'الحِجْر',
  16:'النَّحْل',17:'الإِسْرَاء',18:'الكَهْف',19:'مَرْيَم',20:'طه',
  21:'الأَنبِيَاء',22:'الحَج',23:'المُؤمِنُون',24:'النُّور',25:'الفُرْقَان',
  26:'الشُّعَرَاء',27:'النَّمْل',28:'القَصَص',29:'العَنكَبُوت',30:'الرُّوم',
  31:'لُقْمَان',32:'السَّجدَة',33:'الأَحزَاب',34:'سَبَأ',35:'فَاطِر',
  36:'يس',37:'الصَّافَّات',38:'ص',39:'الزُّمَر',40:'غَافِر',
  41:'فُصِّلَت',42:'الشُّورَى',43:'الزُّخْرُف',44:'الدُّخَان',45:'الجَاثِيَة',
  46:'الأَحقَاف',47:'مُحَمَّد',48:'الفَتْح',49:'الحُجُرَات',50:'ق',
  51:'الذَّارِيَات',52:'الطُّور',53:'النَّجْم',54:'القَمَر',55:'الرَّحْمَن',
  56:'الوَاقِعَة',57:'الحَدِيد',58:'المُجَادَلَة',59:'الحَشْر',60:'المُمتَحَنَة',
  61:'الصَّف',62:'الجُمُعَة',63:'المُنَافِقُون',64:'التَّغَابُن',65:'الطَّلَاق',
  66:'التَّحْرِيم',67:'المُلْك',68:'القَلَم',69:'الحَاقَّة',70:'المَعَارِج',
  71:'نُوح',72:'الجِن',73:'المُزَّمِّل',74:'المُدَّثِّر',75:'القِيَامَة',
  76:'الإِنسَان',77:'المُرسَلَات',78:'النَّبَأ',79:'النَّازِعَات',80:'عَبَس',
  81:'التَّكوِير',82:'الانفِطَار',83:'المُطَفِّفِين',84:'الانشِقَاق',85:'البُرُوج',
  86:'الطَّارِق',87:'الأَعلَى',88:'الغَاشِيَة',89:'الفَجْر',90:'البَلَد',
  91:'الشَّمْس',92:'اللَّيْل',93:'الضُّحَى',94:'الشَّرْح',95:'التِّين',
  96:'العَلَق',97:'القَدْر',98:'البَيِّنَة',99:'الزَّلْزَلَة',100:'العَادِيَات',
  101:'القَارِعَة',102:'التَّكَاثُر',103:'العَصْر',104:'الهُمَزَة',105:'الفِيل',
  106:'قُرَيْش',107:'المَاعُون',108:'الكَوثَر',109:'الكَافِرُون',110:'النَّصْر',
  111:'المَسَد',112:'الإِخلَاص',113:'الفَلَق',114:'النَّاس'
};

const SURA_DISPLAY_NAMES = {
1:'Al-Fatihah',2:'Al-Baqarah',3:'Ali Imran',4:'An-Nisa',5:'Al-Maidah',6:'Al-Anam',7:'Al-Araf',8:'Al-Anfal',9:'At-Tawbah',10:'Yunus',11:'Hud',12:'Yusuf',13:'Ar-Rad',14:'Ibrahim',15:'Al-Hijr',16:'An-Nahl',17:'Al-Isra',18:'Al-Kahf',19:'Maryam',20:'Ta-Ha',21:'Al-Anbiya',22:'Al-Hajj',23:'Al-Muminun',24:'An-Nur',25:'Al-Furqan',26:'Ash-Shuara',27:'An-Naml',28:'Al-Qasas',29:'Al-Ankabut',30:'Ar-Rum',31:'Luqman',32:'As-Sajdah',33:'Al-Ahzab',34:'Saba',35:'Fatir',36:'Ya-Sin',37:'As-Saffat',38:'Sad',39:'Az-Zumar',40:'Ghafir',41:'Fussilat',42:'Ash-Shura',43:'Az-Zukhruf',44:'Ad-Dukhan',45:'Al-Jathiyah',46:'Al-Ahqaf',47:'Muhammad',48:'Al-Fath',49:'Al-Hujurat',50:'Qaf',51:'Adh-Dhariyat',52:'At-Tur',53:'An-Najm',54:'Al-Qamar',55:'Ar-Rahman',56:'Al-Waqiah',57:'Al-Hadid',58:'Al-Mujadilah',59:'Al-Hashr',60:'Al-Mumtahanah',61:'As-Saff',62:'Al-Jumuah',63:'Al-Munafiqun',64:'At-Taghabun',65:'At-Talaq',66:'At-Tahrim',67:'Al-Mulk',68:'Al-Qalam',69:'Al-Haqqah',70:'Al-Maarij',71:'Nuh',72:'Al-Jinn',73:'Al-Muzzammil',74:'Al-Muddaththir',75:'Al-Qiyamah',76:'Al-Insan',77:'Al-Mursalat',78:'An-Naba',79:'An-Naziat',80:'Abasa',81:'At-Takwir',82:'Al-Infitar',83:'Al-Mutaffifin',84:'Al-Inshiqaq',85:'Al-Buruj',86:'At-Tariq',87:'Al-Ala',88:'Al-Ghashiyah',89:'Al-Fajr',90:'Al-Balad',91:'Ash-Shams',92:'Al-Layl',93:'Ad-Duha',94:'Ash-Sharh',95:'At-Tin',96:'Al-Alaq',97:'Al-Qadr',98:'Al-Bayyinah',99:'Az-Zalzalah',100:'Al-Adiyat',101:'Al-Qariah',102:'At-Takathur',103:'Al-Asr',104:'Al-Humazah',105:'Al-Fil',106:'Quraysh',107:'Al-Maun',108:'Al-Kawthar',109:'Al-Kafirun',110:'An-Nasr',111:'Al-Masad',112:'Al-Ikhlas',113:'Al-Falaq',114:'An-Nas'
};

let allSuras = [];
// Standard (Hafs) verse count for each sura, 1 to 114 (6,236 in all). The
// suras table's number_of_ayas is wrong for 14 suras (for example 119 for
// Al-Ma'idah instead of 120), while the stored verses themselves are right,
// so every place that shows a sura's verse count uses these numbers.
const QH_SURA_AYA_COUNTS = [7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6];
function qhFixSuraAyaCounts(suras) {
  return (suras || []).map(s => {
    const n = QH_SURA_AYA_COUNTS[Number(s && (s.sura_id || s.id)) - 1];
    return n ? Object.assign({}, s, { number_of_ayas: n }) : s;
  });
}
let currentSura = null;
let navHistory = [];

// Canonical Quran text from api.alquran.cloud. The text never changes, so
// reuse the browser's cached copy when there is one, and never let a slow
// outside service hold up the chapter for more than 6 seconds (the stored
// text is shown instead).
function qhQuranApiSurah(id, edition) {
  const opts = { cache: 'force-cache' };
  try { if (window.AbortSignal && AbortSignal.timeout) opts.signal = AbortSignal.timeout(6000); } catch (e) {}
  return fetch(`https://api.alquran.cloud/v1/surah/${id}/${edition}`, opts)
    .then(r => r.json())
    .then(d => d.data?.ayahs || [])
    .catch(() => []);
}

async function sbFetch(table, params) {
  const url = new URL(`${SUPABASE_URL}/rest/v1/${table}`);
  Object.entries(params).forEach(([k, v]) => url.searchParams.set(k, v));
  const r = await fetch(url, { headers: HEADERS });
  if (!r.ok) throw new Error('HTTP ' + r.status);
  return r.json();
}

async function sbSearch(table, select, column, query) {
  const orderCol = table === 'verses' ? 'surah_id' : 'sura_id';
  const encodedQuery = encodeURIComponent(query);
  const url = `${SUPABASE_URL}/rest/v1/${table}?select=${encodeURIComponent(select)}&${encodeURIComponent(column)}=ilike.*${encodedQuery}*&order=${orderCol}&limit=50`;
  const r = await fetch(url, { headers: HEADERS });
  if (!r.ok) return [];
  const rows = await r.json();
  if (!Array.isArray(rows)) return [];
  const escaped = query.replace(/[-[\]{}()*+?.,\^$|#\s]/g, '\$&');
  const re = new RegExp('(^|\s|[^a-zA-Z])' + escaped + '($|\s|[^a-zA-Z])', 'i');
  return rows.filter(row => !row[column] || re.test(row[column]) || query.length <= 3);
}

// Remember the reader's place (sura + top visible verse) so a refresh returns to it.
(function () {
  let timer = null;
  function save() {
    timer = null;
    try {
      if (typeof currentSura !== 'number' || !currentSura) return;
      const cards = document.querySelectorAll('[id^="vc-"]');
      let aya = 0;
      for (const c of cards) {
        const r = c.getBoundingClientRect();
        if (r.bottom > 140) { aya = parseInt(c.id.slice(3)) || 0; break; }
      }
      localStorage.setItem('qh_last_pos', JSON.stringify({ sura: currentSura, aya: aya, t: Date.now() }));
      const u = new URL(window.location.href);
      if (!u.searchParams.get('from')) {
        u.search = '?sura=' + currentSura + (aya ? '&aya=' + aya : '') + '&pos=1';
        history.replaceState(null, '', u.toString());
      }
    } catch (e) {}
  }
  window.addEventListener('scroll', function () { if (!timer) timer = setTimeout(save, 600); }, true);
})();

async function init() {
  // Handle direct URL params e.g. ?sura=2&aya=218
  const urlParams = new URLSearchParams(window.location.search);
  let urlSura = parseInt(urlParams.get('sura'));
  let urlAya = parseInt(urlParams.get('aya'));
  // Refresh / reopen: return to the last place the reader was (saved as they scroll).
  let _restorePos = urlParams.get('pos') === '1';
  if (!urlSura && urlParams.has('resume')) {
    try {
      const sv = JSON.parse(localStorage.getItem('qh_last_pos') || 'null');
      if (sv && sv.sura >= 1 && sv.sura <= 114 && (Date.now() - (sv.t || 0)) < 30 * 86400000) {
        urlSura = sv.sura; urlAya = sv.aya || 0; _restorePos = true;
      }
    } catch (e) {}
  }
  try {
    const suras = await sbFetch('suras', { select: '*,sura_name_english,sura_name_tigrinya,sura_name_amharic', order: 'sura_id' });
    allSuras = qhFixSuraAyaCounts(suras);
    renderSuraList(allSuras);
    if(window.qhRenderHomeDirectory)window.qhRenderHomeDirectory(allSuras);
    populateGotoSuraSelect();
    if (urlSura && urlSura >= 1 && urlSura <= 114) {
      // Came from research page — show back button and navigation trail
      const backBtn = document.getElementById('backBtn');
      const fromParam = urlParams.get('from');
      const fromSearch = urlParams.get('q') || '';
      const fromSource = urlParams.get('source') || '';

      if (backBtn && (fromParam === 'research' || fromParam === 'verse' || fromParam === 'madhhab' || fromParam === 'sira' || fromParam === 'muhammad')) {
        backBtn.style.display = 'flex';

        if (fromParam === 'research') {
          // Always navigate back to research — history.back() is unreliable on mobile
          backBtn.textContent = '← Research';
          backBtn.title = 'Back to Research Library';
          backBtn.onclick = () => {
            // Restore research state if we saved it
            window.location.href = 'research.html' + (fromSearch ? `?q=${encodeURIComponent(fromSearch)}&source=${fromSource}` : '');
          };
        } else if (fromParam === 'madhhab') {
          const topicId = urlParams.get('topic');
          backBtn.textContent = '← Madhhab Topic';
          backBtn.title = 'Back to Madhhab Comparison topic';
          backBtn.onclick = () => {
            window.location.href = topicId ? `madhhab.html?topic=${encodeURIComponent(topicId)}` : 'madhhab.html';
          };
        } else if (fromParam === 'sira') {
          const eventId = urlParams.get('event');
          backBtn.textContent = '← Sira Event';
          backBtn.title = 'Back to Sira event';
          backBtn.onclick = () => {
            window.location.href = eventId ? `sira.html?event=${encodeURIComponent(eventId)}` : 'sira.html';
          };
        } else if (fromParam === 'muhammad') {
          backBtn.textContent = '← Muhammad in Qur\'an';
          backBtn.title = 'Back to Muhammad in the Qur\'an';
          backBtn.onclick = () => { window.location.href = 'muhammad.html'; };
        } else if (fromParam === 'verse') {
          // Came from another verse (cross-reference navigation)
          const fromSura = parseInt(urlParams.get('fromSura') || '0');
          const fromAya  = parseInt(urlParams.get('fromAya')  || '0');
          backBtn.textContent = fromSura && fromAya ? `← ${fromSura}:${fromAya}` : '← Back';
          backBtn.title = fromSura && fromAya ? `Back to verse ${fromSura}:${fromAya}` : 'Back';
          backBtn.onclick = () => {
            window.location.href = `index.html?sura=${fromSura}&aya=${fromAya}`;
          };
        }
      }

      if (urlAya) window._pendingHistAya = urlAya;
      if (_restorePos) {
        // Back where the reader left off: load the whole sura, then scroll to the verse.
        await loadSura(urlSura);
        if (urlAya >= 1) {
          let tries = 0;
          const t = setInterval(() => {
            const c = document.getElementById('vc-' + urlAya);
            if (c) { c.scrollIntoView({ block: 'start' }); clearInterval(t); }
            else if (++tries > 40) clearInterval(t);
          }, 250);
        }
      } else if (urlAya && urlAya >= 1) {
        // Direct-verse deep link (e.g. ?sura=53&aya=5): fetch that verse plus
        // 2 verses of surrounding context, not the whole sura. Same helper
        // used by gotoVerse()/navToVerse().
        await loadVerseContext(urlSura, urlAya);
      } else {
        await loadSura(urlSura);
      }
    } else if (allSuras.length > 0 && !document.body.classList.contains('qh-home-mode')) {
      loadSura(allSuras[0].sura_id || 1);
    }
    const requestedTab=urlParams.get('tab');
    if (requestedTab && ['suras','chrono','topics','lexicon','variants','saved','themes'].includes(requestedTab)) switchSidebarTab(requestedTab);
  } catch(e) {
    document.getElementById('suraList').innerHTML = '';
    document.getElementById('verseArea').innerHTML = `<div class="error-box">⚠️ Cannot connect to Supabase.<br><br>${e.message}</div>`;
    // Metadata-only fallback keeps all 114 chapters discoverable during API failure.
    const homeFallbackNames=['Al-Faatihah','Al-Baqarah','Aal Imraan','An-Nisaa','Al-Maa\'idah','Al-An\'aam','Al-A\'raaf','Al-Anfaal','At-Tawbah','Yunus','Hud','Yusuf','Ar-Ra\'d','Ibrahim','Al-Hijr','An-Nahl','Al-Isra','Al-Kahf','Maryam','Ta-Ha','Al-Anbiya','Al-Hajj','Al-Mu\'minun','An-Nur','Al-Furqaan','Ash-Shu\'ara','An-Naml','Al-Qasas','Al-Ankabut','Ar-Rum','Luqman','As-Sajdah','Al-Ahzab','Saba','Fatir','Ya-Sin','As-Saffat','Sad','Az-Zumar','Ghafir','Fussilat','Ash-Shura','Az-Zukhruf','Ad-Dukhan','Al-Jathiyah','Al-Ahqaf','Muhammad','Al-Fath','Al-Hujurat','Qaf','Adh-Dhariyat','At-Tur','An-Najm','Al-Qamar','Ar-Rahman','Al-Waqi\'ah','Al-Hadid','Al-Mujadila','Al-Hashr','Al-Mumtahanah','As-Saf','Al-Jumu\'ah','Al-Munafiqun','At-Taghabun','At-Talaq','At-Tahrim','Al-Mulk','Al-Qalam','Al-Haqqah','Al-Ma\'arij','Nuh','Al-Jinn','Al-Muzzammil','Al-Muddathir','Al-Qiyamah','Al-Insan','Al-Mursalat','An-Naba','An-Nazi\'at','Abasa','At-Takwir','Al-Infitar','Al-Mutaffifin','Al-Inshiqaq','Al-Buruj','At-Tariq','Al-A\'la','Al-Ghashiyah','Al-Fajr','Al-Balad','Ash-Shams','Al-Layl','Ad-Duha','Ash-Sharh','At-Tin','Al-\'Alaq','Al-Qadr','Al-Bayyinah','Az-Zalzalah','Al-\'Adiyat','Al-Qari\'ah','At-Takathur','Al-\'Asr','Al-Humazah','Al-Fil','Quraysh','Al-Ma\'un','Al-Kawthar','Al-Kafirun','An-Nasr','Al-Masad','Al-Ikhlas','Al-Falaq','An-Nas'];
    const fallback=homeFallbackNames.map((name,i)=>({sura_id:i+1,sura_name_english:name,transliteration:name,number_of_ayas:QH_SURA_AYA_COUNTS[i]||''}));
    window.qhHomeFallbackRows=fallback;
    if(window.qhRenderHomeDirectory){
      window.qhRenderHomeDirectory(allSuras.length?allSuras:fallback);
      const homeStatus=document.getElementById('qh-home-status');
      if(homeStatus&&!allSuras.length)homeStatus.textContent='Chapter directory available; verse data connection is temporarily unavailable.';
    }
  }
}

function renderSuraList(suras) {
  const TRANSLIT = ['Al-Faatihah','Al-Baqarah','Aal Imraan','An-Nisaa','Al-Maa\'idah','Al-An\'aam','Al-A\'raaf','Al-Anfaal','At-Tawbah','Yunus','Hud','Yusuf','Ar-Ra\'d','Ibrahim','Al-Hijr','An-Nahl','Al-Isra','Al-Kahf','Maryam','Ta-Ha','Al-Anbiya','Al-Hajj','Al-Mu\'minun','An-Nur','Al-Furqaan','Ash-Shu\'ara','An-Naml','Al-Qasas','Al-Ankabut','Ar-Rum','Luqman','As-Sajdah','Al-Ahzab','Saba','Fatir','Ya-Sin','As-Saffat','Sad','Az-Zumar','Ghafir','Fussilat','Ash-Shura','Az-Zukhruf','Ad-Dukhan','Al-Jathiyah','Al-Ahqaf','Muhammad','Al-Fath','Al-Hujurat','Qaf','Adh-Dhariyat','At-Tur','An-Najm','Al-Qamar','Ar-Rahman','Al-Waqi\'ah','Al-Hadid','Al-Mujadila','Al-Hashr','Al-Mumtahanah','As-Saf','Al-Jumu\'ah','Al-Munafiqun','At-Taghabun','At-Talaq','At-Tahrim','Al-Mulk','Al-Qalam','Al-Haqqah','Al-Ma\'arij','Nuh','Al-Jinn','Al-Muzzammil','Al-Muddathir','Al-Qiyamah','Al-Insan','Al-Mursalat','An-Naba','An-Nazi\'at','Abasa','At-Takwir','Al-Infitar','Al-Mutaffifin','Al-Inshiqaq','Al-Buruj','At-Tariq','Al-A\'la','Al-Ghashiyah','Al-Fajr','Al-Balad','Ash-Shams','Al-Layl','Ad-Duha','Ash-Sharh','At-Tin','Al-\'Alaq','Al-Qadr','Al-Bayyinah','Az-Zalzalah','Al-\'Adiyat','Al-Qari\'ah','At-Takathur','Al-\'Asr','Al-Humazah','Al-Fil','Quraysh','Al-Ma\'un','Al-Kawthar','Al-Kafirun','An-Nasr','Al-Masad','Al-Ikhlas','Al-Falaq','An-Nas'];
  window.qhSuraTransliterations = TRANSLIT;
  const list = document.getElementById('suraList');
  list.innerHTML = suras.map(s => {
    const id = s.sura_id || s.id;
    const tigrinya = s.sura_name_tigrinya || '';
    const amharic = s.sura_name_amharic || '';
    const english = s.sura_name_english || s.sura_name_translated || s.sura_name || '';
    const arabic = ARABIC_NAMES[id] || s.sura_name || '';
    const sThemes = (window.suraThemeMap || {})[id] || [];
    const tBadges = sThemes.length ? `<div style="margin-top:4px;display:flex;flex-wrap:wrap;gap:3px;">${
      sThemes.slice(0,2).map(t =>
        `<span onclick="event.stopPropagation();openThemeAnalysis('${encodeURIComponent(t)}')"
          style="font-size:9px;padding:1px 6px;background:#FDF5DE;border:1px solid #E8C97B;border-radius:8px;color:#7d5f14;font-weight:700;cursor:pointer;"
        >${escapeHtml(t.length>22?t.slice(0,22)+'…':t)}</span>`
      ).join('')}${sThemes.length>2?`<span style="font-size:9px;padding:1px 5px;background:#F0EDE6;border-radius:8px;color:#595959;">+${sThemes.length-2}</span>`:''}</div>` : '';
    return `<div class="sura-item" id="si-${id}" onclick="selectSura(${id})">
      <div class="sura-num">${id}</div>
      <div class="sura-info" style="flex:1;min-width:0;">
        <div class="sura-arabic">${arabic}</div>
        <div class="sura-translated" style="color:#4A3B28;font-weight:700">${escapeHtml(english)}</div>
        ${tigrinya ? `<div class="sura-translated" style="font-family:'Noto Sans Ethiopic',sans-serif;color:#1A1A1A;font-size:12px;font-weight:600">${escapeHtml(tigrinya)}</div>` : ''}
        ${amharic ? `<div class="sura-translated" style="font-family:'Noto Sans Ethiopic',sans-serif;color:#6B5A3E;font-size:11px">${escapeHtml(amharic)}</div>` : ''}
        ${tBadges}
      </div>
      <div class="sura-ayas">${s.number_of_ayas || ''}v</div>
    </div>`;
  }).join('');
  applyLangState(); updateLangBar();
}

function filterSuras() {
  const q = document.getElementById('searchInput').value.toLowerCase();
  const filtered = allSuras.filter(s =>
    (s.sura_name || '').toLowerCase().includes(q) ||
    (s.sura_name_translated || '').toLowerCase().includes(q) ||
    (s.sura_name_english || '').toLowerCase().includes(q) ||
    (s.sura_name_tigrinya || '').toLowerCase().includes(q) ||
    (s.sura_name_amharic || '').toLowerCase().includes(q) ||
    String(s.sura_id || '').includes(q)
  );
  renderSuraList(filtered);
  // Keep current sura active and verses visible
  if (currentSura) {
    const active = document.getElementById('si-' + currentSura);
    if (active) active.classList.add('active');
  }
  // If only one result, load it automatically
  if (filtered.length === 1) {
    const id = filtered[0].sura_id || filtered[0].id;
    loadSura(id);
  }
}

function selectSura(id) {
  navHistory = [];
  document.getElementById('backBtn').style.display = 'none';
  document.getElementById('readModeBtn').style.display = 'inline-block';
  // Close search panel if open
  const sp = document.getElementById('searchResultsPanel');
  if (sp) sp.style.display = 'none';
  const va = document.getElementById('verseArea');
  if (va) va.style.display = '';
  const gs = document.getElementById('globalSearch');
  if (gs) gs.value = '';
  loadSura(id);
}

async function loadSura(id) {
  currentSura = id;
  window._loadedContextRange = null; // full sura load supersedes any prior direct-verse context window
  document.querySelectorAll('.sura-item').forEach(el => el.classList.remove('active'));
  const activeEl = document.getElementById('si-' + id);
  if (activeEl) activeEl.classList.add('active');

  const info = allSuras.find(s => (s.sura_id || s.id) === id);
  if (document.getElementById('gotoSura')) syncGotoSuraDisplay(id);
  document.getElementById('topArabic').textContent = ARABIC_NAMES[id] || info?.sura_name || '';
  document.getElementById('topEnglish').textContent = info?.sura_name_english || info?.sura_name_translated || info?.sura_name || '';
  document.getElementById('topMeta').innerHTML = `<span>${info?.number_of_ayas || ''} verses</span>`;
  // Record this sura visit in history — include the SPECIFIC verse the user
  // actually landed on (if any), so re-opening this entry returns to the
  // exact spot rather than always restarting at verse 1. Without this, a
  // label like "Surah 5 · 119 verses" (total count) looked like a verse
  // reference ("5:119") but always reopened at 5:1.
  // These are hoisted to function scope (not just this try-block) because
  // the reading-progress tracker further down reuses the same label/total
  // every time the user scrolls to a different verse in this sura.
  let _histSuraEnglish = '', _histSuraArabic = '', _histLabel = '', _histTotal = '';
  try {
    _histSuraEnglish = info?.sura_name_english || info?.sura_name_translated || info?.sura_name || ('Sura ' + id);
    _histSuraArabic = ARABIC_NAMES[id] || '';
    _histLabel = _histSuraArabic ? _histSuraArabic + ' · ' + _histSuraEnglish : _histSuraEnglish;
    _histTotal = info?.number_of_ayas || '';
    let targetAya = window._pendingHistAya || null;
    window._pendingHistAya = null;
    // Same defensive clamp as loadVerseContext: don't let a bad caller
    // (stale cross-reference, bad deep link, etc.) write an impossible
    // verse number like "Verse 250" into a 40-verse sura's history entry.
    if (targetAya && _histTotal && targetAya > _histTotal) targetAya = _histTotal;
    if (targetAya && targetAya < 1) targetAya = 1;
    const url = window.location.pathname + '?sura=' + id + (targetAya ? '&aya=' + targetAya : '');
    const sub = targetAya
      ? histRef(id, targetAya, _histTotal)
      : (_histTotal || '') + ' verses total';
    // Use the in-place updater (not qhistRecord) so opening the same sura
    // again — or later scrolling within it — collapses into ONE history
    // row for this sura instead of stacking a fresh entry every time.
    if (window.qhistUpdateVerseProgress) qhistUpdateVerseProgress(_histLabel, url, '📖', sub);
    else if (window.qhistRecord) qhistRecord(_histLabel, url, '📖', sub);
  } catch(e) {}
  document.getElementById('verseArea').innerHTML = `<div class="loading"><span class="spinner"></span>Loading verses...</div>`;

  try {
    const [ayas, translitData, arabicData, fallbackEnglishData] = await Promise.all([
      sbFetch('ayas', {
        select: 'sura_id,aya_number,arabic,aya_text,arabic_transliteration,english,tigrinya,tigrinya2,amharic,oromo,somali,german,urdu',
        sura_id: `eq.${id}`,
        order: 'aya_number'
      }),
      qhQuranApiSurah(id, 'en.transliteration'),
      qhQuranApiSurah(id, 'quran-uthmani'),
      qhQuranApiSurah(id, 'en.sahih')
    ]);

    // Languages that live in verse_translations (verse_key + lang) rather than
    // their own column on `ayas`. Fetched separately and merged in below.
    const VT_LANGS = { bn: 'bengali', ms: 'malay', es: 'spanish', zh: 'chinese', sw: 'swahili', ha: 'hausa', ti2: 'tigrinya2', sv: 'swedish', no: 'norwegian' };
    try {
      // A long Surah can contain > 1,000 rows across the supported languages.
      // Supabase/PostgREST often caps one response at 1,000 rows: paginate
      // deterministically so Swedish and other later rows are not lost.
      // Ask for exact verse keys (2:1, 2:2, ...) in parallel chunks of 100
      // verses. An exact key uses the table's primary key; the old
      // `like 2:*` filter scanned the whole index (about 1 s per page, and
      // up to 6 pages one after another for a long sura).
      const vtRows = [];
      const vtCount = Math.max(Number(info?.number_of_ayas || 0), ...ayas.map(a => Number(a.aya_number) || 0));
      const vtChunk = 100; // 100 verses x 9 languages stays under the 1,000-row cap
      const vtPages = [];
      for (let start = 1; start <= vtCount; start += vtChunk) {
        const keys = [];
        for (let n = start; n < start + vtChunk && n <= vtCount; n++) keys.push(`${id}:${n}`);
        vtPages.push(sbFetch('verse_translations', {
          select: 'verse_key,lang,text',
          verse_key: `in.(${keys.join(',')})`,
          lang: `in.(${Object.keys(VT_LANGS).join(',')})`,
          limit: 1000
        }));
      }
      (await Promise.all(vtPages)).forEach(page => { if (Array.isArray(page)) vtRows.push(...page); });
      const vtMap = {}; // aya_number -> { bengali: '...', malay: '...', ... }
      vtRows.forEach(r => {
        const parts = r.verse_key.split(':');
        if (parts[0] !== String(id)) return; // guard against loose "like" matches (e.g. sura 1 vs 10, 11...)
        const ayaNum = parts[1];
        (vtMap[ayaNum] = vtMap[ayaNum] || {})[VT_LANGS[r.lang]] = r.text;
      });
      ayas.forEach(a => {
        const extra = vtMap[String(a.aya_number)] || {};
        Object.values(VT_LANGS).forEach(field => { a[field] = extra[field] || a[field] || ''; });
      });
    } catch (e) {
      // Non-fatal: if this fetch fails, the sura still loads with its existing languages.
      ayas.forEach(a => { Object.values(VT_LANGS).forEach(field => { a[field] = a[field] || ''; }); });
    }
    // Merge transliteration and verified Arabic into ayas.
    // Important: never use English/Tigrinya translation as Arabic text.
    const translitMap = {};
    const arabicMap = {};
    const fallbackEnglishMap = {};
    translitData.forEach(a => { translitMap[a.numberInSurah] = a.text || ''; });
    arabicData.forEach(a => { arabicMap[a.numberInSurah] = a.text || ''; });
    fallbackEnglishData.forEach(a => { fallbackEnglishMap[a.numberInSurah] = a.text || ''; });

    // Defensive completeness repair: the metadata and canonical API agree on
    // each sura's verse count, but an incomplete public `ayas` table must not
    // silently hide a verse (observed for 109:6 on 2026-10-12). Fill only
    // genuinely missing verse numbers from the already fetched canonical
    // Arabic and Saheeh International fallback; never overwrite a stored row.
    const expectedAyaCount = Number(info?.number_of_ayas || 0);
    const storedAyaNumbers = new Set(ayas.map(a => Number(a.aya_number)));
    if (expectedAyaCount && ayas.length < expectedAyaCount) {
      for (let n = 1; n <= expectedAyaCount; n++) {
        if (storedAyaNumbers.has(n) || !arabicMap[n]) continue;
        ayas.push({
          sura_id: id,
          aya_number: n,
          arabic: arabicMap[n],
          aya_text: '',
          english: fallbackEnglishMap[n] || ''
        });
      }
      ayas.sort((a, b) => Number(a.aya_number) - Number(b.aya_number));
    }

    ayas.forEach(a => {
      a.arabic_transliteration = translitMap[a.aya_number] || '';
      a.verified_arabic = arabicMap[a.aya_number] || '';
      // The external Arabic/translit API prepends the Basmala to verse 1 of
      // every sura except 1 (Al-Fatiha, where it IS verse 1) and 9 (At-Tawbah,
      // which has none). The Basmala is shown separately as a banner, so remove
      // it here to stop it being glued onto the first verse.
      if (a.aya_number === 1 && id !== 1 && id !== 9) {
        a.verified_arabic = stripLeadingBasmala(a.verified_arabic);
        a.arabic = stripLeadingBasmala(a.arabic);
        a.arabic_transliteration = stripLeadingBasmalaTranslit(a.arabic_transliteration);
      }
      // Only set tigrinya from aya_text if no dedicated tigrinya translation exists
      if (!a.tigrinya) a.tigrinya = '';
    });
    const simpleRecitationChapterName = _simpleRecitationChapterName(id);
    const simpleRecitationChapterCount = ayas.length || info?.number_of_ayas || 0;
    document.getElementById('topMeta').innerHTML = `<span>${simpleRecitationChapterCount} verses</span> <button type="button" class="simple-recitation-chapter-btn" data-sura-id="${id}" onclick="playSimpleRecitationChapter(${id}, this)" title="Play all verses continuously" style="margin-left:8px;padding:4px 10px;border:1px solid #E8C97B;border-radius:6px;background:#FDF8EE;color:#7d5f14;cursor:pointer;font:inherit;font-size:13px;">▶ Play ${simpleRecitationChapterName}</button>`;
    _simpleRecitationResetPlaylist();
    renderVerses(ayas, id);
    if (window.qhSingleMode && window.qhSingleMode.active) window.qhSingleMode.render();
    applyLangState();
    setTimeout(qhObserveTabCounts, 200);
    setTimeout(restoreVerseHighlights, 100);
    // Keep the Activity History entry for this sura pointed at whichever
    // verse the user is actually reading, not frozen on wherever they
    // first landed. Small delay lets the freshly-rendered verse cards
    // settle into their layout before we start observing them.
    try {
      const totalForTracker = ayas.length || _histTotal || info?.number_of_ayas || 0;
      setTimeout(() => startVerseProgressTracker(id, _histLabel, totalForTracker), 150);
    } catch(e) {}
  } catch(e) {
    document.getElementById('verseArea').innerHTML = `<div class="error-box">⚠️ Failed to load sura ${id}. ${e.message}</div>`;
  }
}

/* ── Reading-progress tracker ──
   Watches the verse cards currently rendered in #verseArea and, whenever
   the user settles on a different verse (scrolling while reading), updates
   the sura's Activity History entry to name that specific verse — e.g.
   "Verse 42 · 107 verses total" instead of just the sura's total count. */
/* Clear, chapter:verse wording for history rows, e.g. "Sura 5 · Verse 37 of 120". */
function histRef(suraNum, aya, total){
  return 'Sura ' + suraNum + ' · Verse ' + aya + (total ? ' of ' + total : '');
}
let _verseProgressObserver = null;
let _verseProgressDebounceTimer = null;
let _verseProgressLastCommitted = null;
function startVerseProgressTracker(suraId, label, total) {
  if (_verseProgressObserver) { _verseProgressObserver.disconnect(); _verseProgressObserver = null; }
  _verseProgressLastCommitted = null;
  const area = document.getElementById('verseArea');
  if (!area || typeof IntersectionObserver === 'undefined') return;
  const cards = area.querySelectorAll('.verse-card[data-aya]');
  if (!cards.length) return;

  const commit = (ayaNum) => {
    if (!ayaNum || ayaNum === _verseProgressLastCommitted) return;
    if (currentSura !== suraId) return; // user has since navigated to a different sura
    _verseProgressLastCommitted = ayaNum;
    const url = window.location.pathname + '?sura=' + suraId + '&aya=' + ayaNum;
    const sub = histRef(suraId, ayaNum, total);
    if (window.qhistUpdateVerseProgress) qhistUpdateVerseProgress(label, url, '📖', sub);
  };

  _verseProgressObserver = new IntersectionObserver((entries) => {
    let best = null, bestRatio = 0;
    entries.forEach(en => {
      if (en.isIntersecting && en.intersectionRatio > bestRatio) { bestRatio = en.intersectionRatio; best = en.target; }
    });
    if (!best) return;
    const aya = parseInt(best.getAttribute('data-aya'), 10);
    if (!aya) return;
    // Debounce so a fast scroll-past doesn't fire a write for every verse
    // flying by — only the verse the user actually stops and reads.
    clearTimeout(_verseProgressDebounceTimer);
    _verseProgressDebounceTimer = setTimeout(() => commit(aya), 1200);
  }, { threshold: [0.25, 0.5, 0.75, 1.0] });

  cards.forEach(c => _verseProgressObserver.observe(c));
}

function containsArabicText(value) {
  return /[؀-ۿ]/.test(String(value || ''));
}

function stripLeadingBasmala(text){
  if(!text) return text;
  var t = String(text).replace(/^\uFEFF/, '');
  var D = '[\\u0610-\\u061A\\u064B-\\u0652\\u0653-\\u065F\\u0670\\u0640\\u06D6-\\u06ED\\u200C-\\u200F\\s]*';
  var A = '[\\u0627\\u0671\\u0622\\u0623\\u0625]';
  var re = new RegExp('^'+D+'\\u0628'+D+'\\u0633'+D+'\\u0645'+D+A+D+'\\u0644'+D+'\\u0644'+D+'\\u0647'+D+A+D+'\\u0644'+D+'\\u0631'+D+'\\u062D'+D+'\\u0645'+D+'\\u0646'+D+A+D+'\\u0644'+D+'\\u0631'+D+'\\u062D'+D+'\\u064A'+D+'\\u0645'+D, 'u');
  return t.replace(re, '').replace(/^[\s\u200C-\u200F]+/, '');
}
function stripLeadingBasmalaTranslit(text){
  if(!text) return text;
  var t = String(text).replace(/^\s+/, '');
  var re = /^\s*bism(?:i)?\s*(?:llahi?|allahi?)\s+a[lr]l?[-\s]?r+ah+mani?\s+a[lr]l?[-\s]?r+ah+[ie]+mi?[\s.,]+/iu;
  return t.replace(re, '').replace(/^\s+/, '');
}

function getSafeArabicText(aya) {
  const candidates = [
    aya.verified_arabic,
    aya.arabic,
    aya.arabic_text,
    aya.text_arabic,
    aya.uthmani,
    aya.arabic_warsh,
    aya.arabic_qalun,
    aya.arabic_duri,
    aya.arabic_shubah
  ];
  for (const value of candidates) {
    if (containsArabicText(value)) return value;
  }
  return '';
}

let CURRENT_AYAS = [];

// Populate visible tab counts without opening their large research panels.
const qhCountCache=new Map();
async function qhPrefetchTabCounts(card) {
 const sura=Number(card.dataset.sura),aya=Number(card.dataset.aya),key=sura+':'+aya;
 if(qhCountCache.has(key)) { const data=qhCountCache.get(key);if(data&&typeof data.then!=='function')qhApplyTabCounts(card,data);return; }
 const work=(async()=>{
  const tests=[
   ['tafsir','tafsir_entries',{sura:'eq.'+sura,aya:'eq.'+aya}],
   ['asbab','asbab_al_nuzul',{sura_id:'eq.'+sura,aya_number:'eq.'+aya}],
   ['hadith','hadith_connections',{sura_id:'eq.'+sura,aya_number:'eq.'+aya}],
   ['xref','thematic_cross_references_v2',{sura:'eq.'+sura,aya:'eq.'+aya}],
    ['xref_direct','cross_references',{source_surah:'eq.'+sura,source_ayah:'eq.'+aya}]
  ];
  const result={};
  await Promise.all(tests.map(async ([name,table,where])=>{
   try {
    const url=new URL(SUPABASE_URL+'/rest/v1/'+table);
    url.searchParams.set('select','id'); // count only: never read the large text columns
    for(const [k,v] of Object.entries(where))url.searchParams.set(k,v);
    const response=await fetch(url,{method:'HEAD',headers:{...HEADERS,Prefer:'count=exact'}});
    if(!response.ok)return;
    const range=response.headers.get('content-range')||'';
    const count=Number(range.split('/')[1]);
    if(Number.isFinite(count))result[name]=count;
   }catch(e){console.warn('Research count unavailable',name,e);}
  }));
  // The provisional count includes both sources; render time deduplicates.
  if(Number.isInteger(result.xref_direct)) result.xref=(result.xref||0)+result.xref_direct;
  delete result.xref_direct;
  return result;
 })();
 qhCountCache.set(key,work);
 try{const data=await work;qhCountCache.set(key,data);if(card.isConnected)qhApplyTabCounts(card,data);}
 catch(e){qhCountCache.delete(key);}
}
function qhApplyTabCounts(card,data){
 const names={tafsir:'Tafsir',asbab:'Asbāb',hadith:'Hadith',xref:'Cross-Refs'};
 for(const [key,label] of Object.entries(names)){
  if(!Number.isInteger(data[key]))continue;
  const id=(key==='xref'?'xref':key)+'-tab-'+card.dataset.aya;
  const tab=card.querySelector('[id="'+id+'"]');
  // Once a full panel loads, its own count is authoritative.
  if(tab && !card.classList.contains('open'))tab.textContent=label+' ('+data[key]+')';
 }
}
function qhObserveTabCounts(){
 if(!('IntersectionObserver' in window))return;
 if(window.qhResearchCountObserver)window.qhResearchCountObserver.disconnect();
 // Watch against the screen: on phones #verseArea grows to its full height, so using it as the root
 // marked every verse as visible and sent 5 count requests for each verse in the chapter at once.
 const observer=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting){observer.unobserve(entry.target);qhPrefetchTabCounts(entry.target);}})},{root:null,rootMargin:'180px 0px'});
 window.qhResearchCountObserver=observer;
 document.querySelectorAll('#verseArea .verse-card[data-sura][data-aya]').forEach(card=>observer.observe(card));
}

function renderVerses(ayas, suraId) {
  CURRENT_AYAS = ayas;
  const area = document.getElementById('verseArea');
  // Show Bismillah banner for all suras except:
  // Sura 1 (Al-Fatiha): aya 1 IS the Bismillah, shown as a verse
  // Sura 9 (At-Tawbah): the only sura without Bismillah
  const bismillah = (suraId !== 1 && suraId !== 9) ? `
    <div style="
      text-align:center;
      font-family:'Amiri','Scheherazade New',serif;
      font-size:clamp(18px,5vw,26px);
      color:#8B5E0A;
      background:linear-gradient(135deg,#FDF8EE 0%,#FBF0D0 100%);
      border:1px solid #E8C97B;
      border-radius:14px;
      padding:14px 18px;
      margin:0 0 14px 0;
      direction:rtl;
      line-height:2;
      letter-spacing:0.02em;
      box-shadow:0 1px 4px rgba(180,140,40,0.10);
    ">
      بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ
    </div>` : '';
  area.innerHTML = bismillah + ayas.map(aya => {
    const arabic = getSafeArabicText(aya);
    const english = aya.english || '';
    const tigrinya = aya.tigrinya || aya.aya_text || '';
    const tigrinya2 = aya.tigrinya2 || '';
    const amharic = aya.amharic || '';
    const oromo = aya.oromo || '';
    const somali = aya.somali || '';
    const bengali = aya.bengali || '';
    const malay = aya.malay || '';
    const spanish = aya.spanish || '';
    const chinese = aya.chinese || '';
    const swahili = aya.swahili || '';
    const hausa = aya.hausa || '';
    const swedish = aya.swedish || '';
    const norwegian = aya.norwegian || '';
    const translit = aya.arabic_transliteration || transliterateArabic(arabic);
    const suraDisplayName = SURA_DISPLAY_NAMES[suraId] || ('Sura ' + suraId);
    return `
    <div class="verse-card" id="vc-${aya.aya_number}" data-sura="${suraId}" data-aya="${aya.aya_number}">
      <div class="verse-top" onclick="toggleVerse(${aya.aya_number}, ${suraId}, this)">
        <div class="verse-num" data-ref="${suraId}:${aya.aya_number}" aria-label="${suraId} ${suraDisplayName} : ${aya.aya_number}">${suraId} ${suraDisplayName} : ${aya.aya_number}</div>
        <div class="verse-body">
          <div class="verse-actions" style="display:flex;gap:4px;justify-content:flex-end;margin-bottom:10px;flex-wrap:wrap;">
            <button onclick="event.stopPropagation();speakVerseSelected(${aya.aya_number},${suraId},this)" class="verse-tts-btn" aria-label="Read this verse aloud in the selected language" title="Read aloud in the selected language (device speech)">🔊</button>
            ${SIMPLE_RECITATION_VERSES.has(suraId + ':' + aya.aya_number) ? '<button type="button" class="simple-recitation-btn" onclick="event.stopPropagation();playSimpleRecitation(' + suraId + ',' + aya.aya_number + ',this)" aria-pressed="false" aria-label="Play plain audio for verse ' + suraId + ':' + aya.aya_number + '" title="Play plain recitation audio" style="background:#FDF8EE;border:1px solid #E8C97B;border-radius:6px;min-width:32px;height:30px;font-size:13px;cursor:pointer;padding:0 7px;flex:0 0 auto;color:#7d5f14;">▶</button>' : ''}
<input type="hidden" id="tts-lang-${aya.aya_number}" value="english">
            <div class="tts-language-control" role="group" aria-label="Choose the language for verse read-aloud" style="display:flex;align-items:center;gap:5px;flex:1 1 190px;min-width:150px;max-width:100%;">
              <span style="font-size:10px;color:#5f6f81;white-space:nowrap;flex:0 0 auto;">Read aloud in:</span>
              <div class="tts-lang-chips" role="group" aria-label="Read-aloud language choices" onclick="event.stopPropagation()" style="display:flex;gap:4px;overflow-x:auto;max-width:100%;-webkit-overflow-scrolling:touch;padding:2px 0;flex:1;min-width:0;">
                ${['english:English','arabic:عربي','translit:Translit','german:Deutsch','urdu:اردو','swedish:Svenska','norwegian:Norsk','amharic:አማርኛ','somali:Somali','tigrinya:ትግርኛ','oromo:Oromo'].map(function(pair){var parts=pair.split(':');var lk=parts[0];var ll=parts[1];return '<button type="button" class="tts-chip'+(lk==='english'?' active':'')+'" data-lang="'+lk+'" aria-label="Read aloud in '+ll+'" aria-pressed="'+(lk==='english'?'true':'false')+'" title="Read aloud in '+ll+'" onclick="event.stopPropagation();selectTtsLang('+aya.aya_number+',\''+lk+'\',this)" style="flex:0 0 auto;padding:3px 9px;border:1px solid #E8C97B;border-radius:12px;font-size:11px;background:'+(lk==='english'?'#886a1f':'#FDF8EE')+';color:'+(lk==='english'?'#fff':'#886a1f')+';cursor:pointer;white-space:nowrap;font-family:inherit;">'+ll+'</button>';}).join('')}
              </div>
            </div>
            <button id="bm-${aya.aya_number}" onclick="event.stopPropagation();toggleBookmark(${aya.aya_number},${suraId})" title="Bookmark" style="background:#FDF8EE;border:1px solid #E8C97B;border-radius:6px;width:32px;height:30px;font-size:14px;cursor:pointer;padding:0;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;">${isBookmarked(aya.aya_number,suraId)?'🔖':'🏷️'}</button>
            <button onclick="event.stopPropagation();showVerseHlPicker(${aya.aya_number},${suraId},this)" title="Highlight text" style="background:#FDF8EE;border:1px solid #E8C97B;border-radius:6px;width:32px;height:30px;font-size:14px;cursor:pointer;padding:0;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;">🖊</button>
            <button onclick="event.stopPropagation();openNote(${aya.aya_number},${suraId})" title="Add note" style="background:#FDF8EE;border:1px solid #E8C97B;border-radius:6px;width:32px;height:30px;font-size:14px;cursor:pointer;padding:0;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;">📝</button>
            <button id="copy-${aya.aya_number}" onclick="event.stopPropagation();copyVerse(${aya.aya_number},${suraId})" title="Copy visible languages" style="background:#FDF8EE;border:1px solid #E8C97B;border-radius:6px;width:32px;height:30px;font-size:14px;cursor:pointer;padding:0;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;">📋</button>
            
            <button onclick="event.stopPropagation();shareVerse(${aya.aya_number},${suraId})" title="Share verse" style="background:#FDF8EE;border:1px solid #E8C97B;border-radius:6px;width:32px;height:30px;font-size:14px;cursor:pointer;padding:0;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;">📤</button>
            <button onclick="event.stopPropagation();addVerseToPresentation(${aya.aya_number},${suraId})" title="Add to Presentation" data-sura="${suraId}" data-aya="${aya.aya_number}" style="background:#FDF8EE;border:1px solid #C9A85C;border-radius:6px;height:30px;padding:0 8px;font-size:11px;font-weight:700;cursor:pointer;flex-shrink:0;display:inline-flex;align-items:center;color:#7d5f14;font-family:Inconsolata,monospace;">＋</button>
            <button onclick="event.stopPropagation();openSocialCardMain(${suraId},${aya.aya_number})" title="Create social media card" style="background:#FDF8EE;border:1px solid #E8C97B;border-radius:6px;width:32px;height:30px;font-size:14px;cursor:pointer;padding:0;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;">📱</button>
            
            <button id="wbw-btn-${suraId}-${aya.aya_number}" onclick="event.stopPropagation();toggleWordByWord(${suraId},${aya.aya_number},this)" title="Switch Arabic to word-by-word study mode" class="wbw-toggle-btn">🔤 Words</button>
          </div>
          <div id="arabic-${suraId}-${aya.aya_number}" class="verse-arabic lang-arabic" data-raw-arabic="${escapeHtml(arabic)}" data-wbw="off" style="${!langState.arabic?'display:none':''}">${arabic}</div>
          ${translit ? `<div class="lang-translit" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.translit?'display:none':''}">
            <div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;">
              <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#A88840;text-transform:uppercase;font-style:normal;">Transliteration · ${suraId}:${aya.aya_number}</div>
            </div>
            <div style="font-size:15px;color:#1a1a1a;line-height:1.7;font-style:italic;letter-spacing:0.2px;font-weight:500;">${translit}</div>
          </div>` : ''}
          ${english ? `<div class="verse-english lang-english" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;font-style:normal;${!langState.english?'display:none':''}">
            <div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;">
              <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#1A6FA8;text-transform:uppercase;font-style:normal;">English · ${suraId}:${aya.aya_number}</div>
            </div>
            <div style="font-size:16px;color:#0d2840;line-height:1.7;font-weight:600;">${english}</div>
          </div>` : ''}
          ${tigrinya ? `<div class="verse-tigrinya lang-tigrinya" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.tigrinya?'display:none':''}">
            <div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;">
              <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#8B5A2B;text-transform:uppercase;font-style:normal;">Tigrinya · ትግርኛ · ${suraId}:${aya.aya_number}</div>
            </div>
            <div style="font-size:15px;color:#1A1A1A;line-height:1.75;font-weight:700;font-family:'Noto Sans Ethiopic',sans-serif;">${tigrinya}</div>
          </div>` : ''}
          ${tigrinya2 ? `<div class="verse-tigrinya2 lang-tigrinya2" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.tigrinya2?'display:none':''}">
            <div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;">
              <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#7A5C2B;text-transform:uppercase;font-style:normal;">Tigrinya Tafsīr · ትግርኛ ተፍሲር · ${suraId}:${aya.aya_number}</div>
            </div>
            <div style="font-size:15px;color:#333;line-height:1.9;font-family:'Noto Sans Ethiopic',sans-serif;">${tigrinya2}</div>
          </div>` : ''}
          ${amharic ? `<div class="lang-amharic" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.amharic?'display:none':''}">
            <div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;">
              <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#5C7A3A;text-transform:uppercase;font-style:normal;">Amharic · አማርኛ · ${suraId}:${aya.aya_number}</div>
            </div>
            <div style="font-size:15px;color:#2D5A1A;line-height:1.75;font-weight:600;">${amharic}</div>
          </div>` : ''}
          ${oromo ? `<div class="lang-oromo" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.oromo?'display:none':''}">
            <div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;">
              <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#7A4F2B;text-transform:uppercase;font-style:normal;">Afaan Oromoo · ${suraId}:${aya.aya_number}</div>
            </div>
            <div style="font-size:15px;color:#7A3A14;line-height:1.7;font-weight:600;">${escapeHtml(oromo)}</div>
          </div>` : ''}
          ${somali ? `<div class="lang-somali" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.somali?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#2F5C7A;text-transform:uppercase;">Soomaali · ${suraId}:${aya.aya_number}</div></div><div style="font-size:15px;color:#1A4570;line-height:1.7;font-weight:600;">${escapeHtml(somali)}</div></div>` : ''}
          ${aya.german ? `<div class="lang-german" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.german?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#333;text-transform:uppercase;">Deutsch · ${suraId}:${aya.aya_number}</div></div><div style="font-size:15px;color:#222;line-height:1.7;font-weight:600;">${escapeHtml(aya.german)}</div></div>` : ''}
          ${aya.urdu ? `<div class="lang-urdu" style="margin-top:14px;padding-bottom:0;${!langState.urdu?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#2D6A4F;text-transform:uppercase;">Urdu · اردو · ${suraId}:${aya.aya_number}</div></div><div style="font-size:16px;color:#1A3A2A;line-height:2;font-weight:600;direction:rtl;text-align:right;">${escapeHtml(aya.urdu)}</div></div>` : ''}
          ${bengali ? `<div class="lang-bengali" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.bengali?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#2B6E5C;text-transform:uppercase;">Bengali · বাংলা · ${suraId}:${aya.aya_number}</div></div><div style="font-size:15px;color:#1A4A3E;line-height:1.75;font-weight:600;">${escapeHtml(bengali)}</div></div>` : ''}
          ${malay ? `<div class="lang-malay" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.malay?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#7A3B69;text-transform:uppercase;">Malay · Bahasa Melayu · ${suraId}:${aya.aya_number}</div></div><div style="font-size:15px;color:#5A2B4E;line-height:1.7;font-weight:600;">${escapeHtml(malay)}</div></div>` : ''}
          ${spanish ? `<div class="lang-spanish" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.spanish?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#A83240;text-transform:uppercase;">Español · ${suraId}:${aya.aya_number}</div></div><div style="font-size:15px;color:#7A2028;line-height:1.7;font-weight:600;">${escapeHtml(spanish)}</div></div>` : ''}
          ${chinese ? `<div class="lang-chinese" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.chinese?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#B8860B;text-transform:uppercase;">中文 · ${suraId}:${aya.aya_number}</div></div><div style="font-size:16px;color:#5A4200;line-height:1.9;font-weight:600;">${escapeHtml(chinese)}</div></div>` : ''}
          ${swahili ? `<div class="lang-swahili" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.swahili?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#4A7A2B;text-transform:uppercase;">Kiswahili · ${suraId}:${aya.aya_number}</div></div><div style="font-size:15px;color:#345A1A;line-height:1.7;font-weight:600;">${escapeHtml(swahili)}</div></div>` : ''}
          ${hausa ? `<div class="lang-hausa" style="margin-top:14px;padding-bottom:0;${!langState.hausa?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#2B5A7A;text-transform:uppercase;">Hausa · ${suraId}:${aya.aya_number}</div></div><div style="font-size:15px;color:#1A3E56;line-height:1.7;font-weight:600;">${escapeHtml(hausa)}</div></div>` : ''}
          ${swedish ? `<div class="lang-swedish" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.swedish?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#3A5A8B;text-transform:uppercase;">Svenska · ${suraId}:${aya.aya_number}</div></div><div style="font-size:15px;color:#14213d;line-height:1.7;font-weight:600;">${escapeHtml(swedish)}</div></div>` : ''}
          ${norwegian ? `<div class="lang-norwegian" style="margin-top:14px;padding-bottom:12px;border-bottom:1px solid #E8DDC0;${!langState.norwegian?'display:none':''}"><div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;"><div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#8B3A3A;text-transform:uppercase;">Norsk · ${suraId}:${aya.aya_number}</div></div><div style="font-size:15px;color:#3d1414;line-height:1.7;font-weight:600;">${escapeHtml(norwegian)}</div></div>` : ''}
        </div>
        <button class="expand-btn">▼ Study</button>
      </div>
      <div class="verse-detail">
        <div class="tab-bar">
          <div id="depth-badge-${aya.aya_number}" style="display:none;padding:2px 8px;background:#FDF5DE;border:1px solid #E8C97B;border-radius:10px;font-size:10px;color:#7d5f14;font-weight:700;margin-bottom:6px;cursor:pointer;" title="Research depth" onclick="showDepthDetail(${aya.aya_number})"></div>
          <button class="tab-btn active" onclick="switchTab(${aya.aya_number},'details',this)">📋 Summary</button>
          <button class="tab-btn qh-discuss-tab" id="discussion-tab-${suraId}-${aya.aya_number}" onclick="event.stopPropagation();switchTab(${aya.aya_number},'discussion',this);qhOpenVerseDiscussion(${suraId},${aya.aya_number})">💬 Discuss</button>
          <button class="tab-btn" id="tafsir-tab-${aya.aya_number}" onclick="switchTab(${aya.aya_number},'tafsir',this)">📚 Tafsir</button>
          <button class="tab-btn" id="asbab-tab-${aya.aya_number}" onclick="switchTab(${aya.aya_number},'asbab',this)">🕰 Asbāb</button>
          <button class="tab-btn" id="hadith-tab-${aya.aya_number}" onclick="switchTab(${aya.aya_number},'hadith',this)">📿 Hadith</button>
          <button class="tab-btn" onclick="switchTab(${aya.aya_number},'riwayat',this);loadQiraatPanel(${suraId},${aya.aya_number})">📖 Riwayat</button>
          <button class="tab-btn" id="xref-tab-${aya.aya_number}" onclick="switchTab(${aya.aya_number},'xrefs',this)">🔗 Cross-Refs</button>
          <button class="tab-btn" onclick="switchTab(${aya.aya_number},'audio',this);initAudioPanel(${aya.aya_number},${suraId})">🎧 Audio</button>
          <button class="tab-btn" id="fiqh-tab-${aya.aya_number}" onclick="switchTab(${aya.aya_number},'fiqh',this);loadFiqhPanel(${aya.aya_number},${suraId})">⚖️ Fiqh</button>
          <button class="tab-btn" id="ancient-tab-${aya.aya_number}" onclick="switchTab(${aya.aya_number},'ancient',this);loadAncientPanel(${aya.aya_number},${suraId})">🏛 Sources</button>
          <button class="tab-btn" onclick="switchTab(${aya.aya_number},'ai',this);generateStructuredAnalysis(${suraId},${aya.aya_number},english,arabic)">🧠 Analysis</button>
        </div>
        <div class="tab-panel active" id="tp-${aya.aya_number}-details">
          <div class="loading" style="padding:20px;font-size:13px">Loading summary...</div>
        </div>
        <div class="tab-panel" id="tp-${aya.aya_number}-tafsir">
          <div class="loading" style="padding:20px;font-size:13px"><span class="spinner"></span>Loading tafsir...</div>
        </div>
        <div class="tab-panel" id="tp-${aya.aya_number}-asbab">
          <div class="loading" style="padding:20px;font-size:13px"><span class="spinner"></span>Loading asbāb al-nuzūl...</div>
        </div>
        <div class="tab-panel" id="tp-${aya.aya_number}-hadith">
          <div class="loading" style="padding:20px;font-size:13px"><span class="spinner"></span>Loading hadith connections...</div>
        </div>
        <div class="tab-panel" id="tp-${aya.aya_number}-riwayat" data-rwa-lazy="1">
          <div class="loading" style="padding:20px;font-size:13px"><span class="spinner"></span>Loading riwayat...</div>
        </div>
        <div class="tab-panel" id="tp-${aya.aya_number}-fiqh">
          <div id="fiqh-panel-${aya.aya_number}" style="padding:14px 16px;">
            <div style="color:#BBB;font-style:italic;font-size:13px;">Loading Fiqh rulings...</div>
          </div>
        </div>
        <div class="tab-panel" id="tp-${aya.aya_number}-ancient">
          <div id="ancient-panel-${aya.aya_number}" style="padding:14px 16px;">
            <div style="color:#BBB;font-style:italic;font-size:13px;">Loading ancient sources...</div>
          </div>
        </div>
        <div class="tab-panel" id="tp-${aya.aya_number}-xrefs">
          <div class="loading" style="padding:20px;font-size:13px"><span class="spinner"></span>Loading cross-references...</div>
        </div>
        <div class="tab-panel" id="tp-${aya.aya_number}-audio">
          <div id="audio-panel-${aya.aya_number}" style="padding:14px 16px;">
            <div style="color:#BBB;font-style:italic;font-size:13px;text-align:center;padding:20px;">Tap the 🎧 Audio tab to load the player.</div>
          </div>
        </div>
        <div class="tab-panel" id="tp-${aya.aya_number}-discussion"><div class="qh-discussion-mount"></div></div>
        <div class="tab-panel" id="tp-${aya.aya_number}-ai">
          ${buildAIPanel(aya.aya_number, arabic, english, tigrinya)}
        </div>
      </div>
    </div>`;
  }).join('');
}

async function toggleVerse(num, suraId, el) {
  const card = document.getElementById('vc-' + num);
  const isOpen = card.classList.contains('open');
  const btn = el.querySelector('.expand-btn');
  if (isOpen) {
    card.classList.remove('open');
    btn.textContent = '▼ Study';
    return;
  }
  card.classList.add('open');
  btn.textContent = '▲ Close';

  // Load details (quick summary)
  const detailPanel = document.getElementById(`tp-${num}-details`);
  if (detailPanel.querySelector('.loading')) {
    try {
      const rows = await sbFetch('ayas', {
        select: 'id,sura_id,aya_number,arabic,aya_text,arabic_transliteration,english,tigrinya,tigrinya2,amharic',
        sura_id: `eq.${suraId}`,
        aya_number: `eq.${num}`
      });
      const aya = rows[0] || {};
      let html = '';
      // TEXT BREAKS indicator — show first if this verse has a known tension
      const tensionBadge = buildTensionBadge(suraId, num);
      if (tensionBadge) html += tensionBadge;
      if (aya.english) html += `<div class="info-box"><div class="info-label">Meaning</div>${escapeHtml(aya.english)}</div>`;
      if (aya.tigrinya) html += `<div class="info-box"><div class="info-label">ትግርኛ</div>${escapeHtml(aya.tigrinya)}</div>`;
      if (aya.amharic) html += `<div class="info-box"><div class="info-label">አማርኛ</div>${escapeHtml(aya.amharic)}</div>`;
      html += `<div style="font-size:12px;color:#8B7355;padding:10px 14px;font-style:italic;">Open <b>Tafsir</b>, <b>Asbāb</b>, <b>Hadith</b>, or <b>Riwayat</b> tabs for scholarly detail.</div>`;
      detailPanel.innerHTML = html;
    } catch {
      detailPanel.innerHTML = `<div style="color:#BBB;font-style:italic;font-size:13px;padding:20px;text-align:center">Could not load summary.</div>`;
    }
  }

  // The canonical loader below owns Cross-Refs; do not race another renderer.
  // Load Cross-References
  loadCrossReferences(suraId, num);
  // Load AI Analysis (stored DB data)
  loadAIAnalysis(suraId, num);
  // Load tafsir (table first, AI fallback)
  loadTafsirPanel(suraId, num);
  // Load Fiqh rulings
  loadFiqhPanel(num, suraId);
  // Load asbab al-nuzul
  loadAsbabPanel(suraId, num);
  // Load hadith connections
  loadHadithPanel(suraId, num);
  // Load research depth badge
  loadDepthBadge(suraId, num);
  // Load per-verse sira context into Asbab panel
  loadVerseSliraContext(suraId, num);
  // Load qiraat variants into Riwayat panel
  loadVerseQiraat(suraId, num);
  loadRiwayatPanel(suraId, num);
}

/* Sources tab: fail clearly when a verse has no verified ancient-source index.
   Related scholarly materials remain accessible through the existing tabs. */
async function loadAncientPanel(num, suraId) {
  const box = document.getElementById('ancient-panel-' + num);
  const card = document.getElementById('vc-' + num);
  if (!box || !card || Number(card.dataset.sura) !== Number(suraId)) return;
  if (box.dataset.loaded === 'true' || box.dataset.loading === 'true') return;
  box.dataset.loading = 'true';
  box.replaceChildren();

  const wrap = document.createElement('section');
  wrap.style.cssText = 'max-width:70ch;margin:0 auto;font:400 clamp(17px,1.2vw,20px)/1.75 Georgia,serif;color:inherit;text-align:left';
  const add = (parent, tag, value, css) => {
    const node = document.createElement(tag);
    node.textContent = value;
    if (css) node.style.cssText = css;
    parent.appendChild(node);
    return node;
  };
  add(wrap, 'h3', 'Historical sources — Qur’an ' + suraId + ':' + num,
    'font:600 21px/1.4 system-ui,sans-serif;margin:0 0 12px');
  const status = add(wrap, 'p', 'Retrieving verified primary-source references…',
    'margin:0 0 16px;color:inherit');
  box.appendChild(wrap);

  try {
    const rows = await sbFetch('qh_verified_verse_story_sources', {
      select: 'ancient_source_id,sura,aya,source_title,tradition,approx_date,source_locator,source_edition,reference_link,relationship_kind,parallel_summary,similarity_note,difference_note,verification_note,story_id',
      sura: 'eq.' + Number(suraId), aya: 'eq.' + Number(num), order: 'ancient_source_id', limit: '60'
    });
    if (!Array.isArray(rows)) throw new Error('Unexpected sources response');
    status.remove();
    // A single witness may appear in several story dossiers. Render the
    // historical record once and provide all of its relevant dossier links.
    const grouped = new Map();
    rows.forEach(item => {
      const key = String(item.ancient_source_id);
      if (!grouped.has(key)) grouped.set(key, { ...item, story_ids: [] });
      if (item.story_id != null) {
        const ids = grouped.get(key).story_ids;
        if (!ids.some(id => String(id) === String(item.story_id))) ids.push(item.story_id);
      }
    });
    const unique = Array.from(grouped.values());
    if (!unique.length) add(wrap, 'p',
      'No independently verified earlier-text association is currently catalogued for this āyah. This is a gap in the catalogue, not evidence that no historical parallels exist.',
      'margin:0 0 15px');

    unique.forEach(item => {
      const entry = document.createElement('article');
      entry.style.cssText = 'padding:16px 0;border-top:1px solid #b8b8b855';
      add(entry, 'h4', item.source_title || 'Untitled historical witness',
        'font:600 19px/1.45 system-ui,sans-serif;margin:0 0 6px');
      const meta = [item.tradition, item.approx_date, item.source_locator].filter(Boolean).join(' · ');
      if (meta) add(entry, 'p', meta, 'font:400 14px/1.6 system-ui,sans-serif;opacity:.85;margin:0 0 8px');
      if (item.relationship_kind) add(entry, 'p', 'Relationship: ' + item.relationship_kind,
        'font:600 15px/1.6 system-ui,sans-serif;margin:0 0 8px');
      if (item.parallel_summary) add(entry, 'p', item.parallel_summary, 'margin:0 0 10px');
      if (item.similarity_note) add(entry, 'p', 'Parallel: ' + item.similarity_note, 'margin:0 0 10px');
      if (item.difference_note) add(entry, 'p', 'Difference: ' + item.difference_note, 'margin:0 0 10px');
      if (item.source_edition) add(entry, 'p', 'Edition: ' + item.source_edition,
        'font:400 14px/1.6 system-ui,sans-serif;margin:0 0 8px');
      if (item.reference_link) {
        try {
          const url = new URL(item.reference_link);
          if (url.protocol === 'https:' || url.protocol === 'http:') {
            const link = add(entry, 'a', 'Examine the referenced source',
              'font:600 15px/1.6 system-ui,sans-serif;text-decoration:underline');
            link.href = url.href; link.target = '_blank'; link.rel = 'noopener noreferrer';
          }
        } catch (_) { /* Never render malformed external links. */ }
      }
      item.story_ids.forEach((storyId, index) => {
        const story = add(entry, 'a', item.story_ids.length > 1
          ? 'Explore related story dossier ' + (index + 1)
          : 'Explore related story dossier',
          'display:block;font:600 15px/1.7 system-ui,sans-serif;text-decoration:underline;margin-top:8px');
        story.href = '/stories.html?story=' + encodeURIComponent(storyId);
      });
      wrap.appendChild(entry);
    });
    add(wrap, 'p',
      'Source associations represent documented textual relationships, not proof of direct literary dependence.',
      'font:400 14px/1.7 system-ui,sans-serif;opacity:.8;margin:18px 0');
    box.dataset.loaded = 'true';
  } catch (error) {
    status.textContent = 'Historical sources could not be retrieved. Please retry.';
    console.error('Sources catalogue retrieval failed', error);
    const retry = add(wrap, 'button', 'Retry Sources',
      'border:1px solid currentColor;background:transparent;color:inherit;padding:8px 12px;border-radius:6px;cursor:pointer');
    retry.type = 'button';
    retry.onclick = () => { retry.remove(); box.dataset.loading = ''; loadAncientPanel(num, suraId); };
  } finally {
    box.dataset.loading = '';
  }
}

function switchTab(num, tab, btn) {
  const card = document.getElementById('vc-' + num);
  if (!card) return;
  const panel = document.getElementById('tp-' + num + '-' + tab);
  if (!panel) return;
  const sameOpenTab = card.classList.contains('open') && panel.classList.contains('active') && btn.classList.contains('active');
  // The first Summary is highlighted by default, but must not count as open
  // until the asynchronous content loading has been started.
  if (sameOpenTab) {
    card.classList.remove('open');
    const expand = card.querySelector('.expand-btn');
    if (expand) expand.textContent = '▼ Study';
    return;
  }
  // Opening from the always-visible tab bar must run the SAME data
  // loaders as clicking Study, not merely reveal a loading placeholder.
  if (!card.classList.contains('open')) {
    const top = card.querySelector('.verse-top');
    if (top && typeof toggleVerse === 'function') {
      const load = toggleVerse(num, Number(card.dataset.sura) || currentSura, top);
      if (load && typeof load.catch === 'function') load.catch(err => { console.error('Verse research load failed', err); panel.textContent = 'Unable to load research. Tap again to retry.'; });
    }
    else card.classList.add('open');
  }
  card.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  try { const bar = btn && btn.closest('.tab-bar'); if (bar && bar.scrollWidth > bar.clientWidth) { const l = btn.offsetLeft - bar.offsetLeft; if (l < bar.scrollLeft || l + btn.offsetWidth > bar.scrollLeft + bar.clientWidth) bar.scrollTo({ left: Math.max(0, l - 12), behavior: 'smooth' }); } } catch (_) {}
  card.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  btn.classList.add('active');
  panel.classList.add('active');
  if (tab === 'riwayat' && panel.dataset.rwaLazy === '1') {
    delete panel.dataset.rwaLazy;
    qhOpenRiwayatPanel(panel, Number(card.dataset.sura) || currentSura, Number(num));
  } else if (tab === 'riwayat' && panel.dataset.rwaPending === '1') {
    delete panel.dataset.rwaPending;
    applyRiwayatClassifications(Number(card.dataset.sura) || currentSura, Number(num));
  }
  const expand = card.querySelector('.expand-btn');
  if (expand) expand.textContent = '▲ Close';
}

// ============================================================
// RIWAYAT DIFF HIGHLIGHTING (v2 — diacritic-aware)
// ============================================================
// Strips Arabic diacritics + minor orthographic variants before
// comparing, so only REAL consonantal / lexical differences get
// highlighted. Diacritic-only differences (fatha vs kasra, etc.)
// are no longer flagged because they don't change the underlying
// rasm (consonantal skeleton).
//
// Removes: fatha, kasra, damma, sukun, shadda, tanwins, maddah,
// hamzah-above markers, alif-superscript, and similar marks.
// Normalizes: alif variants (أ إ آ ا → ا), alif maqsura (ى → ي),
// ta marbuta (ة → ه) for fairness in comparison.
// ============================================================

// Two diacritics regexes:
// DISPLAY: strips everything including superscript alif U+0670 (used for charDiff display)
// COMPARE: preserves U+0670 superscript alif — it marks consonantal length differences
//          e.g. مَٰلِكِ (Maalik/Owner) vs مَلِكِ (Malik/King) differ ONLY by U+0670
const ARABIC_DIACRITICS_RE         = /[\u064B-\u065F\u0670\u0610-\u061A\u06D6-\u06ED\u08D3-\u08FF]/g;
const ARABIC_DIACRITICS_COMPARE_RE = /[\u064B-\u065F\u0610-\u061A\u06D6-\u06ED\u08D3-\u08FF]/g;
// Non-global version for .test() calls — avoids lastIndex state corruption bug
const ARABIC_DIACRITICS_TEST_RE    = /[\u064B-\u065F\u0670\u0610-\u061A\u06D6-\u06ED\u08D3-\u08FF]/;

function stripDiacritics(word) {
  // For DISPLAY: strips everything including superscript alif
  if (!word) return '';
  ARABIC_DIACRITICS_RE.lastIndex = 0;
  return word
    .replace(ARABIC_DIACRITICS_RE, '')   // remove all harakat/tashkeel
    .replace(/ـ/g, '')                    // tatweel
    .replace(/[\u200C-\u200F\u202A-\u202E\u200B]/g, ''); // bidi/zero-width marks
}

function stripDiacriticsForCompare(word) {
  // For COMPARISON: preserves U+0670 superscript alif (consonantal length marker)
  // This ensures مَٰلِكِ (Maalik) ≠ مَلِكِ (Malik) in rasm comparison
  if (!word) return '';
  ARABIC_DIACRITICS_COMPARE_RE.lastIndex = 0;
  return word
    .replace(ARABIC_DIACRITICS_COMPARE_RE, '') // keep U+0670
    .replace(/ـ/g, '')
    .replace(/[\u200C-\u200F\u202A-\u202E\u200B]/g, '');
}

function normalizeForCompare(word) {
  // Aggressive normalization for "is this the same letter?" question
  // Used only for diff detection, NOT for display.
  let s = stripDiacriticsForCompare(word); // use compare version — preserves U+0670
  // Step 1: collapse multi-char alif-hamza sequences to bare alif.
  // ء + ا  → ا   (hamza followed by alif)
  // ا + ء  → ا   (alif followed by hamza)
  // These are orthographic variants of آ in older mushaf conventions.
  s = s.replace(/ءا/g, 'ا').replace(/اء/g, 'ا');
  // Step 2: normalize remaining alif/ya/ta variants
  s = s.replace(/[آأإٱٲٳ]/g, 'ا')   // all alif variants → bare alif
       .replace(/ى/g, 'ي')          // alif maqsura → ya
       .replace(/ة/g, 'ه')          // ta marbuta → ha
       .replace(/ء/g, '');          // standalone hamza → drop (keeps consonants matching)
  return s;
}

// True if the consonantal skeleton (rasm) is identical
function rasmEqual(a, b) {
  return normalizeForCompare(a) === normalizeForCompare(b);
}

// ============================================================
// CHARACTER-LEVEL DIFF (Longest Common Subsequence)
// ============================================================
// Given a "primary" word and a "reference" word, returns the
// primary word's chars marked with which ones are "extra"
// (i.e. not part of the LCS with the reference). The marked
// chars get colored red in the rendered output, making the
// specific letter difference instantly visible.
//
// Example: charDiff('يخادعون', 'يخدعون')
//   -> [{c:'ي',extra:false}, {c:'خ',extra:false},
//       {c:'ا',extra:true },  {c:'د',extra:false},
//       {c:'ع',extra:false}, {c:'و',extra:false},
//       {c:'ن',extra:false}]
// ============================================================

function lcsLengthGrid(a, b) {
  const m = a.length, n = b.length;
  const dp = Array.from({ length: m + 1 }, () => new Int32Array(n + 1));
  for (let i = 1; i <= m; i++) {
    for (let j = 1; j <= n; j++) {
      dp[i][j] = (a[i-1] === b[j-1])
        ? dp[i-1][j-1] + 1
        : Math.max(dp[i-1][j], dp[i][j-1]);
    }
  }
  return dp;
}

function charDiff(primary, reference) {
  // Use compare-strip (keeps U+0670 superscript alif) so that
  // مَٰلِكِ (Maalik) vs مَلِكِ (Malik) shows ٰ as extra/different.
  const p = stripDiacriticsForCompare(primary).split('');
  const r = stripDiacriticsForCompare(reference).split('');
  if (!p.length) return [];
  if (!r.length) return p.map(c => ({ c, extra: true }));

  // Normalize alif variants for comparison (so أ matches ا) without
  // changing what we actually display.
  const normChar = (ch) => {
    return ch.replace(/[آأإٱٲٳ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
  };
  const pNorm = p.map(normChar);
  const rNorm = r.map(normChar);

  // Walk the LCS dp grid backwards to identify matched chars in p
  const dp = lcsLengthGrid(pNorm, rNorm);
  const matched = new Array(p.length).fill(false);
  let i = pNorm.length, j = rNorm.length;
  while (i > 0 && j > 0) {
    if (pNorm[i-1] === rNorm[j-1]) {
      matched[i-1] = true;
      i--; j--;
    } else if (dp[i-1][j] >= dp[i][j-1]) {
      i--;
    } else {
      j--;
    }
  }

  // Build diff array — but we want to display the ORIGINAL chars
  // (with diacritics), not the stripped ones. So we re-walk the
  // original word, re-applying diacritics to the right positions.
  const out = [];
  let stripIdx = 0;
  for (const ch of primary.split('')) {
    if (ARABIC_DIACRITICS_TEST_RE.test(ch) || ch === 'ـ') {
      // Diacritic / tatweel — attach to the previous letter's status
      out.push({ c: ch, extra: out.length ? out[out.length - 1].extra : false });
      ARABIC_DIACRITICS_RE.lastIndex = 0; // reset state of /g regex test
    } else {
      out.push({ c: ch, extra: !matched[stripIdx] });
      stripIdx++;
    }
  }
  return out;
}

function renderWordWithLetterDiff(primary, reference, baseClass) {
  // Neutral chip (baseClass = 'rw-diff'); differing letters get a dotted
  // dark-gold underline instead of red, per updated legend.
  const diff = charDiff(primary, reference);
  if (!diff.length) return '';
  const inner = diff.map(d => {
    if (d.extra) {
      return `<span style="color:#B91C1C;font-weight:800;">${d.c}</span>`;
    }
    return d.c;
  }).join('');
  return inner;
}

// Pick the best "reference" word for a given riwayat — the most common
// alternative form among the OTHER three readings. This gives the cleanest
// letter-diff (showing what's unique to this riwayat).
function pickReference(thisWord, otherWords) {
  const candidates = otherWords.filter(w => w && !rasmEqual(w, thisWord));
  if (!candidates.length) return otherWords.find(w => w) || '';
  // Prefer the one with the smallest stripped length difference
  candidates.sort((a, b) => Math.abs(a.length - thisWord.length) - Math.abs(b.length - thisWord.length));
  return candidates[0];
}

function highlightDiffs(hafs, warsh, qalun, duri, shubah, suraId, ayaNum, soosi='', bazzi='', qumbul='') {
  // Rejoin stray single-letter / diacritic-only tokens onto the preceding
  // word before splitting on whitespace — otherwise a detached letter or a
  // waqf mark (e.g. a lone ى or a standalone ۛ) shifts word-position
  // alignment and makes two readings of the SAME word look like a split.
  const toks = (s) => {
    const raw = (s || '').split(/\s+/).filter(Boolean);
    const out = [];
    for (const t of raw) {
      const lettersOnly = t.replace(/[\u064B-\u065F\u0670\u06D6-\u06ED]/g, '');
      if (out.length && lettersOnly.length <= 1) {
        out[out.length - 1] = out[out.length - 1] + t;
      } else {
        out.push(t);
      }
    }
    return out;
  };

  const hafsW   = toks(hafs);
  const warshW  = toks(warsh);
  const qalunW  = toks(qalun);
  const duriW   = toks(duri);
  const shubahW = toks(shubah);
  const soosiW  = toks(soosi);
  const bazziW  = toks(bazzi);
  const qumbulW = toks(qumbul);

  const maxLen = Math.max(hafsW.length, warshW.length, qalunW.length, duriW.length, shubahW.length, soosiW.length, bazziW.length, qumbulW.length);
  let hafsHtml='', warshHtml='', qalunHtml='', duriHtml='', shubahHtml='', soosiHtml='', bazziHtml='', qumbulHtml='';

  for (let i = 0; i < maxLen; i++) {
    const hw = hafsW[i]||'', ww = warshW[i]||'', qw = qalunW[i]||'';
    const dw = duriW[i]||'',  sw = shubahW[i]||'';
    const oow = soosiW[i]||'', bw = bazziW[i]||'', kw = qumbulW[i]||'';

    const present = [hw,ww,qw,dw,sw,oow,bw,kw].filter(Boolean);
    const allSame = present.every(w => rasmEqual(w, present[0]));

    if (allSame) {
      hafsHtml+=hw+' '; warshHtml+=ww+' '; qalunHtml+=qw+' ';
      duriHtml+=dw+' '; shubahHtml+=sw+' ';
      soosiHtml+=oow+' '; bazziHtml+=bw+' '; qumbulHtml+=kw+' ';
    } else {
      const onClickArgs = `${suraId},${ayaNum},${i},'${hw.replace(/'/g,"\\'")}','${ww.replace(/'/g,"\\'")}','${qw.replace(/'/g,"\\'")}','${dw.replace(/'/g,"\\'")}','${sw.replace(/'/g,"\\'")}'`;
      const dataAttr = `data-rwa-pos="${suraId}-${ayaNum}-${i}"`;

      // Every reading is compared ONLY against Ḥafṣ (the baseline), not
      // against each other — matches the stated legend.
      const neq = (a, b) => a && b && !rasmEqual(a, b);
      const hDiff  = neq(hw,ww)||neq(hw,qw)||neq(hw,dw)||neq(hw,sw)||neq(hw,oow)||neq(hw,bw)||neq(hw,kw);
      const wDiff  = neq(ww,hw);
      const qDiff  = neq(qw,hw);
      const dDiff  = neq(dw,hw);
      const sDiff  = neq(sw,hw);
      const ooDiff = oow && neq(oow,hw);
      const bDiff  = bw  && neq(bw,hw);
      const kDiff  = kw  && neq(kw,hw);

      // Whole-word-different detection via LCS letter-overlap ratio against
      // Hafs; below 0.5 shared letters, mark bold + thick underline.
      const letterRatio = (a, b) => {
        const A = (a||'').replace(/[\u064B-\u065F\u0670\u06D6-\u06ED]/g, '');
        const B = (b||'').replace(/[\u064B-\u065F\u0670\u06D6-\u06ED]/g, '');
        if (!A || !B) return 1;
        const m = A.length, n = B.length;
        const dp = Array.from({length: m+1}, () => new Array(n+1).fill(0));
        for (let x = 1; x <= m; x++) {
          for (let y = 1; y <= n; y++) {
            dp[x][y] = A[x-1] === B[y-1] ? dp[x-1][y-1] + 1 : Math.max(dp[x-1][y], dp[x][y-1]);
          }
        }
        return dp[m][n] / Math.max(m, n);
      };

      const wrap = (word, isDiff, refWord) => {
        if (!isDiff) return word+' ';
        const inner = renderWordWithLetterDiff(word, refWord, 'rw-diff') || word;
        const totalCls = letterRatio(word, refWord) < 0.5 ? ' rw-total' : '';
        return `<span class="rw-diff word-variant${totalCls}" ${dataAttr} onclick="explainWord(${onClickArgs})" title="Click for analysis">${inner}</span> `;
      };

      hafsHtml   += wrap(hw,  hDiff,  present.find(w => w !== hw) || hw);
      warshHtml  += wrap(ww,  wDiff,  hw);
      qalunHtml  += wrap(qw,  qDiff,  hw);
      duriHtml   += wrap(dw,  dDiff,  hw);
      shubahHtml += wrap(sw,  sDiff,  hw);
      soosiHtml  += wrap(oow, !!ooDiff, hw);
      bazziHtml  += wrap(bw,  !!bDiff,  hw);
      qumbulHtml += wrap(kw,  !!kDiff,  hw);
    }
  }
  return {
    hafsHtml:   hafsHtml.trim(),   warshHtml:  warshHtml.trim(),
    qalunHtml:  qalunHtml.trim(),  duriHtml:   duriHtml.trim(),
    shubahHtml: shubahHtml.trim(), soosi: soosiHtml.trim(),
    bazzi:      bazziHtml.trim(),  qumbul: qumbulHtml.trim()
  };
}

// ============================================================
// RIWAYAT PANEL (v2 — with selector)
// ============================================================
// User chooses which transmissions to display. The 5 with full
// text data (Hafs, Warsh, Qalun, Al-Duri ʿan Abi ʿAmr, Shuʿbah ʿan ʿĀṣim) are
// active. The other 15 canonical riwayat are listed but disabled
// because their text is not yet in the database.
// ============================================================

// Default: show the 4 we have data for. Persists per-aya in memory.
const RIWAYAT_VIS_DEFAULT = { hafs: true, warsh: true, qalun: true, duri: true, shubah: true, soosi: true, bazzi: true, qumbul: true };
window._riwayatVisibility = window._riwayatVisibility || {};

function getRiwayatVisibility(suraId, ayaNum) {
  const key = `${suraId}-${ayaNum}`;
  if (!window._riwayatVisibility[key]) {
    window._riwayatVisibility[key] = { ...RIWAYAT_VIS_DEFAULT };
  } else {
    // Ensure newly added riwayat keys are present in stale cached objects
    for (const k of Object.keys(RIWAYAT_VIS_DEFAULT)) {
      if (!(k in window._riwayatVisibility[key])) {
        window._riwayatVisibility[key][k] = RIWAYAT_VIS_DEFAULT[k];
      }
    }
  }
  return window._riwayatVisibility[key];
}

function toggleRiwayat(suraId, ayaNum, key) {
  const vis = getRiwayatVisibility(suraId, ayaNum);
  vis[key] = !vis[key];
  // Re-render just the riwayat panel
  const target = document.getElementById(`tp-${ayaNum}-riwayat`);
  if (target && target._aya) {
    target.innerHTML = buildRiwayatPanel(target._aya);
  }
}

// Static catalog of all 20 canonical riwayat with metadata.
// 'available' marks the 4 with text data in the DB.
const ALL_RIWAYAT = [
  { key: 'qalun_an_nafi',      reader: 'Nāfiʿ al-Madani',      narrator: 'Qālūn',         region: 'Libya, Tunisia',            available: true,  varKey: 'qalun'  },
  { key: 'warsh_an_nafi',      reader: 'Nāfiʿ al-Madani',      narrator: 'Warsh',         region: 'North & West Africa',       available: true,  varKey: 'warsh'  },
  { key: 'al_bazzi',           reader: 'Ibn Kathīr al-Makkī',  narrator: 'Al-Bazzī',      region: 'Makkah (historical)',       available: true,  varKey: 'bazzi'  },
  { key: 'qunbul',             reader: 'Ibn Kathīr al-Makkī',  narrator: 'Qunbul',        region: 'Makkah (historical)',       available: true,  varKey: 'qumbul' },
  { key: 'al_duri_abi_amr',    reader: 'Abū ʿAmr al-Baṣrī',   narrator: 'Al-Dūrī',       region: 'Sudan, East Africa',        available: true,  varKey: 'duri'   },
  { key: 'al_susi',            reader: 'Abū ʿAmr al-Baṣrī',   narrator: 'Al-Sūsī',       region: 'Basra (historical)',        available: true,  varKey: 'soosi'  },
  { key: 'hisham',             reader: 'Ibn ʿĀmir al-Shāmī',   narrator: 'Hishām',        region: 'Damascus (historical)',     available: false },
  { key: 'ibn_dhakwan',        reader: 'Ibn ʿĀmir al-Shāmī',   narrator: 'Ibn Dhakwān',   region: 'Damascus (historical)',     available: false },
  { key: 'shubah',             reader: 'ʿĀṣim al-Kūfī',       narrator: 'Shuʿbah',       region: 'Kufa (historical)',         available: true,  varKey: 'shubah' },
  { key: 'hafs',               reader: 'ʿĀṣim al-Kūfī',       narrator: 'Ḥafṣ',          region: 'Most common worldwide',     available: true,  varKey: 'hafs'   },
  { key: 'khalaf_hamzah',      reader: 'Ḥamzah al-Kūfī',      narrator: 'Khalaf',        region: 'Kufa (historical)',         available: false },
  { key: 'khallad',            reader: 'Ḥamzah al-Kūfī',      narrator: 'Khallād',       region: 'Kufa (historical)',         available: false },
  { key: 'abu_al_harith',      reader: 'Al-Kisāʾī al-Kūfī',   narrator: 'Abū al-Ḥārith', region: 'Kufa (historical)',        available: false },
  { key: 'al_duri_al_kisai',   reader: 'Al-Kisāʾī al-Kūfī',   narrator: 'Al-Dūrī',       region: 'Kufa (historical)',        available: false },
  { key: 'ibn_wardan',         reader: 'Abū Jaʿfar al-Madanī', narrator: 'Ibn Wardān',    region: 'Madinah (historical)',     available: false },
  { key: 'ibn_jammaz',         reader: 'Abū Jaʿfar al-Madanī', narrator: 'Ibn Jammāz',    region: 'Madinah (historical)',     available: false },
  { key: 'ruways',             reader: 'Yaʿqūb al-Ḥadramī',   narrator: 'Ruways',        region: 'Basra (historical)',        available: false },
  { key: 'rawh',               reader: 'Yaʿqūb al-Ḥadramī',   narrator: 'Rawḥ',          region: 'Basra (historical)',        available: false },
  { key: 'ishaq',              reader: 'Khalaf al-ʿĀshir',     narrator: 'Isḥāq',         region: 'Baghdad (historical)',     available: false },
  { key: 'idris',              reader: 'Khalaf al-ʿĀshir',     narrator: 'Idrīs',         region: 'Baghdad (historical)',     available: false }
];

function buildRiwayatSelector(suraId, ayaNum) {
  const vis = getRiwayatVisibility(suraId, ayaNum);
  const chip = (r) => {
    if (!r.available) {
      return `<span style="display:inline-block;padding:4px 9px;margin:2px;border:1px dashed #CCC;border-radius:14px;font-size:10px;color:#595959;background:#FAFAF7;cursor:not-allowed" title="Text not yet loaded for this riwayah">${r.narrator} ʿan ${r.reader.split(' ')[0]}</span>`;
    }
    const isOn = vis[r.varKey];
    const bg = isOn ? '#4A3B28' : '#fff';
    const fg = isOn ? '#fff' : '#4A3B28';
    return `<span onclick="toggleRiwayat(${suraId},${ayaNum},'${r.varKey}')" style="display:inline-block;padding:4px 10px;margin:2px;border:1px solid #4A3B28;border-radius:14px;font-size:11px;font-weight:600;background:${bg};color:${fg};cursor:pointer;user-select:none">${r.narrator} ʿan ${r.reader.split(' ')[0]}</span>`;
  };

  const activeCount = Object.values(vis).filter(Boolean).length;

  return `
    <div style="display:flex;gap:6px;margin-bottom:10px;flex-wrap:wrap">
      <details style="flex:1;min-width:240px;border:1px solid #E8E4DC;border-radius:8px;background:#FDFBF5;padding:8px 10px">
        <summary style="cursor:pointer;font-size:11px;font-weight:700;color:#4A3B28;letter-spacing:0.5px;text-transform:uppercase;outline:none">
          🎚️ Riwayat selector  <span style="color:#8B7355;font-weight:500;text-transform:none;letter-spacing:0">(${activeCount} of 8 visible · 12 unavailable)</span>
        </summary>
        <div style="margin-top:8px;font-size:11px;color:#7A6644;line-height:1.5">
          <div style="margin-bottom:6px">Tap a chip to show/hide. Dashed chips have no text data yet — they belong to the canonical 20 readings (al-Qirāʾāt al-ʿAshr × 2 rawīs). 12 of 20 remain unavailable.</div>
          <div style="margin-top:6px">${ALL_RIWAYAT.map(chip).join('')}</div>
        </div>
      </details>
      <button onclick="openVariantBrowser()" style="border:1px solid #4A3B28;background:#fff;color:#4A3B28;border-radius:8px;padding:8px 14px;font-size:11px;font-weight:700;letter-spacing:0.5px;text-transform:uppercase;cursor:pointer;white-space:nowrap;align-self:flex-start">📋 Verses with variants</button>
    </div>`;
}

// ============================================================
// VARIANT BROWSER — list of every verse with at least one
// riwayat difference. Loaded from precomputed riwayat_variants
// table. Available as both:
//   (a) sidebar panel (Variants tab), and
//   (b) modal (📋 button next to riwayat selector)
// Both share the same cache so we only fetch once per filter.
// ============================================================

const variantCache = {};   // key: filter string -> aggregated rows
let variantPanelFilter = 'any';

async function fetchVariantData(filter) {
  if (variantCache[filter]) return variantCache[filter];

  const filterClause = {
    any:    {},
    warsh:  { warsh_differs:       'eq.true' },
    qalun:  { qalun_differs:       'eq.true' },
    duri:   { duri_differs:        'eq.true' },
    shubah: { shubah_differs:      'eq.true' },
    soosi:  { hafs_soosi_differ:   'eq.true' },
    bazzi:  { hafs_bazzi_differ:   'eq.true' },
    qumbul: { hafs_qumbul_differ:  'eq.true' },
    three:  { warsh_differs: 'eq.true', qalun_differs: 'eq.true', duri_differs: 'eq.true' },
    all_five: { warsh_differs: 'eq.true', qalun_differs: 'eq.true', duri_differs: 'eq.true', shubah_differs: 'eq.true', hafs_soosi_differ: 'eq.true', hafs_bazzi_differ: 'eq.true', hafs_qumbul_differ: 'eq.true' }
  }[filter] || {};

  // Supabase / PostgREST hard-caps responses at 1000 rows by default,
  // regardless of the limit param. We page through using offset until
  // we get back fewer than the page size.
  const PAGE = 1000;
  let allRows = [];
  let offset = 0;
  const counter = document.getElementById('variantsCount');

  while (true) {
    const chunk = await sbFetch('riwayat_variants', {
      select: 'sura_id,aya_number,word_position,warsh_differs,qalun_differs,duri_differs,shubah_differs',
      order: 'sura_id.asc,aya_number.asc,word_position.asc',
      limit: String(PAGE),
      offset: String(offset),
      ...filterClause
    });
    if (!Array.isArray(chunk) || chunk.length === 0) break;
    allRows = allRows.concat(chunk);
    if (counter) counter.textContent = `Loading… ${allRows.length} variants so far`;
    if (chunk.length < PAGE) break;
    offset += PAGE;
    // Safety stop in case something goes wrong
    if (offset > 50000) break;
  }

  // Aggregate by verse
  const byVerseMap = new Map();
  for (const r of allRows) {
    const key = `${r.sura_id}:${r.aya_number}`;
    if (!byVerseMap.has(key)) {
      byVerseMap.set(key, { sura: r.sura_id, aya: r.aya_number, count: 0, pairs: new Set() });
    }
    const v = byVerseMap.get(key);
    v.count++;
    if (r.warsh_differs) v.pairs.add('W');
    if (r.qalun_differs) v.pairs.add('Q');
    if (r.duri_differs) v.pairs.add('D');
    if (r.shubah_differs) v.pairs.add('S');
  }
  const byVerse = Array.from(byVerseMap.values());
  variantCache[filter] = { rows: allRows, byVerse };
  return variantCache[filter];
}

function variantPairBadge(code) {
  const map = {
    W: { c: '#FDEBD0', fg: '#C0621A', label: 'W' },
    Q: { c: '#D5F5E3', fg: '#1A7A48', label: 'Q' },
    D: { c: '#E8DAEF', fg: '#6A2A9A', label: 'D' },
    S: { c: '#F9E0DD', fg: '#A8334A', label: 'S' }
  };
  const x = map[code];
  const tip = code === 'W' ? 'Warsh differs from Hafs' : code === 'Q' ? 'Qalun differs from Hafs' : code === 'D' ? 'Al-Duri differs from Hafs' : 'Shuʿbah differs from Hafs';
  return `<span style="display:inline-block;width:18px;height:18px;line-height:18px;text-align:center;background:${x.c};color:${x.fg};border-radius:50%;font-size:10px;font-weight:700;margin-right:2px" title="${tip}">${x.label}</span>`;
}


// ── VARIANT SIGNIFICANCE (curated meaning-changing entries) ─────────────
// Sits on top of the mechanical riwayat_variants detection. Only the small,
// hand-curated set in the variant_significance table — the divergences that
// classical qira'at scholarship treats as actually shifting meaning, with
// decisive explanations and sources.
//
// Cached once per session, then looked up by (sura, aya) on each verse open.
let _signifCache = null;
let _signifByVerse = null;       // Map "sura:aya" -> [entries]
let _signifVerseSet = null;      // Set of "sura:aya" keys (fast existence check)

async function fetchSignificance() {
  if (_signifCache) return _signifCache;
  try {
    // Single fetch — table is small (curated, dozens not thousands)
    const rows = await sbFetch('variant_significance', {
      select: '*',
      order: 'sura_id.asc,aya_number.asc,word_position.asc',
      limit: '500'
    });
    _signifCache = Array.isArray(rows) ? rows : [];
    _signifByVerse = new Map();
    _signifVerseSet = new Set();
    for (const r of _signifCache) {
      const key = `${r.sura_id}:${r.aya_number}`;
      _signifVerseSet.add(key);
      if (!_signifByVerse.has(key)) _signifByVerse.set(key, []);
      _signifByVerse.get(key).push(r);
    }
  } catch (e) {
    console.warn('[significance] fetch failed:', e);
    _signifCache = [];
    _signifByVerse = new Map();
    _signifVerseSet = new Set();
  }
  return _signifCache;
}

function getSignificanceForVerse(sura, aya) {
  if (!_signifByVerse) return [];
  return _signifByVerse.get(`${sura}:${aya}`) || [];
}
function isSignificantVerse(sura, aya) {
  if (!_signifVerseSet) return false;
  return _signifVerseSet.has(`${sura}:${aya}`);
}

// Renders the significance card(s) for a verse, to be prepended to the
// Riwayat tab content. Returns '' if the verse has no significance entries.
function renderSignificanceCards(sura, aya) {
  const entries = getSignificanceForVerse(sura, aya);
  if (!entries.length) return '';

  const escHtml = (s) => String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');

  // Strip diacritics for comparison so حَمِئَةٍ == حَمِئَةٍ etc.
  const stripDiac = (s) => (s||'').replace(/[\u064B-\u065F\u0670\u0640\u06D6-\u06DC\u06DF-\u06E4\u06E7\u06E8\u06EA-\u06ED]/g, '').trim();

  return entries.map((e) => {
    // ── 1. Build all 8 riwayat entries ──────────────────────────────────
    const RIWAYAT = [
      { key: 'hafs',   label: 'Ḥafṣ ʿan ʿĀṣim',        word: e.hafs_word,   meaning: e.hafs_meaning_en,   badgeClass: 'badge-hafs',   audio: true  },
      { key: 'warsh',  label: 'Warsh ʿan Nāfiʿ',         word: e.warsh_word,  meaning: e.warsh_meaning_en,  badgeClass: 'badge-warsh',  audio: true  },
      { key: 'qalun',  label: 'Qālūn ʿan Nāfiʿ',         word: e.qalun_word,  meaning: e.qalun_meaning_en,  badgeClass: 'badge-qalun',  audio: false },
      { key: 'duri',   label: 'Al-Dūrī ʿan Abī ʿAmr',    word: e.duri_word,   meaning: e.duri_meaning_en,   badgeClass: 'badge-duri',   audio: true  },
      { key: 'shubah', label: 'Shuʿbah ʿan ʿĀṣim',       word: e.shubah_word, meaning: e.shubah_meaning_en, badgeClass: 'badge-shubah', audio: false },
      { key: 'soosi',  label: 'Al-Sūsī ʿan Abī ʿAmr',    word: e.soosi_word,  meaning: e.soosi_meaning_en,  badgeClass: 'badge-soosi',  audio: false },
      { key: 'bazzi',  label: 'Al-Bazzī ʿan Ibn Kathīr',  word: e.bazzi_word,  meaning: e.bazzi_meaning_en,  badgeClass: 'badge-bazzi',  audio: false },
      { key: 'qumbul', label: 'Qunbul ʿan Ibn Kathīr',    word: e.qumbul_word, meaning: e.qumbul_meaning_en, badgeClass: 'badge-qumbul', audio: false },
    ].filter(r => r.word); // only show riwayat that have a word for this variant

    // ── 2. Count unique readings (diacritic-stripped) ────────────────────
    const uniqueWords = [...new Set(RIWAYAT.map(r => stripDiac(r.word)).filter(Boolean))];
    const uniqueCount = uniqueWords.length;

    // ── 3. Group riwayat by their reading — assign a group index ─────────
    const groupOf = {};
    RIWAYAT.forEach(r => {
      const norm = stripDiac(r.word);
      if (!norm) return;
      groupOf[r.key] = uniqueWords.indexOf(norm);
    });

    // Group colors (up to 4 groups across our 5 riwayat)
    const GROUP_COLORS = [
      { bg: '#D6EAF8', fg: '#1A5276', border: '#7AB8D8' }, // blue  — group 0
      { bg: '#FDEBD0', fg: '#784212', border: '#E0A060' }, // amber — group 1
      { bg: '#D5F5E3', fg: '#1A5C38', border: '#70C090' }, // green — group 2
      { bg: '#E8DAEF', fg: '#5B2C8D', border: '#B070D0' }, // purple— group 3
    ];

    // ── 4. Build the reading rows ────────────────────────────────────────
    const wordRows = RIWAYAT.map(r => {
      if (!r.word && !r.meaning) return '';
      const gi = groupOf[r.key] ?? 0;
      const col = GROUP_COLORS[gi % GROUP_COLORS.length];
      const playBtn = r.audio
        ? `<button class="signif-play"
               onclick="playSignifAudio(${sura}, ${aya}, '${r.key}', this)"
               aria-label="Play in ${escHtml(r.label)}"
               title="Play verse in ${escHtml(r.label)}">▶</button>`
        : `<span class="signif-play-na" title="No per-ayah audio for ${escHtml(r.label)}">N/A</span>`;

      return `
        <div class="signif-word-row" style="border-left:3px solid ${col.border};padding-left:8px;margin-bottom:6px">
          ${playBtn}
          <span class="signif-word-label">
            <span class="riwayat-badge ${r.badgeClass}" style="font-size:9px;padding:2px 6px">${escHtml(r.label)}</span>
          </span>
          <span class="signif-word-text" style="background:${col.bg};color:${col.fg};border-radius:4px;padding:1px 6px">${escHtml(r.word||'—')}</span>
          <span class="signif-word-meaning">${escHtml(r.meaning||'')}</span>
        </div>`;
    }).join('');

    // ── 5. Build the cross-comparison matrix (every pair) ────────────────
    const pairs = [];
    for (let i = 0; i < RIWAYAT.length; i++) {
      for (let j = i + 1; j < RIWAYAT.length; j++) {
        const a = RIWAYAT[i], b = RIWAYAT[j];
        if (!a.word || !b.word) continue;
        const same = stripDiac(a.word) === stripDiac(b.word);
        pairs.push(`<span style="display:inline-block;padding:2px 7px;margin:2px;border-radius:10px;font-size:10px;font-weight:700;
          background:${same ? '#F0F9F0' : '#FFF0F0'};
          color:${same ? '#1A7A48' : '#A02020'};
          border:1px solid ${same ? '#70C090' : '#E08080'}">
          ${escHtml(a.label.split(' ')[0])} ${same ? '=' : '≠'} ${escHtml(b.label.split(' ')[0])}
        </span>`);
      }
    }

    // ── 6. Unique reading count badge ────────────────────────────────────
    const countBadge = `<span style="display:inline-block;padding:3px 10px;border-radius:12px;font-size:11px;font-weight:800;
      background:#4A3B28;color:#fff;margin-left:8px">
      ${uniqueCount} unique reading${uniqueCount !== 1 ? 's' : ''}
    </span>`;

    // ── 7. Assemble card ─────────────────────────────────────────────────
    const sourcesHtml = (e.sources && e.sources.length)
      ? `<div class="signif-sources"><b>Sources</b>${e.sources.map(s => `<span class="signif-source-item">${escHtml(s)}</span>`).join('')}</div>`
      : '';

    const wordRef = e.word_position > 0
      ? `Word ${e.word_position}`
      : 'Recitational variant (waqf)';

    return `
    <div class="signif-card">
      <div class="signif-header">
        <div class="signif-title">⚠ Significant Variant — ${wordRef} ${countBadge}</div>
        <span class="signif-cat ${escHtml(e.category)}">${escHtml(e.category)}</span>
      </div>
      <div class="signif-words" style="gap:0">${wordRows}</div>
      <div style="margin:8px 0 6px;font-size:10px;font-weight:700;color:#8B7355;text-transform:uppercase;letter-spacing:0.5px">Reading agreement</div>
      <div style="margin-bottom:10px;line-height:2">${pairs.join('')}</div>
      <div class="signif-explanation">${escHtml(e.explanation_en)}</div>
      ${sourcesHtml}
    </div>`;
  }).join('');
}

// ── SIGNIFICANCE-CARD AUDIO PLAYER ──────────────────────────────────────
// One global Audio element shared across all significance cards. When the
// user taps a row's play button, we route to the right CDN based on riwayah:
//   hafs  → al-Quran Cloud, Husary 128kbps  (verseGlobalNumber-based URL)
//   warsh → everyayah, warsh_ibrahim_aldosary_128kbps  (zero-padded SSSAAA)
//   duri  → everyayah, Yasser_Ad-Dussary_128kbps       (zero-padded SSSAAA)
//   qalun → no audio source — button renders as N/A and is never reached
// Playing one button stops any other; tapping a playing button pauses it.
let _signifAudio = null;
let _signifCurrentBtn = null;

function _signifBuildUrl(suraId, ayaNum, riwayah) {
  const pad = String(suraId).padStart(3,'0') + String(ayaNum).padStart(3,'0') + '.mp3';
  if (riwayah === 'hafs') {
    // Use Husary as the canonical Hafs voice for variant comparison
    return `https://cdn.islamic.network/quran/audio/128/ar.husary/${verseGlobalNumber(suraId, ayaNum)}.mp3`;
  }
  if (riwayah === 'warsh') {
    return `https://everyayah.com/data/warsh/warsh_ibrahim_aldosary_128kbps/${pad}`;
  }
  if (riwayah === 'duri') {
    return `https://everyayah.com/data/Yasser_Ad-Dussary_128kbps/${pad}`;
  }
  return null;
}

function _signifResetButton(btn) {
  if (!btn) return;
  btn.classList.remove('playing');
  btn.textContent = '▶';
}

function playSignifAudio(suraId, ayaNum, riwayah, btn) {
  // Lazy-init the shared audio element
  if (!_signifAudio) {
    _signifAudio = new Audio();
    _signifAudio.addEventListener('ended', () => {
      _signifResetButton(_signifCurrentBtn);
      _signifCurrentBtn = null;
    });
    _signifAudio.addEventListener('error', () => {
      console.error('[signif-audio] failed to load:', _signifAudio.src);
      if (_signifCurrentBtn) {
        _signifCurrentBtn.textContent = '⚠';
        _signifCurrentBtn.title = 'Could not load audio';
      }
    });
  }

  // Tapping the currently-playing button = pause/resume toggle
  if (btn === _signifCurrentBtn && !_signifAudio.paused) {
    _signifAudio.pause();
    _signifResetButton(btn);
    _signifCurrentBtn = null;
    return;
  }

  // Stop whatever was playing before, reset its button
  if (_signifCurrentBtn && _signifCurrentBtn !== btn) {
    _signifAudio.pause();
    _signifResetButton(_signifCurrentBtn);
  }

  const url = _signifBuildUrl(suraId, ayaNum, riwayah);
  if (!url) return;

  _signifAudio.src = url;
  _signifCurrentBtn = btn;
  btn.classList.add('playing');
  btn.textContent = '⏸';

  _signifAudio.play().catch(err => {
    console.error('[signif-audio] play() rejected:', err);
    _signifResetButton(btn);
    _signifCurrentBtn = null;
  });
}

async function loadVariantsPanel(filter = variantPanelFilter) {
  variantPanelFilter = filter;

  // Pre-load significance data so we can mark and filter on it. Cached after first call.
  await fetchSignificance();

  // Render filter chips
  const filtersEl = document.getElementById('variantsFilters');
  const filters = [
    { key: 'any',     label: 'Any' },
    { key: 'signif',  label: '★ Significant' },
    { key: 'warsh',   label: 'W ≠ H' },
    { key: 'qalun',   label: 'Q ≠ H' },
    { key: 'duri',    label: 'D ≠ H' },
    { key: 'shubah',  label: 'S ≠ H' },
    { key: 'soosi',   label: 'Sūsī ≠ H' },
    { key: 'bazzi',   label: 'Bazzī ≠ H' },
    { key: 'qumbul',  label: 'Qunbul ≠ H' },
    { key: 'three',   label: 'All ≠ H' }
  ];
  if (filtersEl) {
    filtersEl.innerHTML = filters.map(f => {
      const active = f.key === filter;
      const isSignif = f.key === 'signif';
      const bg = active ? (isSignif ? '#886a1f' : '#4A3B28') : '#fff';
      const fg = active ? '#fff' : (isSignif ? '#886a1f' : '#4A3B28');
      const border = isSignif ? '#886a1f' : '#4A3B28';
      return `<span onclick="loadVariantsPanel('${f.key}')" style="display:inline-block;padding:4px 10px;border:1px solid ${border};border-radius:14px;font-size:10px;font-weight:600;cursor:pointer;background:${bg};color:${fg};white-space:nowrap">${f.label}</span>`;
    }).join('');
  }

  const list = document.getElementById('variantsList');
  const counter = document.getElementById('variantsCount');
  if (list) list.innerHTML = '<div style="text-align:center;color:#8B7355;padding:20px"><span class="spinner"></span> Loading variants…</div>';

  try {
    let byVerse, rows;

    if (filter === 'signif') {
      // Special path: only show verses in the curated significance catalog.
      // Build byVerse purely from the significance cache, no riwayat_variants fetch.
      const cache = _signifCache || [];
      const grouped = new Map();
      for (const e of cache) {
        const key = `${e.sura_id}:${e.aya_number}`;
        if (!grouped.has(key)) {
          grouped.set(key, { sura: e.sura_id, aya: e.aya_number, count: 0, pairs: new Set(), categories: new Set() });
        }
        const v = grouped.get(key);
        v.count++;
        v.categories.add(e.category);
      }
      byVerse = Array.from(grouped.values());
      rows = cache;
    } else {
      const data = await fetchVariantData(filter);
      byVerse = data.byVerse;
      rows = data.rows;
    }

    if (!byVerse.length) {
      const emptyMsg = filter === 'signif'
        ? 'No curated significant variants yet.'
        : 'No variants for this filter.';
      if (list) list.innerHTML = `<div style="text-align:center;color:#8B7355;padding:30px;font-size:12px">${emptyMsg}</div>`;
      if (counter) counter.textContent = '0 verses · 0 variant words';
      return;
    }
    const variantWord = filter === 'signif' ? 'significant variant' : 'variant word';
    if (counter) counter.textContent = `${byVerse.length} verses · ${rows.length} ${variantWord}${rows.length === 1 ? '' : 's'}`;
    if (list) {
      list.innerHTML = byVerse.map(v => {
        const isSignif = filter === 'signif' || isSignificantVerse(v.sura, v.aya);
        const signifMark = isSignif && filter !== 'signif' ? '<span class="signif-mark" title="Has documented meaning-changing variant"></span>' : '';
        const pairsHtml = v.pairs ? Array.from(v.pairs).sort().map(variantPairBadge).join('') : '';
        return `
        <div onclick="navToVerse(${v.sura},${v.aya});closeSidebar();" style="display:flex;align-items:center;justify-content:space-between;padding:9px 11px;background:#fff;border:1px solid ${isSignif ? '#886a1f' : '#E8E4DC'};border-radius:7px;margin-bottom:5px;cursor:pointer">
          <div>
            <div style="font-size:13px;font-weight:700;color:#4A3B28">${v.sura}:${v.aya}${signifMark}</div>
            <div style="font-size:9px;color:#8B7355;margin-top:1px">${v.count} ${v.count === 1 ? variantWord : variantWord + 's'}</div>
          </div>
          <div style="display:flex;align-items:center;gap:2px">
            ${pairsHtml}
            <span style="margin-left:4px;color:#7d5f14;font-size:14px">›</span>
          </div>
        </div>`;
      }).join('');
    }
  } catch (e) {
    if (list) list.innerHTML = `<div style="text-align:center;color:#A02020;padding:20px;font-size:12px">Could not load: ${e.message}</div>`;
  }
}

async function openVariantBrowser(initialFilter = 'any') {
  let modal = document.getElementById('variantBrowserModal');
  if (!modal) {
    modal = document.createElement('div');
    modal.id = 'variantBrowserModal';
    modal.className = 'word-modal';
    modal.innerHTML = `
      <div class="word-modal-content" style="max-width:560px;max-height:85vh;display:flex;flex-direction:column">
        <div style="display:flex;justify-content:space-between;align-items:center;padding:12px 16px;border-bottom:1px solid #E8E4DC">
          <div>
            <div style="font-size:14px;font-weight:700;color:#4A3B28;letter-spacing:0.5px">Verses with Riwayat Variants</div>
            <div id="vbCount" style="font-size:11px;color:#8B7355;margin-top:2px">Loading…</div>
          </div>
          <button onclick="document.getElementById('variantBrowserModal').classList.remove('open')" style="border:none;background:#fff;color:#595959;font-size:24px;cursor:pointer;line-height:1">×</button>
        </div>
        <div style="padding:10px 16px;border-bottom:1px solid #E8E4DC;background:#FDFBF5">
          <div style="font-size:10px;font-weight:700;color:#7A6644;letter-spacing:1px;text-transform:uppercase;margin-bottom:6px">Filter</div>
          <div id="vbFilters" style="display:flex;gap:5px;flex-wrap:wrap"></div>
        </div>
        <div id="vbList" style="overflow-y:auto;flex:1;padding:8px 12px;background:#FAFAF7"></div>
      </div>`;
    document.body.appendChild(modal);
    modal.addEventListener('click', (e) => {
      if (e.target === modal) modal.classList.remove('open');
    });
  }
  modal.classList.add('open');

  // Build filter chips
  const filters = [
    { key: 'any',   label: 'Any difference' },
    { key: 'warsh', label: 'Warsh ≠ Hafs' },
    { key: 'qalun', label: 'Qalun ≠ Hafs' },
    { key: 'duri',  label: 'Al-Duri ≠ Hafs' },
    { key: 'shubah', label: 'Shuʿbah ≠ Hafs' },
    { key: 'three', label: 'All 3 differ from Hafs' },
    { key: 'all_five', label: 'All 4 differ from Hafs' }
  ];
  const filterEl = document.getElementById('vbFilters');
  filterEl.innerHTML = filters.map(f => `
    <span onclick="loadVariantBrowser('${f.key}')" data-vb-filter="${f.key}" style="display:inline-block;padding:4px 10px;border:1px solid #4A3B28;border-radius:14px;font-size:11px;font-weight:600;cursor:pointer;background:${f.key === initialFilter ? '#4A3B28' : '#fff'};color:${f.key === initialFilter ? '#fff' : '#4A3B28'}">${f.label}</span>`
  ).join('');

  loadVariantBrowser(initialFilter);
}

async function loadVariantBrowser(filter) {
  // Update active filter chip styling
  document.querySelectorAll('[data-vb-filter]').forEach(el => {
    const isActive = el.getAttribute('data-vb-filter') === filter;
    el.style.background = isActive ? '#4A3B28' : '#fff';
    el.style.color = isActive ? '#fff' : '#4A3B28';
  });

  const list = document.getElementById('vbList');
  const counter = document.getElementById('vbCount');
  list.innerHTML = '<div style="text-align:center;color:#8B7355;padding:20px"><span class="spinner"></span> Loading variants…</div>';

  // Build the filter clause
  const filterClause = {
    any:    {},
    warsh:  { warsh_differs:       'eq.true' },
    qalun:  { qalun_differs:       'eq.true' },
    duri:   { duri_differs:        'eq.true' },
    shubah: { shubah_differs:      'eq.true' },
    soosi:  { hafs_soosi_differ:   'eq.true' },
    bazzi:  { hafs_bazzi_differ:   'eq.true' },
    qumbul: { hafs_qumbul_differ:  'eq.true' },
    three:  { warsh_differs: 'eq.true', qalun_differs: 'eq.true', duri_differs: 'eq.true' },
    all_five: { warsh_differs: 'eq.true', qalun_differs: 'eq.true', duri_differs: 'eq.true', shubah_differs: 'eq.true', hafs_soosi_differ: 'eq.true', hafs_bazzi_differ: 'eq.true', hafs_qumbul_differ: 'eq.true' }
  }[filter] || {};

  try {
    // Fetch distinct (sura_id, aya_number) pairs that match the filter
    const rows = await sbFetch('riwayat_variants', {
      select: 'sura_id,aya_number,word_position,hafs_word,warsh_word,qalun_word,duri_word,shubah_word,soosi_word,bazzi_word,qumbul_word,warsh_differs,qalun_differs,duri_differs,shubah_differs,hafs_soosi_differ,hafs_bazzi_differ,hafs_qumbul_differ',
      order: 'sura_id.asc,aya_number.asc,word_position.asc',
      ...filterClause
    });

    if (!Array.isArray(rows) || !rows.length) {
      list.innerHTML = `<div style="text-align:center;color:#8B7355;padding:30px;font-size:13px">
        <div style="font-size:28px;margin-bottom:10px">📋</div>
        No variants found for this filter.<br>
        <span style="font-size:11px;color:#595959;margin-top:8px;display:block">If this is the first time you're using the browser, the variant index may not be built yet. Run the variant detector script on your tablet to populate the data.</span>
      </div>`;
      counter.textContent = '0 verses · 0 variants';
      return;
    }

    // Aggregate by verse: count variants and gather riwayat-pair badges per verse
    const byVerse = new Map();
    for (const r of rows) {
      const key = `${r.sura_id}:${r.aya_number}`;
      if (!byVerse.has(key)) byVerse.set(key, { sura: r.sura_id, aya: r.aya_number, count: 0, pairs: new Set() });
      const v = byVerse.get(key);
      v.count++;
      if (r.warsh_differs)       v.pairs.add('W');
      if (r.qalun_differs)       v.pairs.add('Q');
      if (r.duri_differs)        v.pairs.add('D');
      if (r.shubah_differs)      v.pairs.add('S');
      if (r.hafs_soosi_differ)   v.pairs.add('Sū');
      if (r.hafs_bazzi_differ)   v.pairs.add('Bz');
      if (r.hafs_qumbul_differ)  v.pairs.add('Qb');
    }

    const verseList = Array.from(byVerse.values());
    counter.textContent = `${verseList.length} verses · ${rows.length} variant words`;

    const pairBadge = (code) => {
      const map = {
        W:  { c: '#FDEBD0', fg: '#C0621A', label: 'W',  title: 'Warsh differs from Ḥafṣ' },
        Q:  { c: '#D5F5E3', fg: '#1A7A48', label: 'Q',  title: 'Qālūn differs from Ḥafṣ' },
        D:  { c: '#E8DAEF', fg: '#6A2A9A', label: 'D',  title: 'Al-Dūrī differs from Ḥafṣ' },
        S:  { c: '#F9E0DD', fg: '#A8334A', label: 'S',  title: 'Shuʿbah differs from Ḥafṣ' },
        'Sū': { c: '#D5F5F0', fg: '#1A7A6A', label: 'Sū', title: 'Al-Sūsī differs from Ḥafṣ' },
        Bz: { c: '#F5D5E8', fg: '#7A1A4A', label: 'Bz', title: 'Al-Bazzī differs from Ḥafṣ' },
        Qb: { c: '#E0D5F5', fg: '#4A1A7A', label: 'Qb', title: 'Qunbul differs from Ḥafṣ' },
      };
      const x = map[code];
      return `<span style="display:inline-block;padding:0 4px;height:18px;line-height:18px;text-align:center;background:${x.c};color:${x.fg};border-radius:9px;font-size:9px;font-weight:700;margin-right:2px" title="${x.title}">${x.label}</span>`;
    };

    list.innerHTML = verseList.map(v => `
      <div onclick="jumpToVerse(${v.sura},${v.aya});document.getElementById('variantBrowserModal').classList.remove('open')" style="display:flex;align-items:center;justify-content:space-between;padding:10px 12px;background:#fff;border:1px solid #E8E4DC;border-radius:8px;margin-bottom:6px;cursor:pointer;transition:background 0.1s" onmouseover="this.style.background='#FDFBF5'" onmouseout="this.style.background='#fff'">
        <div>
          <div style="font-size:14px;font-weight:700;color:#4A3B28">${v.sura}:${v.aya}</div>
          <div style="font-size:10px;color:#8B7355;margin-top:2px">${v.count} variant ${v.count === 1 ? 'word' : 'words'}</div>
        </div>
        <div style="display:flex;align-items:center;gap:4px">
          ${Array.from(v.pairs).sort().map(pairBadge).join('')}
          <span style="margin-left:6px;color:#7d5f14;font-size:18px">›</span>
        </div>
      </div>
    `).join('');
  } catch (e) {
    list.innerHTML = `<div style="text-align:center;color:#A02020;padding:20px;font-size:12px">Could not load variants: ${e.message}</div>`;
  }
}

// Plain-reading audio for a single riwayah of one verse.
let _rwAudio = null, _rwBtn = null;
function playRiwayatAudio(suraId, ayaNum, key, btn) {
  const pad = (v) => String(v).padStart(3, '0');
  const file = pad(suraId) + '_' + pad(ayaNum) + '.mp3';
  const url = key === 'hafs' ? '/audio/simple-recitation/' + file : '/audio/riwayat/' + key + '/' + file;
  const same = (_rwBtn === btn && _rwAudio && !_rwAudio.paused);
  if (_rwAudio) { _rwAudio.pause(); if (_rwBtn) { _rwBtn.classList.remove('playing'); _rwBtn.textContent = '🔊'; } }
  if (same) { _rwAudio = null; _rwBtn = null; return; }
  const a = new Audio(url); _rwAudio = a; _rwBtn = btn;
  a.onplaying = () => { btn.classList.add('playing'); btn.textContent = '⏸'; };
  a.onended = () => { btn.classList.remove('playing'); btn.textContent = '🔊'; };
  a.onerror = () => { btn.classList.remove('playing'); btn.textContent = '🔇'; setTimeout(() => { btn.textContent = '🔊'; }, 2500); btn.title = 'Audio for this reading is not available yet'; };
  a.play().catch(() => {});
}

// The seven other readings are about 40% of a chapter's text (780 KB for
// al-Baqarah), and only the Riwayat tab shows them. Load them for one verse
// when its Riwayat tab opens, then build the panel.
const QH_RIWAYA_COLS = ['arabic_warsh','arabic_qalun','arabic_duri','arabic_shubah','arabic_soosi','arabic_bazzi','arabic_qumbul'];
const qhRiwayaCache = new Map();
function qhLoadRiwaya(suraId, ayaNum) {
  const key = suraId + ':' + ayaNum;
  if (!qhRiwayaCache.has(key)) {
    const p = sbFetch('ayas', { select: QH_RIWAYA_COLS.join(','), sura_id: 'eq.' + suraId, aya_number: 'eq.' + ayaNum, limit: 1 })
      .then(rows => (Array.isArray(rows) && rows[0]) || {})
      .catch(err => { qhRiwayaCache.delete(key); throw err; });
    qhRiwayaCache.set(key, p);
  }
  return qhRiwayaCache.get(key);
}
async function qhOpenRiwayatPanel(panel, suraId, ayaNum) {
  const list = (typeof CURRENT_AYAS !== 'undefined' && Array.isArray(CURRENT_AYAS)) ? CURRENT_AYAS : [];
  const aya = list.find(a => Number(a.aya_number) === ayaNum && (!a.sura_id || Number(a.sura_id) === suraId)) || { sura_id: suraId, aya_number: ayaNum };
  try {
    if (!QH_RIWAYA_COLS.some(c => c in aya)) Object.assign(aya, await qhLoadRiwaya(suraId, ayaNum));
    if (!aya.arabic) aya.arabic = getSafeArabicText(aya);
    const qiraat = panel.querySelector('.qiraat-injected'); // may arrive first
    panel.innerHTML = buildRiwayatPanel(aya);
    if (qiraat) panel.prepend(qiraat);
  } catch (err) {
    console.error('Riwayat load failed', err);
    panel.dataset.rwaLazy = '1';
    panel.innerHTML = '<div style="color:#999;font-size:13px;padding:20px;text-align:center">Unable to load riwayat. Tap the tab again to retry.</div>';
  }
}

function buildRiwayatPanel(aya) {
  const hafs   = aya.arabic        || '';
  const warsh  = aya.arabic_warsh  || '';
  const qalun  = aya.arabic_qalun  || '';
  const duri   = aya.arabic_duri   || '';
  const shubah = aya.arabic_shubah || '';
  const soosi  = aya.arabic_soosi  || '';
  const bazzi  = aya.arabic_bazzi  || '';
  const qumbul = aya.arabic_qumbul || '';

  if (!warsh && !qalun && !duri && !shubah && !soosi && !bazzi && !qumbul) {
    return `<div style="color:#BBB;font-style:italic;font-size:13px;padding:20px;text-align:center">Riwayat data not available for this verse.</div>`;
  }

  const signifHtml = renderSignificanceCards(aya.sura_id, aya.aya_number);
  const vis = getRiwayatVisibility(aya.sura_id, aya.aya_number);
  const { hafsHtml, warshHtml, qalunHtml, duriHtml, shubahHtml, soosi: soosHtml, bazzi: bazziHtml, qumbul: qumbulHtml }
    = highlightDiffs(hafs, warsh, qalun, duri, shubah, aya.sura_id, aya.aya_number, soosi, bazzi, qumbul);

  setTimeout(() => {
    const target = document.getElementById(`tp-${aya.aya_number}-riwayat`);
    if (target) target._aya = aya;
    // Every verse card builds this panel while the chapter renders, so only
    // look up the saved word colours once the Riwayat tab is actually open.
    // (Looking them up for every verse sent ~286 requests at once for
    // al-Baqarah and slowed the whole site's database for everyone.)
    if (target && !target.classList.contains('active')) { target.dataset.rwaPending = '1'; return; }
    applyRiwayatClassifications(aya.sura_id, aya.aya_number);
  }, 50);

  const selector = buildRiwayatSelector(aya.sura_id, aya.aya_number);
  const sections = [];

  if (vis.hafs)   sections.push(`<div class="riwayat-section" data-rw="hafs"><div class="riwayat-label"><span class="riwayat-badge badge-hafs">Ḥafṣ ʿan ʿĀṣim</span> <span style="font-size:10px;color:#595959">Most common worldwide</span></div><div class="riwayat-text">${hafsHtml}</div></div>`);
  if (vis.warsh)  sections.push(`<div class="riwayat-section" data-rw="warsh"><div class="riwayat-label"><span class="riwayat-badge badge-warsh">Warsh ʿan Nāfiʿ</span> <span style="font-size:10px;color:#595959">North & West Africa</span></div><div class="riwayat-text">${warshHtml}</div></div>`);
  if (vis.qalun)  sections.push(`<div class="riwayat-section" data-rw="qalun"><div class="riwayat-label"><span class="riwayat-badge badge-qalun">Qālūn ʿan Nāfiʿ</span> <span style="font-size:10px;color:#595959">Libya, Tunisia</span></div><div class="riwayat-text">${qalunHtml}</div></div>`);
  if (vis.duri)   sections.push(`<div class="riwayat-section" data-rw="duri"><div class="riwayat-label"><span class="riwayat-badge badge-duri">Al-Dūrī ʿan Abī ʿAmr</span> <span style="font-size:10px;color:#595959">Sudan, East Africa</span></div><div class="riwayat-text">${duriHtml}</div></div>`);
  if (vis.shubah && shubah) sections.push(`<div class="riwayat-section" data-rw="shubah"><div class="riwayat-label"><span class="riwayat-badge badge-shubah">Shuʿbah ʿan ʿĀṣim</span> <span style="font-size:10px;color:#595959">Kufa · al-Shāṭibiyyah</span></div><div class="riwayat-text">${shubahHtml}</div></div>`);
  if (vis.soosi  && soosi)  sections.push(`<div class="riwayat-section" data-rw="soosi"><div class="riwayat-label"><span class="riwayat-badge" style="background:#1A7A6A;color:#fff">Al-Sūsī ʿan Abī ʿAmr</span> <span style="font-size:10px;color:#595959">Basra (historical)</span></div><div class="riwayat-text">${soosHtml || soosi}</div></div>`);
  if (vis.bazzi  && bazzi)  sections.push(`<div class="riwayat-section" data-rw="bazzi"><div class="riwayat-label"><span class="riwayat-badge" style="background:#7A1A4A;color:#fff">Al-Bazzī ʿan Ibn Kathīr</span> <span style="font-size:10px;color:#595959">Makkah (historical)</span></div><div class="riwayat-text">${bazziHtml || bazzi}</div></div>`);
  if (vis.qumbul && qumbul) sections.push(`<div class="riwayat-section" data-rw="qumbul"><div class="riwayat-label"><span class="riwayat-badge" style="background:#4A1A7A;color:#fff">Qunbul ʿan Ibn Kathīr</span> <span style="font-size:10px;color:#595959">Makkah (historical)</span></div><div class="riwayat-text">${qumbulHtml || qumbul}</div></div>`);

  if (sections.length === 0) {
    sections.push(`<div style="color:#BBB;font-style:italic;font-size:13px;padding:14px;text-align:center;border:1px dashed #DDD;border-radius:6px">No riwayat selected. Open the selector above and choose at least one.</div>`);
  }

  for (let i = 0; i < sections.length; i++) {
    const m = /data-rw="(\w+)"/.exec(sections[i]);
    if (!m) continue;
    sections[i] = sections[i].replace('</div><div class="riwayat-text">',
      `<button type="button" class="rw-speak" title="Listen to this reading" onclick="event.stopPropagation();playRiwayatAudio(${aya.sura_id},${aya.aya_number},'${m[1]}',this)">🔊</button></div><div class="riwayat-text">`);
  }

  return `
    ${signifHtml}
    ${selector}
    <div style="margin-bottom:8px;font-size:11px;color:#8B7355;line-height:1.6">
      <div style="margin-bottom:4px"><b>Highlighted = consonantal/orthographic difference between readings.</b> Diacritic-only differences are not highlighted. Click any highlighted word for analysis.</div>
      <span style="background:#CCFBF1;padding:1px 6px;border-radius:3px;color:#134E4A;font-size:11px;">○ pronunciation only</span>
      <span style="background:#FFF3CD;padding:1px 6px;border-radius:3px;color:#8B6914;font-size:11px;">◐ slight nuance</span>
      <span style="background:#FFD6D6;padding:1px 6px;border-radius:3px;color:#A02020;font-size:11px;">● meaning differs</span>
      <span style="font-weight:800;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px;padding:1px 6px;font-size:11px;color:#444;">bold underline = whole word differs</span>
    </div>
    ${sections.join('')}`;
}

// After buildRiwayatPanel renders, we look up any saved meaning_classification
// rows for this verse and re-color the highlighted words accordingly. This way
// the user can see at a glance which words have been analyzed and whether
// the meaning genuinely differs.
async function applyRiwayatClassifications(suraId, ayaNum) {
  if (!suraId || !ayaNum) return;
  try {
    const rows = await sbFetch('riwayat_word_analysis', {
      select: 'word_position,meaning_classification',
      sura_id: `eq.${suraId}`,
      aya_number: `eq.${ayaNum}`
    });
    if (!Array.isArray(rows)) return;
    for (const r of rows) {
      const cls = r.meaning_classification;
      const spans = document.querySelectorAll(`[data-rwa-pos="${suraId}-${ayaNum}-${r.word_position}"]`);
      spans.forEach(s => {
        // Override the per-riwayat color with classification-driven color
        if (cls === 'none') {
          s.style.background = '#EEE';
          s.style.borderBottom = '2px solid #999';
          s.style.color = '#666';
        } else if (cls === 'nuance') {
          s.style.background = '#FFF3CD';
          s.style.borderBottom = '2px solid #C9A300';
          s.style.color = '#8B6914';
        } else if (cls === 'substantive') {
          s.style.background = '#FFD6D6';
          s.style.borderBottom = '2px solid #C03030';
          s.style.color = '#A02020';
        }
      });
    }
  } catch(e) {
    // Silent fail — saved analyses aren't critical to display
  }
}

// Chat history per verse: { num: [{role, content}] }
const verseChats = {};

// ── TEXT BREAKS: Known internal Quranic tensions by sura:aya ──────────────
const TEXT_BREAKS = {
  // ADAM — Material of creation
  '3:59':  { beat: 'Material of creation', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Says Adam created from DUST (تُرَاب) — other verses say clay, altered mud, or sounding clay' },
  '7:12':  { beat: 'Material of creation', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Iblis says Adam created from CLAY (طِين) — conflicts with dust (3:59) and sounding clay (15:26)' },
  '15:26': { beat: 'Material of creation', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Says ALTERED BLACK MUD (صَلْصَٰل مِّنْ حَمَإٍ مَّسْنُون) — different from dust and clay' },
  '17:61': { beat: 'Material of creation', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Says CLAY (طِين) — but 3:59 says dust, 15:26 says altered mud, 55:14 says pottery clay' },
  '23:12': { beat: 'Material of creation', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Says EXTRACT OF CLAY (سُلَٰلَة مِّن طِين) — a fifth distinct term for Adam\'s material' },
  '38:71': { beat: 'Material of creation', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Says CLAY (طِين) — see also 3:59 (dust), 15:26 (altered mud), 55:14 (pottery clay)' },
  '55:14': { beat: 'Material of creation', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Says CLAY LIKE POTTERY (صَلْصَٰل كَٱلْفَخَّار) — a sixth distinct term across Quranic passages' },
  // ADAM — Iblis: angel or jinn?
  '2:34':  { beat: 'Iblis: angel or jinn?', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Iblis listed AMONG THE ANGELS commanded to bow — but 18:50 says he was a JINN' },
  '7:11':  { beat: 'Iblis: angel or jinn?', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Iblis listed AMONG THE ANGELS — contradicts 18:50 which says he was of the jinn' },
  '15:31': { beat: 'Iblis: angel or jinn?', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Iblis refused to be with those who prostrated — placed structurally among angels' },
  '17:61': { beat: 'Iblis: angel or jinn?', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Iblis listed AMONG THE ANGELS — contradicts 18:50 (jinn)' },
  '18:50': { beat: 'Iblis: angel or jinn?', grade: '🔴', theme: 'Adam and the Garden of Eden', note: '⚠️ Says Iblis WAS OF THE JINN (كَانَ مِنَ ٱلْجِنِّ) — but 6 other passages place him among angels' },
  '20:116':{ beat: 'Iblis: angel or jinn?', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Iblis listed AMONG THE ANGELS — contradicts 18:50' },
  '38:74': { beat: 'Iblis: angel or jinn?', grade: '🔴', theme: 'Adam and the Garden of Eden', note: 'Iblis listed AMONG THE ANGELS — contradicts 18:50' },
  // ADAM — Satan's vow
  '7:16':  { beat: "Satan's vow", grade: '🟠', theme: 'Adam and the Garden of Eden', note: 'Iblis says "because YOU PUT ME IN ERROR (أَغْوَيْتَنِى)" — blames Allah. Allah never refutes this claim' },
  '15:39': { beat: "Satan's vow", grade: '🟠', theme: 'Adam and the Garden of Eden', note: 'Again Iblis blames Allah for his error — Allah does not correct or refute this in the text' },
  '38:82': { beat: "Satan's vow", grade: '🟠', theme: 'Adam and the Garden of Eden', note: 'Here Iblis swears "by Your might" — no blame assigned. Differs from 7:16 and 15:39' },
  // ADAM — Who was tempted?
  '2:36':  { beat: 'Who was tempted?', grade: '🟠', theme: 'Adam and the Garden of Eden', note: '"Satan caused THEM BOTH to slip" — equal blame. But 20:120-121 singles out Adam alone' },
  '7:20':  { beat: 'Who was tempted?', grade: '🟠', theme: 'Adam and the Garden of Eden', note: 'Satan whispered TO BOTH — but 20:120 says Satan whispered to Adam specifically by name' },
  '20:120':{ beat: 'Who was tempted?', grade: '🟠', theme: 'Adam and the Garden of Eden', note: '"Satan whispered TO HIM [Adam alone]; O ADAM" — singles out Adam. But 2:36 and 7:20 say both equally' },
  '20:121':{ beat: 'Was Adam blameworthy?', grade: '🔴', theme: 'Adam and the Garden of Eden', note: '⚠️ "ADAM DISOBEYED his Lord and ERRED" — strong condemnation. But 20:115 (same sura!) says he merely forgot' },
  // ADAM — Blameworthy?
  '20:115':{ beat: 'Was Adam blameworthy?', grade: '🔴', theme: 'Adam and the Garden of Eden', note: '"Adam FORGOT (فَنَسِىَ)" — reduces culpability. But 20:121 (6 verses later) says he DISOBEYED' },
  // ADAM — Expulsion
  '2:38':  { beat: 'Expulsion command', grade: '🟠', theme: 'Adam and the Garden of Eden', note: 'Second "go down" command in 2 verses (after 2:36) — possible editorial seam' },
  '20:123':{ beat: 'Expulsion command', grade: '🟠', theme: 'Adam and the Garden of Eden', note: 'DUAL form (ٱهْبِطَا) — just two people. But 2:36, 2:38, 7:24 use PLURAL (three or more)' },
  // NOAH
  '11:42': { beat: "Noah's son", grade: '🟠', theme: "Noah's Ark and the Flood", note: "11:42-46: Noah asks Allah about his son as if he thought he was righteous — but 66:10 implies Noah's wife (and implicitly his son) were known betrayers" },
  '66:10': { beat: "Noah's household", grade: '🟠', theme: "Noah's Ark and the Flood", note: "Wives of Noah and Lot given as examples of betrayal — raises question about 11:45 where Noah pleads for his son as 'family'" },
  // MOSES
  '2:55':  { beat: 'How many times did Israelites see Allah?', grade: '🟠', theme: 'Moses and the Exodus', note: 'Israelites demanded to see Allah openly — compare 7:143 where Moses himself requested and was refused' },
  '7:143': { beat: 'Moses seeing Allah', grade: '🟠', theme: 'Moses and the Exodus', note: 'Moses requests to see Allah, is refused, mountain crushed — but 2:55 implies Israelites made same demand and were punished' },
  '20:12': { beat: 'Location of first revelation to Moses', grade: '🟡', theme: 'Moses and the Exodus', note: 'Calls the valley "sacred" (مُقَدَّس) — 28:30 calls it "the right side of the valley" with no mention of sacredness' },
  // IBRAHIM
  '2:258': { beat: "Ibrahim's debate", grade: '🟡', theme: 'Abraham and Monotheism', note: "Ibrahim debates a king — the king is unnamed here but elsewhere Allah addresses Ibrahim differently on the same theme" },
  '6:74':  { beat: "Ibrahim's father's name", grade: '🟠', theme: 'Abraham and Monotheism', note: "Calls Ibrahim's father AZAR — but Genesis 11:26 and all other sources say Terah. No other Islamic source uses Azar" },
  // JESUS
  '3:55':  { beat: "Jesus's death", grade: '🟠', theme: 'Jesus in the Quran', note: '"Allah said: I will cause you to die (مُتَوَفِّيكَ)" — classical scholars debate whether this means death or taking up. 4:157 says he was not killed' },
  '4:157': { beat: "Jesus's crucifixion", grade: '🟠', theme: 'Jesus in the Quran', note: '"They did not kill him nor crucify him but it appeared so" — ambiguous. 3:55 uses death language. Creates tension' },
  '4:171': { beat: "Jesus's nature", grade: '🟡', theme: 'Jesus in the Quran', note: 'Calls Jesus "a word from Him" and "a spirit from Him" — these titles appear nowhere else for any other prophet' },
  // GENERAL CREATION
  '41:9':  { beat: 'Days of creation', grade: '🔴', theme: 'Creation of the Universe', note: '41:9 says earth created in 2 days. 41:10 adds 4 more. 41:12 adds 2 more = 8 total. But 7:54, 10:3, 11:7, 25:59 all say 6 days' },
  '41:10': { beat: 'Days of creation', grade: '🔴', theme: 'Creation of the Universe', note: 'Mountains and provisions in 4 days (cumulative with 41:9 = 6). But 41:12 adds 2 more for heavens = 8 total vs 6 in other verses' },
  '41:12': { beat: 'Days of creation', grade: '🔴', theme: 'Creation of the Universe', note: 'Heavens completed in 2 days. Total with 41:9-10 = 8 days — but 7:54, 10:3, 11:7, 25:59 all say Allah created in 6 days' },
  '7:54':  { beat: 'Days of creation', grade: '🔴', theme: 'Creation of the Universe', note: 'Says creation in 6 days — but adding 41:9 + 41:10 + 41:12 = 8 days total' },
  // INHERITANCE
  '4:11':  { beat: 'Inheritance contradictions', grade: '🔴', theme: 'Family Law and Inheritance', note: 'Fixed shares can add up to more than 100% in certain family configurations — a mathematical tension noted by classical jurists (kalalah problem)' },
};

function getTensionForVerse(suraId, ayaNum) {
  return TEXT_BREAKS[`${suraId}:${ayaNum}`] || null;
}

function buildTensionBadge(suraId, ayaNum) {
  const t = getTensionForVerse(suraId, ayaNum);
  if (!t) return '';
  const gradeColor = t.grade === '🔴' ? '#C0392B' : t.grade === '🟠' ? '#E67E22' : '#F1C40F';
  const gradeBg = t.grade === '🔴' ? '#FFF0F0' : t.grade === '🟠' ? '#FFF8F0' : '#FFFDE0';
  const themeEncoded = encodeURIComponent(t.theme);
  return `<div style="margin:8px 0;padding:8px 10px;background:${gradeBg};border:1px solid ${gradeColor};border-left:4px solid ${gradeColor};border-radius:6px;font-size:11px;cursor:pointer;" onclick="window.location.href='theme-analysis.html?theme=${themeEncoded}&tab=internal'">
    <div style="font-weight:800;color:${gradeColor};margin-bottom:3px;">${t.grade} TEXT BREAKS HERE — ${t.beat}</div>
    <div style="color:#333;line-height:1.5;">${t.note}</div>
    <div style="margin-top:5px;font-weight:700;color:#7d5f14;">→ See full internal analysis in theme: ${t.theme}</div>
  </div>`;
}

function buildAIPanel(num, arabic, english, tigrinya) {
  if (!verseChats[num]) verseChats[num] = [];
  const SECTIONS = [
    { id:'contradiction', icon:'⚡', label:'Contradiction Claims',    color:'#C0392B', bg:'#FFF0F0',
      prompt:'List the main contradiction claims and critical arguments made against this verse by skeptics, historians, and critics. Be factual and specific.' },
    { id:'response',      icon:'🛡', label:'Traditional Responses',   color:'#1A7A48', bg:'#F0FFF4',
      prompt:'What are the classical Muslim scholarly responses and defenses to common criticisms of this verse? Include Ibn Kathir, Al-Tabari, and other major scholars.' },
    { id:'tafsir',        icon:'📖', label:'Classical Tafsir',        color:'#886a1f', bg:'#FDF5DE',
      prompt:'Provide detailed classical tafsir of this verse from Ibn Kathir, Al-Tabari, Al-Qurtubi, Al-Jalalayn, and Ibn Abbas. Include their specific interpretations.' },
    { id:'academic',      icon:'🎓', label:'Academic Analysis',       color:'#1A5276', bg:'#EAF2FF',
      prompt:'What does modern academic scholarship (non-Muslim and Muslim) say about this verse? Include Orientalist and contemporary Quranic studies perspectives.' },
    { id:'historical',    icon:'🏺', label:'Historical Context',      color:'#6B5A3E', bg:'#FBF4E8',
      prompt:'Describe the historical context of this verse: the Sira events surrounding its revelation, the social and political situation of 7th century Arabia, and Asbab al-Nuzul.' },
    { id:'abrogation',    icon:'📜', label:'Abrogation (Naskh)',      color:'#5A4A6B', bg:'#F5F0FF',
      prompt:'Is this verse subject to abrogation (naskh)? Which scholars say it is abrogated, which say it is not? What verse abrogates it if applicable? What are the scholarly positions?' },
    { id:'grammar',       icon:'🔤', label:'Grammar (I-rab)',        color:'#1A5276', bg:'#EAF7FF',
      prompt:'Provide a detailed Arabic grammatical analysis (I-rab) of this verse: identify every noun, verb, particle, their grammatical cases, and how the sentence structure conveys meaning.' },
    { id:'roots',         icon:'🌱', label:'Root Word Meanings',      color:'#1A7A48', bg:'#F0FFF4',
      prompt:'Analyze every significant root word (جذر) in this verse: the 3-letter root, its semantic range in classical Arabic, how the Quran uses this root elsewhere, and how the root meaning deepens understanding of this verse.' },
    { id:'hadith',        icon:'📿', label:'Related Hadith',          color:'#8B4513', bg:'#FFF8F0',
      prompt:'What Hadith are connected to this verse? Include Sahih Bukhari, Sahih Muslim, and other collections. Provide narrator chains (isnad) and grade (sahih/hasan/daif) where known.' },
    { id:'biblical',      icon:'✝️', label:'Biblical Parallels',     color:'#4A235A', bg:'#F9F0FF',
      prompt:'What passages in the Bible (Old and New Testament) discuss the same subject as this verse? Show similarities, differences, and how early Islamic scholarship engaged with these texts.' },
    { id:'talmud',        icon:'✡️', label:'Talmudic Parallels',     color:'#1A4A6B', bg:'#F0F4FF',
      prompt:'What passages in the Talmud, Midrash, or other Jewish texts discuss subjects related to this verse? Show parallels and divergences with the Quranic account.' },
    { id:'preslamic',     icon:'🏛️', label:'Pre-Islamic Sources',    color:'#6B4A1A', bg:'#FFF4E0',
      prompt:'What pre-Islamic sources — Syriac, Ethiopian, Persian, Greek, or other ancient texts — contain material related to this verse? How do scholars like Luxenberg, Griffith, or Reynolds discuss these connections?' },
    { id:'humanrights',   icon:'⚖️', label:'Human Rights Analysis',  color:'#C0392B', bg:'#FFF0F0',
      prompt:'Analyze this verse from a modern human rights perspective: how have different Muslim scholars and human rights organizations interpreted its ethical implications? What are the debates about its application today?' },
    { id:'sunnishia',     icon:'☯️', label:'Sunni vs Shia',          color:'#1A5276', bg:'#EAF2FF',
      prompt:'How do Sunni and Shia scholars interpret this verse differently? Include specific positions from major Sunni schools (Hanafi, Maliki, Shafi\'i, Hanbali) and Shia scholarship (Jafari, based on Imami tafsir).' },
    { id:'questions',     icon:'❓', label:'Critical Questions',      color:'#5A6A7A', bg:'#F5F7FA',
      prompt:'Generate 7 critical research questions a scholar should investigate about this verse — questions about its context, interpretation history, linguistic ambiguities, and scholarly debates.' }
  ];

  const sectionBtns = SECTIONS.map(s =>
    `<button onclick="loadAISection(${num},'${s.id}')"
      style="display:flex;align-items:center;gap:8px;width:100%;padding:10px 14px;background:${s.bg};border:1.5px solid ${s.color}33;border-radius:8px;cursor:pointer;text-align:left;margin-bottom:6px;transition:all 0.15s;"
      onmouseover="this.style.borderColor='${s.color}';this.style.background='${s.bg}'"
      onmouseout="this.style.borderColor='${s.color}33'"
    >
      <span style="font-size:16px;flex-shrink:0;">${s.icon}</span>
      <span style="font-size:13px;font-weight:700;color:${s.color};">${s.label}</span>
      <span style="margin-left:auto;font-size:11px;color:#595959;">▶</span>
    </button>`
  ).join('');

  return `<div class="ai-box">
    <div style="margin-bottom:12px;">
      <button onclick="generateFullResearchReport(${num})" style="width:100%;padding:10px;background:linear-gradient(135deg,#886a1f,#D4A830);color:#fff;border:none;border-radius:8px;font-size:13px;font-weight:700;cursor:pointer;">
        📊 Generate Full Research Report (All 15 Sections)
      </button>
    </div>

    <div id="ai-section-result-${num}" style="display:none;margin-bottom:12px;background:#F8F5EE;border:2px solid #E8C97B;border-radius:10px;padding:14px;">
      <div id="ai-section-title-${num}" style="font-size:12px;font-weight:800;color:#7d5f14;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:8px;"></div>
      <div id="ai-section-body-${num}" style="font-size:13px;color:#1a1a1a;line-height:1.8;white-space:pre-wrap;max-height:400px;overflow-y:auto;"></div>
      <button onclick="document.getElementById('ai-section-result-${num}').style.display='none'" style="margin-top:8px;font-size:11px;color:#595959;background:none;border:none;cursor:pointer;">✕ Close</button>
    </div>

    <div style="font-size:11px;font-weight:700;color:#5f6f81;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:8px;">Select a section to analyze:</div>
    ${sectionBtns}

    <div style="border-top:1px solid #E8E4DC;margin-top:12px;padding-top:12px;">
      <div style="font-size:11px;font-weight:700;color:#5f6f81;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:8px;">💬 Free Chat</div>
      <div id="chat-messages-${num}" style="max-height:280px;overflow-y:auto;margin-bottom:10px;display:flex;flex-direction:column;gap:8px;"></div>
      <div class="ai-input-row">
        <input aria-label="Ask any question about this verse" class="ai-input" id="ai-input-${num}" placeholder="Ask any question about this verse..." onkeydown="if(event.key==='Enter')sendChat(${num})">
        <button id="verse-mic-${num}" onclick="startVerseVoice(${num})" style="padding:9px 12px;background:#FDF8EE;border:2px solid #D4A830;border-radius:6px;font-size:15px;cursor:pointer;flex-shrink:0;">🎤</button>
        <button class="ai-btn" id="ai-btn-${num}" onclick="sendChat(${num})">Send</button>
      </div>
      <div style="display:flex;justify-content:flex-end;margin-top:4px;">
        <button onclick="clearChat(${num})" style="font-size:10px;color:#595959;background:none;border:none;cursor:pointer;">Clear chat</button>
      </div>
    </div>
  </div>`;
}

function renderChatMessages(num) {
  const container = document.getElementById('chat-messages-' + num);
  if (!container) return;
  const msgs = verseChats[num] || [];
  if (!msgs.length) { container.innerHTML = ''; return; }
  container.innerHTML = msgs.map(m => {
    const isUser = m.role === 'user';
    const readBtn = !isUser ? `<div style="margin-top:6px;"><button onclick="speakText('${escapeHtml(m.content).replace(/'/g,"\\'").replace(/`/g,'\\`')}','en',this)" style="font-size:10px;padding:2px 8px;border:1px solid #D4C9A8;border-radius:10px;background:#fff;color:#7d5f14;cursor:pointer;">🔊 Read</button></div>` : '';
    return `<div style="display:flex;justify-content:${isUser?'flex-end':'flex-start'};">
      <div style="max-width:85%;padding:10px 14px;border-radius:${isUser?'16px 16px 4px 16px':'16px 16px 16px 4px'};background:${isUser?'#886a1f':'#F5F3EC'};color:${isUser?'#fff':'#1a1a1a'};font-size:14px;line-height:1.6;font-weight:${isUser?'600':'500'};border:${isUser?'none':'2px solid #D4C9A8'};">
        ${escapeHtml(m.content)}
        ${readBtn}
      </div>
    </div>`;
  }).join('');
  container.scrollTop = container.scrollHeight;
}


// ─── Streaming Claude API helper ───────────────────────────────────────────
// Replaces the old buffered '/.netlify/functions/claude-proxy' and '/claude'
// calls. Streams text back as it's generated via a Netlify Edge Function,
// so long scholarly answers no longer die when they exceed a fixed function
// timeout — the browser just keeps receiving chunks until done.
// `onChunk(fullTextSoFar)` is called after every chunk so callers can update
// the UI progressively; the final full text is also returned.
async function streamClaudeAPI(payload, onChunk) {
  const res = await fetch('/api/claude-stream', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  if (!res.ok || !res.body) {
    let errMsg = 'Request failed (status ' + res.status + ')';
    try {
      const errJson = await res.json();
      errMsg = (errJson && (errJson.error?.message || errJson.error)) || errMsg;
    } catch { /* response wasn't JSON either; keep default message */ }
    throw new Error(errMsg);
  }
  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let fullText = '';
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    fullText += decoder.decode(value, { stream: true });
    if (onChunk) onChunk(fullText);
  }
  return fullText;
}

async function loadAISection(num, sectionId) {
  const titleEl = document.getElementById('ai-section-title-' + num);
  const bodyEl  = document.getElementById('ai-section-body-' + num);
  const box     = document.getElementById('ai-section-result-' + num);
  if (!titleEl || !bodyEl || !box) return;

  box.style.display = 'block';
  box.scrollIntoView({ behavior: 'smooth', block: 'start' });

  const SECTIONS = {
    contradiction: { icon:'⚡', label:'Contradiction Claims' },
    response:      { icon:'🛡', label:'Traditional Responses' },
    tafsir:        { icon:'📖', label:'Classical Tafsir' },
    academic:      { icon:'🎓', label:'Academic Analysis' },
    historical:    { icon:'🏺', label:'Historical Context' },
    abrogation:    { icon:'📜', label:'Abrogation (Naskh)' },
    grammar:       { icon:'🔤', label:'Grammar (I-rab)' },
    roots:         { icon:'🌱', label:'Root Word Meanings' },
    hadith:        { icon:'📿', label:'Related Hadith' },
    biblical:      { icon:'✝️', label:'Biblical Parallels' },
    talmud:        { icon:'✡️', label:'Talmudic Parallels' },
    preslamic:     { icon:'🏛️', label:'Pre-Islamic Sources' },
    humanrights:   { icon:'⚖️', label:'Human Rights Analysis' },
    sunnishia:     { icon:'☯️', label:'Sunni vs Shia' },
    questions:     { icon:'❓', label:'Critical Questions' }
  };

  const PROMPTS = {
    contradiction: 'List the main contradiction claims and critical arguments made against this verse by skeptics, historians, and critics. Be factual and specific.',
    response:      'What are the classical Muslim scholarly responses and defenses to common criticisms of this verse? Include Ibn Kathir, Al-Tabari, and other major scholars.',
    tafsir:        'Provide detailed classical tafsir of this verse from Ibn Kathir, Al-Tabari, Al-Qurtubi, Al-Jalalayn, and Ibn Abbas. Include their specific interpretations.',
    academic:      'What does modern academic scholarship (non-Muslim and Muslim) say about this verse? Include Orientalist and contemporary Quranic studies perspectives.',
    historical:    'Describe the historical context of this verse: Sira events surrounding its revelation, the social and political situation of 7th century Arabia, and Asbab al-Nuzul.',
    abrogation:    "Is this verse subject to abrogation (naskh)? Which scholars say it is abrogated? What verse abrogates it if applicable? Give all scholarly positions.",
    grammar:       "Provide a detailed Arabic grammatical analysis (I-rab) of this verse: every noun, verb, particle, their grammatical cases, and how the structure conveys meaning.",
    roots:         'Analyze every significant root word in this verse: the 3-letter root, its semantic range in classical Arabic, Quranic usage, and how root meaning deepens understanding.',
    hadith:        'What Hadith are connected to this verse? Include collections, narrator chains (isnad), and grade (sahih/hasan/daif) where known.',
    biblical:      'What passages in the Bible discuss the same subject as this verse? Show similarities, differences, and how early Islamic scholarship engaged with these texts.',
    talmud:        'What passages in the Talmud, Midrash, or other Jewish texts relate to this verse? Show parallels and divergences.',
    preslamic:     'What pre-Islamic sources (Syriac, Ethiopian, Persian, Greek) contain material related to this verse? Reference relevant scholarly discussions.',
    humanrights:   'Analyze this verse from a modern human rights perspective. How have Muslim scholars and human rights organizations interpreted its ethical implications today?',
    sunnishia:     "How do Sunni and Shia scholars interpret this verse differently? Include the four Sunni schools and Jafari Shia scholarship.",
    questions:     'Generate 7 critical research questions a scholar should investigate about this verse — covering context, interpretation history, linguistic ambiguities, and scholarly debates.'
  };

  const sec = SECTIONS[sectionId];
  titleEl.textContent = sec ? (sec.icon + ' ' + sec.label) : sectionId;
  bodyEl.textContent = '';
  bodyEl.innerHTML = '<span class="spinner"></span> Loading...';

  const card    = document.getElementById('vc-' + num);
  const arabic  = card?.querySelector('.verse-arabic')?.innerText?.trim() || '';
  const english = card?.querySelector('.verse-english')?.innerText?.trim() || '';

  const prompt = `You are a Quranic scholar. Analyze Surah ${currentSura}, Verse ${num}.

Arabic: ${arabic}
English: ${english}

${PROMPTS[sectionId] || 'Analyze this verse in depth.'}

Be specific, scholarly, and cite actual sources where possible.`;

  // Pre-fetch relevant Supabase data for context enrichment
  let dbContext = '';
  try {
    if (sectionId === 'roots' || sectionId === 'grammar') {
      const words = await sbFetch('word_analysis', {
        select: 'arabic_word,root_word,original_meaning,modern_meaning',
        sura_id: 'eq.' + currentSura, aya_number: 'eq.' + num
      });
      if (words.length) {
        dbContext = '\n\nDatabase word analysis for this verse:\n' +
          words.map(w => w.arabic_word + ' (root: ' + (w.root_word||'') + ') = ' + (w.original_meaning||'')).join('\n');
      }
    } else if (sectionId === 'hadith') {
      const hadiths = await sbFetch('hadith_connections', {
        select: 'hadith_text,collection,reference,narrator,hadith_grade,is_ai_generated',
        sura_id: 'eq.' + currentSura, aya_number: 'eq.' + num
      });
      // Phase 1: Separate real from AI, but display both (AI as placeholders)
      const realHadiths = hadiths.filter(h => (h.hadith_grade||'').toLowerCase() !== 'ai_synthesis' && !h.is_ai_generated);
      const aiHadiths = hadiths.filter(h => (h.hadith_grade||'').toLowerCase() === 'ai_synthesis' || h.is_ai_generated);
      
      // Display real hadith first, then AI as placeholders
      const displayHadiths = [...realHadiths, ...aiHadiths];
      
      if (displayHadiths.length) {
        dbContext = '\n\nConnected hadiths from database:\n' +
          displayHadiths.slice(0,5).map(h => {
            const isAI = (h.hadith_grade||'').toLowerCase() === 'ai_synthesis' || h.is_ai_generated;
            const label = isAI ? '⏳ [Placeholder]' : '✓';
            return label + ' [' + (h.collection||'') + '] ' + (h.hadith_text||'').slice(0,200);
          }).join('\n');
      }
    }
  } catch(e) { /* DB context optional */ }

  try {
    bodyEl.textContent = '';
    await streamClaudeAPI({
      model: 'claude-sonnet-4-6',
      max_tokens: 1500,
      messages: [{ role: 'user', content: prompt + dbContext }]
    }, (textSoFar) => { bodyEl.textContent = textSoFar; });
  } catch(e) {
    bodyEl.textContent = 'Error: ' + e.message;
  }
}

async function generateFullResearchReport(num) {
  const card = document.getElementById('vc-' + num);
  const arabic  = card?.querySelector('.verse-arabic')?.innerText?.trim() || '';
  const english = card?.querySelector('.verse-english')?.innerText?.trim() || '';
  const tigrinya= card?.querySelector('.verse-tigrinya')?.innerText?.trim() || '';
  const prompt = `Generate a comprehensive scholarly research report for Sura ${currentSura}, Verse ${num}.

Arabic: ${arabic}
English: ${english}
${tigrinya ? 'Tigrinya: '+tigrinya : ''}

Structure your report with these exact sections:

## 1. Summary
## 2. Classical Interpretation (Ibn Kathir, Al-Tabari, Al-Qurtubi)
## 3. Linguistic Analysis (root words, morphology, grammar)
## 4. Cross-References (related Quranic verses)
## 5. Hadith Connections (relevant hadiths with narrators)
## 6. Sira Context (prophetic biography connection)
## 7. Madhhab Positions (Hanafi, Maliki, Shafi'i, Hanbali, Jafari)
## 8. Qira'at Variants (different readings and their impact)
## 9. External Historical Sources (Jewish, Christian, Syriac parallels)
## 10. Contradiction Claims (what critics say)
## 11. Muslim Responses (scholarly rebuttals)
## 12. Academic Observations (non-Muslim scholarship)
## 13. Research Questions (5 questions for further study)

Be detailed and scholarly. Use actual historical sources where known.`;

  if (!verseChats[num]) verseChats[num] = [];
  verseChats[num].push({ role: 'user', content: '📊 Generate Full Research Report' });
  renderChatMessages(num);
  const btn = card?.querySelector('[onclick="generateFullResearchReport(' + num + ')"]');
  if (btn) { btn.textContent = '⏳ Generating...'; btn.disabled = true; }
  await sendChatWithPrompt(num, prompt);
  if (btn) { btn.textContent = '📊 Generate Full Research Report'; btn.disabled = false; }
}

async function sendChatWithPrompt(num, fullPrompt) {
  const btn = document.getElementById('ai-btn-' + num);
  if (btn) btn.disabled = true;
  const card = document.getElementById('vc-' + num);
  const container = document.getElementById('chat-messages-' + num);
  if (container) {
    const loading = document.createElement('div');
    loading.id = 'chat-loading-' + num;
    loading.style.cssText = 'display:flex;justify-content:flex-start;';
    loading.innerHTML = '<div style="padding:10px 14px;background:#F5F3EC;border-radius:16px 16px 16px 4px;border:2px solid #D4C9A8;"><span class="spinner"></span></div>';
    container.appendChild(loading);
    container.scrollTop = container.scrollHeight;
  }
  try {
    if (!verseChats[num]) verseChats[num] = [];
    verseChats[num].push({ role: 'assistant', content: '' });
    const msgIndex = verseChats[num].length - 1;
    document.getElementById('chat-loading-' + num)?.remove();
    await streamClaudeAPI({
      model: 'claude-sonnet-4-6',
      max_tokens: 4000,
      messages: [{ role: 'user', content: fullPrompt }]
    }, (textSoFar) => {
      verseChats[num][msgIndex].content = textSoFar;
      renderChatMessages(num);
    });
    if (!verseChats[num][msgIndex].content) verseChats[num][msgIndex].content = 'No response.';
    renderChatMessages(num);
  } catch(e) {
    document.getElementById('chat-loading-' + num)?.remove();
    if (!verseChats[num]) verseChats[num] = [];
    verseChats[num].push({ role: 'assistant', content: 'Error: ' + e.message });
    renderChatMessages(num);
  }
  if (btn) btn.disabled = false;
}

function clearChat(num) {
  verseChats[num] = [];
  renderChatMessages(num);
}

async function sendChat(num, preset) {
  const input = document.getElementById('ai-input-' + num);
  const btn = document.getElementById('ai-btn-' + num);
  const question = preset || input.value.trim();
  if (!question) return;
  if (input) input.value = '';

  const card = document.getElementById('vc-' + num);
  const arabic = card?.querySelector('.verse-arabic')?.innerText?.trim() || '';
  const english = card?.querySelector('.verse-english')?.innerText?.trim() || '';
  const tigrinya = card?.querySelector('.verse-tigrinya')?.innerText?.trim() || '';

  if (!verseChats[num]) verseChats[num] = [];

  // Add system context on first message
  const systemPrompt = `You are a Quranic scholar assistant. The user is studying Sura ${currentSura}, Verse ${num}.
Arabic text: ${arabic}
English meaning: ${english}
${tigrinya ? 'Tigrinya: ' + tigrinya : ''}
Answer questions about this verse with scholarly depth. Be concise but thorough. Mention relevant tafsir, linguistic analysis, or historical context when appropriate.`;

  verseChats[num].push({ role: 'user', content: question });
  renderChatMessages(num);
  if (btn) btn.disabled = true;

  // Add loading bubble
  const container = document.getElementById('chat-messages-' + num);
  if (container) {
    const loading = document.createElement('div');
    loading.id = 'chat-loading-' + num;
    loading.style.cssText = 'display:flex;justify-content:flex-start;';
    loading.innerHTML = '<div style="padding:10px 14px;background:#F5F3EC;border-radius:16px 16px 16px 4px;border:2px solid #D4C9A8;"><span class="spinner"></span></div>';
    container.appendChild(loading);
    container.scrollTop = container.scrollHeight;
  }

  try {
    const messages = verseChats[num].map(m => ({ role: m.role, content: m.content }));
    verseChats[num].push({ role: 'assistant', content: '' });
    const msgIndex = verseChats[num].length - 1;
    document.getElementById('chat-loading-' + num)?.remove();
    await streamClaudeAPI({
      model: 'claude-sonnet-4-6',
      max_tokens: 1000,
      system: systemPrompt,
      messages: messages
    }, (textSoFar) => {
      verseChats[num][msgIndex].content = textSoFar;
      renderChatMessages(num);
    });
    if (!verseChats[num][msgIndex].content) verseChats[num][msgIndex].content = 'No response received.';
  } catch(e) {
    verseChats[num].push({ role: 'assistant', content: 'Could not connect to AI. Check your internet connection and try again.' });
  }

  const loadingEl = document.getElementById('chat-loading-' + num);
  if (loadingEl) loadingEl.remove();
  renderChatMessages(num);
  if (btn) btn.disabled = false;
}

function fillAI(num, text) {
  const input = document.getElementById('ai-input-' + num);
  if (input) input.value = text;
}

async function runAI(num) {
  sendChat(num);
}

// ─── Full Word Search ─────────────────────────────────────────────────────────
let searchTimeout = null;

function onSearchInput(val) {
  clearTimeout(searchTimeout);
  const trimmed = val.trim();
  if (trimmed.length < 2) {
    document.getElementById('searchResultsPanel').style.display = 'none';
    document.getElementById('verseArea').style.display = '';
    return;
  }
  // Fast path: "5:20" style verse references jump straight to the verse
  // instead of running a full-text search for the literal string "5:20".
  const verseRefMatch = trimmed.match(/^(\d{1,3})\s*:\s*(\d{1,3})$/);
  if (verseRefMatch) {
    const sura = parseInt(verseRefMatch[1], 10);
    const aya = parseInt(verseRefMatch[2], 10);
    if (sura >= 1 && sura <= 114 && aya >= 1) {
      document.getElementById('searchResultsPanel').style.display = 'none';
      document.getElementById('verseArea').style.display = '';
      navToVerse(sura, aya);
      return;
    }
  }
  searchTimeout = setTimeout(() => runWordSearch(trimmed), 500);
}

function highlightWord(text, word) {
  if (!text || !word) return text || '';
  const escaped = word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const regex = new RegExp(`(${escaped})`, 'gi');
  return text.replace(regex, '<mark style="background:#FFE066;color:#1a1a1a;border-radius:3px;padding:0 2px;font-weight:700;">$1</mark>');
}

async function runWordSearch(query) {
  const panel = document.getElementById('searchResultsPanel');
  const resultsDiv = document.getElementById('searchResults');
  const countDiv = document.getElementById('searchCount');
  panel.style.display = 'flex';
  document.getElementById('verseArea').style.display = 'none';
  resultsDiv.innerHTML = '<div style="padding:30px;text-align:center;color:#BBB;font-style:italic"><span class="spinner"></span> Searching all verses...</div>';
  countDiv.textContent = '';

  try {
    const safeQuery = String(query).replace(/,/g, ' ').trim();
    if (!safeQuery) return;
    const fields = 'sura_id,aya_number,arabic,english,aya_text,amharic,oromo,somali';

    // ── Arabic: use diacritic-stripping RPC ──────────────────────────
    if (/[\u0600-\u06FF]/.test(safeQuery)) {
      try {
        const arRes = await fetch(`${SUPABASE_URL}/rest/v1/rpc/search_arabic`, {
          method: 'POST',
          headers: { ...HEADERS, 'Content-Type': 'application/json' },
          body: JSON.stringify({ search_term: safeQuery })
        });
        if (arRes.ok) {
          const arRows = await arRes.json();
          const results = Array.isArray(arRows) ? arRows.map(v => ({...v, tigrinya: v.tigrinya || v.aya_text})) : [];
          countDiv.textContent = `${results.length} verse${results.length===1?'':'s'} found`;
          if (results.length === 0) {
            resultsDiv.innerHTML = `<div style="padding:30px;text-align:center;color:#BBB;font-style:italic">No verses found for "${escapeHtml(safeQuery)}".<br><span style="font-size:12px">Try fewer letters or remove diacritics.</span></div>`;
            return;
          }
          window._lastTopicQuery = safeQuery; window._lastTopicVerses = results;
          renderSidebarRefList(results, safeQuery);
          const hlAr = t => t ? t.replace(new RegExp('(' + safeQuery.replace(/[.*+?^${}()|[\]\\]/g,'\\$&') + ')', 'gi'), '<mark style="background:#FFE066;color:#0D0D0D;border-radius:3px;padding:0 2px;font-weight:700;">$1</mark>') : '';
          resultsDiv.innerHTML = results.map(v => {
            const si = allSuras.find(s => (s.sura_id||s.id) === v.sura_id);
            return `<div style="background:#fff;border:1px solid #E8E4DC;border-radius:10px;margin-bottom:10px;overflow:hidden;cursor:pointer;" onclick="gotoResult(${v.sura_id},${v.aya_number},event)">
              <div style="background:#F2F5FA;border-bottom:1px solid #E8C97B;padding:8px 14px;display:flex;align-items:center;gap:8px;">
                <div style="width:24px;height:24px;border-radius:50%;background:#8FA3B8;color:#fff;display:flex;align-items:center;justify-content:center;font-size:10px;font-weight:700;">${v.sura_id}</div>
                <div style="flex:1;"><div style="font-size:12px;font-weight:700;color:#5A7080;">${si?.sura_name_english||si?.sura_name_translated||''}</div><div style="font-size:11px;color:#595959;">Surah ${v.sura_id}:${v.aya_number}</div></div>
                <div style="font-size:11px;font-weight:700;color:#fff;background:#5f6f81;border-radius:10px;padding:2px 8px;">${v.sura_id}:${v.aya_number}</div>
              </div>
              <div style="padding:12px 14px;">
                ${v.arabic ? `<div style="font-family:'Amiri',serif;font-size:22px;direction:rtl;text-align:right;line-height:2;margin-bottom:8px;">${hlAr(v.arabic)}</div>` : ''}
                ${v.english ? `<div style="font-size:13px;color:#444;line-height:1.6;font-style:italic;margin-bottom:4px;">${v.english}</div>` : ''}
                ${v.aya_text ? `<div style="font-size:16px;color:#000;font-weight:700;line-height:1.8;text-shadow:-1px -1px 0 #fff,1px -1px 0 #fff,-1px 1px 0 #fff,1px 1px 0 #fff;">${v.aya_text}</div>` : ''}
              </div>
            </div>`;
          }).join('');
          return;
        }
      } catch(e) { console.warn('Arabic RPC failed:', e); }
    }

    // For multi-word queries, search each word independently then combine
    let searchTerms = [];
    let wordGroups = []; // array of {word, variants[]} — used to rank verses that match ALL words
    if (safeQuery.includes(' ')) {
      // Add individual words (3+ chars) as separate searches
      const words = safeQuery.split(/\s+/).filter(w => w.length >= 3);
      words.forEach(w => {
        const wVariants = searchVariants(w);
        wordGroups.push({ word: w, variants: wVariants });
        wVariants.forEach(v => { if (!searchTerms.includes(v)) searchTerms.push(v); });
      });
      // Also try full phrase
      if (!searchTerms.includes(safeQuery)) searchTerms.unshift(safeQuery);
    } else {
      searchTerms = searchVariants(safeQuery);
    }
    const variants = searchTerms;

    const searchOne = async (col, term) => {
      try {
        const rows = await sbSearch('ayas', fields, col, term);
        return rows.map(r => ({ ...r, tigrinya: r.tigrinya || r.aya_text }));
      } catch { return []; }
    };

    // Build all (variant × column) tasks
    const cols = ['english', 'aya_text', 'amharic', 'arabic', 'oromo', 'somali'];
    const tasks = [];
    for (const v of variants) {
      for (const c of cols) {
        tasks.push(searchOne(c, v));
      }
    }
    const allResults = await Promise.all(tasks);

    const seen = new Set();
    let all = allResults.flat().filter(v => {
      const key = `${v.sura_id}:${v.aya_number}`;
      if (seen.has(key)) return false;
      seen.add(key);
      return true;
    });

    // ── Rank verses by how many of the searched words they contain ──
    // (AND-priority: verses matching ALL words float to the top)
    if (wordGroups.length > 1) {
      const fieldsToCheck = ['arabic','english','aya_text','amharic','oromo','somali'];
      all.forEach(v => {
        let count = 0;
        wordGroups.forEach(g => {
          const found = g.variants.some(term => {
            if (!term || term.length < 2) return false;
            const re = new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'), 'i');
            return fieldsToCheck.some(f => v[f] && re.test(v[f]));
          });
          if (found) count++;
        });
        v._matchCount = count;
      });
      all.sort((a,b) => {
        if (b._matchCount !== a._matchCount) return b._matchCount - a._matchCount;
        var sa=window.controversyScore(a), sb=window.controversyScore(b);
        if (sb!==sa) return sb-sa;
        return (a.sura_id||0)-(b.sura_id||0)||(a.aya_number||0)-(b.aya_number||0);
      });
    } else {
      all = all.sort(function(a,b){var sa=window.controversyScore(a),sb=window.controversyScore(b);if(sb!==sa)return sb-sa;return(a.sura_id||0)-(b.sura_id||0)||(a.aya_number||0)-(b.aya_number||0);});
    }

    countDiv.textContent = `${all.length} verse${all.length===1?'':'s'} found for "${query}"`;

    // Store for analysis and show the Analyze button
    window._lastTopicQuery = query;
    window._lastTopicVerses = all;
    const analyzeBtn = document.getElementById('analyzeVerseBtn');
    if (analyzeBtn) analyzeBtn.style.display = all.length >= 1 ? 'inline-block' : 'none';
    document.getElementById('topicAnalysisPanel').style.display = 'none';

    // Also populate the sidebar reference list if we're in Topic or Lexicon tab.
    renderSidebarRefList(all, query);

    if (!all.length) {
      const variantHint = variants.length > 1
        ? `<div style="font-size:12px;color:#595959;margin-top:10px">Tried these forms: ${variants.map(v => `<code style="background:#FDF8EE;padding:2px 6px;border-radius:4px;color:#7d5f14">${escapeHtml(v)}</code>`).join(' ')}</div>`
        : '';
      resultsDiv.innerHTML = `<div style="padding:30px;text-align:center;color:#BBB;font-style:italic">
        No verses found for "${escapeHtml(query)}".<br>
        <span style="font-size:12px">Try the root form, fewer letters, or a different language.</span>
        ${variantHint}
      </div>`;
      return;
    }

    // Build a regex that highlights any of the variants in any language
    const allTerms = variants.slice();
    if (!allTerms.includes(query)) allTerms.unshift(query);
    function highlightAll(text) {
      if (!text) return '';
      let out = text;
      allTerms.forEach(term => {
        if (!term || term.length < 2) return;
        const escaped = term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        out = out.replace(new RegExp(`(${escaped})`, 'gi'),
          '<mark style="background:#FFE066;color:#1a1a1a;border-radius:3px;padding:0 2px;font-weight:700;">$1</mark>');
      });
      return out;
    }

    resultsDiv.innerHTML = all.map(v => {
      const suraInfo = allSuras.find(s => (s.sura_id||s.id) === v.sura_id);
      const ar = highlightAll(v.arabic || '');
      const en = highlightAll(v.english || '');
      const ti = highlightAll(v.tigrinya || '');
      const am = highlightAll(v.amharic || '');
      const or = highlightAll(v.oromo || '');
      const so = highlightAll(v.somali || '');
      return `
      <div style="background:#fff;border:1px solid #E8E4DC;border-radius:10px;margin-bottom:10px;overflow:hidden;cursor:pointer;" onclick="gotoResult(${v.sura_id},${v.aya_number},event)">
        <div style="background:#FDF8EE;border-bottom:1px solid #E8C97B;padding:8px 14px;display:flex;align-items:center;gap:8px;">
          <div style="width:24px;height:24px;border-radius:50%;background:#846e32;color:#fff;display:flex;align-items:center;justify-content:center;font-size:10px;font-weight:700;flex-shrink:0">${v.sura_id}</div>
          <div style="flex:1;min-width:0;">
            <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
              <span style="font-family:'Amiri',serif;font-size:15px;color:#1a1a1a;font-weight:700">${ARABIC_NAMES[v.sura_id]||''}</span>
              <span style="font-size:12px;color:#7d5f14;font-weight:700">${suraInfo?.sura_name_english || suraInfo?.sura_name_translated || ''}</span>
            </div>
            <div style="font-size:11px;color:#8B7355;margin-top:1px">Surah ${v.sura_id}, Verse ${v.aya_number}</div>
          </div>
          <div style="font-size:12px;font-weight:700;color:#fff;background:#7d5f14;border-radius:10px;padding:2px 8px;flex-shrink:0">${v.sura_id}:${v.aya_number}</div>
          <div style="font-size:10px;color:#595959;flex-shrink:0">↗</div>
        </div>
        <div style="padding:12px 14px;">
          ${v.arabic ? `<div class="lang-arabic" style="font-family:'Amiri',serif;font-size:20px;direction:rtl;text-align:right;line-height:1.8;margin-bottom:6px;${!langState.arabic?'display:none;':''}">${ar}</div>` : ''}
          ${v.english ? `<div class="lang-english" style="font-size:13px;color:#444;line-height:1.6;font-style:italic;margin-bottom:4px;${!langState.english?'display:none;':''}">${en}</div>` : ''}
          ${v.tigrinya ? `<div class="lang-tigrinya" style="font-size:12px;color:#1A1A1A;line-height:1.5;margin-bottom:3px;font-family:'Noto Sans Ethiopic',sans-serif;${!langState.tigrinya?'display:none;':''}">${ti}</div>` : ''}
          ${v.amharic ? `<div class="lang-amharic" style="font-size:12px;color:#6B8355;line-height:1.5;margin-bottom:3px;${!langState.amharic?'display:none;':''}">${am}</div>` : ''}
          ${v.oromo ? `<div class="lang-oromo" style="font-size:12px;color:#5B7355;line-height:1.5;margin-bottom:3px;${!langState.oromo?'display:none;':''}">${or}</div>` : ''}
          ${v.somali ? `<div class="lang-somali" style="font-size:12px;color:#355573;line-height:1.5;${!langState.somali?'display:none;':''}">${so}</div>` : ''}
        </div>
      </div>`;
    }).join('');
  } catch(e) {
    resultsDiv.innerHTML = `<div style="color:#C0392B;padding:20px">Search error: ${e.message}</div>`;
  }
}

async function navToVerse(suraId, ayahNum) {
  // Save current sura AND scroll position for back navigation
  navHistory.push({ sura: currentSura, scroll: document.getElementById('verseArea').scrollTop });
  document.getElementById('backBtn').style.display = 'block';
  document.getElementById('backBtn').textContent = '← Back to ' + (allSuras.find(s => (s.sura_id||s.id) === currentSura)?.sura_name || 'Previous');
  window._pendingHistAya = ayahNum;

  // Duplicate-request avoidance: already displayed (full sura or context range).
  if (isVerseAlreadyLoaded(suraId, ayahNum)) {
    requestAnimationFrame(() => {
      const card = document.getElementById('vc-' + ayahNum);
      if (card) { card.scrollIntoView({ behavior: 'smooth', block: 'center' }); highlightVerse(card); }
    });
    return;
  }

  // Direct-verse context path (same rationale as gotoVerse()): a click on one
  // specific verse reference (search result, cross-ref, story comparison,
  // deep link) shows that verse with 2 verses of surrounding context on each
  // side, not the whole sura.
  await loadVerseContext(suraId, ayahNum);
}

// Wrapper used by clickable result cards. Skips navigation if:
//  - the user has actively selected text (so selection toolbar still works)
//  - the user clicked a button or link inside the card (handled elsewhere)
function gotoResult(suraId, ayahNum, evt) {
  // Block navigation only when the user clicked a button/link inside the card
  // (those have their own handlers). Don't try to detect "the user has a
  // selection" — on phones, browsers sometimes maintain a small selection
  // even on a regular tap, which used to swallow our navigation.
  if (evt && evt.target) {
    const tag = (evt.target.tagName || '').toLowerCase();
    if (tag === 'button' || tag === 'a' || evt.target.closest('button, a')) return;
    // Also ignore taps on highlighted <mark> spans only if the user has a real,
    // multi-character selection (i.e., they're trying to copy)
    if (tag === 'mark') {
      const sel = window.getSelection && window.getSelection();
      if (sel && !sel.isCollapsed && sel.toString().trim().length > 3) return;
    }
  }
  // Clear any stray selection so the floating selection bar doesn't reappear
  try {
    const sel = window.getSelection && window.getSelection();
    if (sel && sel.removeAllRanges) sel.removeAllRanges();
  } catch(e) {}
  // Store the active search query so we can highlight it in the opened verse
  window._activeSearchQuery = window._lastTopicQuery || document.getElementById('globalSearch')?.value?.trim() || '';
  // Hide search panel, show verse area, navigate
  const sp = document.getElementById('searchResultsPanel');
  if (sp) sp.style.display = 'none';
  const va = document.getElementById('verseArea');
  if (va) va.style.display = '';
  navToVerse(suraId, ayahNum).then(() => {
    if (!window._activeSearchQuery) return;
    setTimeout(() => {
      const card = document.getElementById('vc-' + ayahNum);
      if (!card) return;
      const q = window._activeSearchQuery;
      const escaped = q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      const regex = new RegExp(`(${escaped})`, 'gi');
      // Highlight in all text nodes inside the card
      card.querySelectorAll('div, p, span').forEach(el => {
        if (el.children.length > 0) return; // skip parent elements
        if (!el.textContent.trim()) return;
        if (regex.test(el.innerHTML)) {
          el.innerHTML = el.innerHTML.replace(regex,
            '<mark style="background:#FFE066;color:#1a1a1a;border-radius:3px;padding:0 2px;font-weight:700;">$1</mark>');
        }
      });
    }, 1000);
  });
}

// Populate the sidebar list panel (Topic or Lexicon) with a compact list of
// verse references like "2:255 — preview text..." that, when tapped, jump
// to the corresponding verse in the main panel.
function renderSidebarRefList(results, query) {
  // Decide which sidebar panel to update based on active tab
  const topicPanel = document.getElementById('panel-topics');
  const lexiconPanel = document.getElementById('panel-lexicon');
  let targetListId = null;
  if (topicPanel && topicPanel.style.display !== 'none') targetListId = 'topicList';
  else if (lexiconPanel && lexiconPanel.style.display !== 'none') targetListId = 'lexiconList';
  if (!targetListId) return;
  const list = document.getElementById(targetListId);
  if (!list) return;

  if (!results || !results.length) {
    list.innerHTML = `<div style="padding:14px;color:#BBB;font-style:italic;font-size:12px;text-align:center">No verses found.</div>`;
    return;
  }

  // Pick a short preview snippet per verse — prefer English, fall back to other languages
  function pickPreview(v) {
    const candidates = [v.english, v.tigrinya, v.amharic, v.oromo, v.somali, v.arabic];
    for (const c of candidates) {
      if (c && c.trim()) {
        const t = c.trim();
        return t.length > 70 ? t.slice(0, 70) + '…' : t;
      }
    }
    return '';
  }

  function countWords(results, field) {
    return results.reduce((sum, v) => {
      const text = v[field] || '';
      return sum + (text.trim() ? text.trim().split(/\s+/).length : 0);
    }, 0);
  }

  const langCounts = [
    { label: 'Arabic', field: 'arabic' },
    { label: 'English', field: 'english' },
    { label: 'Tigrinya', field: 'aya_text' },
    { label: 'Amharic', field: 'amharic' },
    { label: 'Oromo', field: 'oromo' },
    { label: 'Somali', field: 'somali' },
  ].map(l => ({ label: l.label, count: countWords(results, l.field) }))
   .filter(l => l.count > 0)
   .map(l => `${l.label} ${l.count.toLocaleString()}`)
   .join(' · ');

  const header = `<div style="padding:8px 14px;border-bottom:1px solid #E8E4DC;background:#FDF8EE;font-size:11px;font-weight:700;color:#7d5f14;letter-spacing:0.3px">${results.length} VERSES — TAP TO READ<div style="font-size:10px;font-weight:600;color:#846e32;margin-top:2px;letter-spacing:0.2px">${langCounts}</div></div>`;

  list.innerHTML = header + results.map((v, i) => {
    const eng = v.english ? (v.english.trim().length > 80 ? v.english.trim().slice(0, 80) + '…' : v.english.trim()) : '';
    const ara = v.arabic ? (v.arabic.trim().length > 60 ? v.arabic.trim().slice(0, 60) + '…' : v.arabic.trim()) : '';

    function hlText(text) {
      if (!text || !query) return escapeHtml(text);
      const escaped = query.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      return escapeHtml(text).replace(new RegExp(`(${escaped})`, 'gi'),
        '<mark style="background:#FFE066;color:#1a1a1a;border-radius:3px;padding:0 2px;font-weight:700;">$1</mark>');
    }

    return `
    <div onclick="gotoResult(${v.sura_id},${v.aya_number},event)"
         style="padding:9px 12px;border-bottom:1px solid #F0EDE5;cursor:pointer;display:flex;gap:8px;align-items:flex-start;">
      <div style="font-size:10px;font-weight:700;color:#fff;min-width:22px;height:22px;flex-shrink:0;background:#846e32;border-radius:50%;display:flex;align-items:center;justify-content:center;">${i+1}</div>
      <div style="flex:1;min-width:0;">
        <div style="font-size:10px;font-weight:700;color:#7d5f14;margin-bottom:3px;">${v.sura_id}:${v.aya_number}</div>
        ${eng ? `<div style="font-size:11px;color:#444;line-height:1.5;margin-bottom:3px;">${hlText(eng)}</div>` : ''}
        ${ara ? `<div style="font-size:13px;color:#1a1a1a;font-family:'Amiri',serif;direction:rtl;text-align:right;line-height:1.7;">${hlText(ara)}</div>` : ''}
      </div>
    </div>`;
  }).join('');
}

function goBack() {
  const prev = navHistory.pop();
  document.getElementById('backBtn').style.display = navHistory.length > 0 ? 'block' : 'none';
  if (prev) {
    loadSura(prev.sura).then(() => {
      setTimeout(() => {
        document.getElementById('verseArea').scrollTop = prev.scroll || 0;
      }, 400);
    });
  }
}

let readModeOn = false;
function toggleReadMode() {
  readModeOn = !readModeOn;
  const app = document.querySelector('.app');
  const btn = document.getElementById('readModeBtn');
  if (readModeOn) {
    app.classList.add('read-mode');
    btn.textContent = '✕ Exit Read';
    btn.classList.add('active');
    if (document.documentElement.requestFullscreen) {
      document.documentElement.requestFullscreen().catch(() => {});
    }
  } else {
    app.classList.remove('read-mode');
    btn.textContent = '📖 Read';
    btn.classList.remove('active');
    if (document.exitFullscreen) {
      document.exitFullscreen().catch(() => {});
    }
  }
}

const langStateDefault = {
  arabic: true, english: true,
  translit: false, tigrinya: false, amharic: false, oromo: false, somali: false, german: false, urdu: false,
  bengali: false, malay: false, spanish: false, chinese: false, swahili: false, hausa: false,
  tigrinya2: false, swedish: false, norwegian: false
};
const langState = (() => {
  try {
    const saved = JSON.parse(localStorage.getItem('langState'));
    return saved && typeof saved === 'object' ? { ...langStateDefault, ...saved } : { ...langStateDefault };
  } catch { return { ...langStateDefault }; }
})();

function resetLangs() {
  Object.keys(langState).forEach(k => { langState[k] = true; });
  try { localStorage.setItem('langState', JSON.stringify(langState)); } catch {}
  applyLangState();
}

function toggleLang(lang) {
  langState[lang] = !langState[lang];
  const btn = document.getElementById('btn-' + lang);
  if (btn) btn.classList.toggle('active', langState[lang]);
  try { localStorage.setItem('langState', JSON.stringify(langState)); } catch {}
  applyLangState();
}

function applyLangState() {
  const failedLangs = [];
  Object.keys(langState).forEach(lang => {
    const btn = document.getElementById('btn-' + lang);
    if (btn) btn.classList.toggle('active', langState[lang]);

    const divs = document.querySelectorAll('.lang-' + lang);
    if (divs.length === 0 && langState[lang]) {
      // Language is enabled but no divs found - this might be the issue
      console.warn(`[ApplyLangState] No divs found for language: ${lang}`);
      failedLangs.push(lang);
    }
    divs.forEach(el => {
      // Use !important on the inline style: the mobile media query forces
      // display:block !important on .verse-tigrinya/.verse-english, which
      // otherwise overrides a plain inline display:none.
      if (langState[lang]) el.style.removeProperty('display');
      else el.style.setProperty('display', 'none', 'important');
    });
  });
  if (failedLangs.length > 0) {
    console.log('[ApplyLangState] Languages with no visible divs:', failedLangs);
  }
}

function closeWordModal(e) {
  if (e.target === document.getElementById('wordModal')) {
    document.getElementById('wordModal').classList.remove('open');
  }
}

async function explainWord(suraId, ayaNum, position, hafs, warsh, qalun, duri, shubah) {
  const modal = document.getElementById('wordModal');
  const modalArabic = document.getElementById('modalArabic');
  const modalBody = document.getElementById('modalBody');
  if (!modal || !modalBody) return;
  modal.classList.add('open');

  // The "headline" word to display is whichever variant is most distinctive —
  // for now show all five side by side under the word title.
  modalArabic.innerHTML = `<div style="font-size:14px;color:#8B7355;font-weight:600;letter-spacing:0.5px;text-transform:uppercase;margin-bottom:6px">Qirāʾāt comparison</div>
    <div style="font-size:11px;color:#595959;font-weight:600">Sura ${suraId}, Verse ${ayaNum}, Word #${position+1}</div>`;

  modalBody.innerHTML = `<div class="word-modal-loading"><span class="spinner"></span> Looking up saved analysis...</div>`;

  // Try to fetch saved analysis from Supabase
  let saved = null;
  try {
    const rows = await sbFetch('riwayat_word_analysis', {
      select: '*',
      sura_id: `eq.${suraId}`,
      aya_number: `eq.${ayaNum}`,
      word_position: `eq.${position}`
    });
    if (Array.isArray(rows) && rows.length) saved = rows[0];
  } catch(e) {}

  // Helper to render the five readings as a side-by-side comparison
  const wordRow = (label, color, bg, text, isDifferent) => `
    <div style="display:flex;align-items:center;gap:10px;padding:8px 10px;background:${bg};border-radius:6px;margin-bottom:6px;border-left:3px solid ${color}">
      <div style="font-size:10px;font-weight:700;letter-spacing:1px;color:${color};text-transform:uppercase;min-width:54px;flex-shrink:0">${label}</div>
      <div style="font-family:'Amiri',serif;font-size:22px;direction:rtl;text-align:right;flex:1;color:#1a1a1a;font-weight:${isDifferent?700:400}">${escapeHtml(text || '—')}</div>
    </div>`;

  const allWords = [hafs, warsh, qalun, duri, shubah].filter(Boolean);
  const isHDiff = allWords.some(w => w !== hafs);
  const isWDiff = allWords.some(w => w !== warsh);
  const isQDiff = allWords.some(w => w !== qalun);
  const isDDiff = allWords.some(w => w !== duri);
  const isSDiff = allWords.some(w => w !== shubah);

  const comparisonHtml = `
    <div style="margin:12px 0">
      ${wordRow('Hafs', '#1A6FA8', '#E8F4FD', hafs, isHDiff)}
      ${wordRow('Warsh', '#C0621A', '#FDEBD0', warsh, isWDiff)}
      ${wordRow('Qalun', '#1A7A48', '#D5F5E3', qalun, isQDiff)}
      ${wordRow('Duri', '#6A2A9A', '#E8DAEF', duri, isDDiff)}
      ${wordRow('Shuʿbah', '#A8334A', '#F9E0DD', shubah, isSDiff)}
    </div>`;

  if (saved) {
    // We have a saved analysis — render it
    const cls = saved.meaning_classification;
    let badge = '';
    if (cls === 'none') {
      badge = `<div style="display:inline-block;padding:6px 14px;background:#EEE;color:#555;border-radius:20px;font-size:12px;font-weight:700;letter-spacing:0.5px;border:1px solid #BBB">○ Pronunciation only — meaning unchanged</div>`;
    } else if (cls === 'nuance') {
      badge = `<div style="display:inline-block;padding:6px 14px;background:#FFF3CD;color:#8B6914;border-radius:20px;font-size:12px;font-weight:700;letter-spacing:0.5px;border:1px solid #D4A830">◐ Slight nuance — minor shift in shade of meaning</div>`;
    } else if (cls === 'substantive') {
      badge = `<div style="display:inline-block;padding:6px 14px;background:#FFD6D6;color:#A02020;border-radius:20px;font-size:12px;font-weight:700;letter-spacing:0.5px;border:1px solid #C03030">● Meaning differs — readings carry different senses</div>`;
    }

    // Render the explanation with section headers (RASM, VOCALIZATION, MORPHOLOGY,
    // SEMANTIC EFFECT) styled as labeled blocks for technical clarity.
    const renderSection = (raw) => {
      const m = raw.match(/^([A-Z][A-Z\s()/-]+):\n([\s\S]*)$/);
      if (m) {
        return `<div style="margin-bottom:12px">
          <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#7A6644;text-transform:uppercase;margin-bottom:4px">${escapeHtml(m[1].trim())}</div>
          <div style="font-size:13px;color:#1a1a1a;line-height:1.65">${escapeHtml(m[2].trim())}</div>
        </div>`;
      }
      return `<p style="margin:0 0 10px 0;font-size:14px;color:#1a1a1a;line-height:1.7">${escapeHtml(raw.trim())}</p>`;
    };
    const explanationHtml = (saved.explanation || '')
      .split(/\n{2,}/)
      .filter(p => p.trim())
      .map(renderSection)
      .join('');

    modalBody.innerHTML = `
      ${comparisonHtml}
      <div style="margin:14px 0 10px 0">${badge}</div>
      <div class="word-modal-section" style="margin-top:6px">${explanationHtml || '<i style="color:#595959">No explanation text saved.</i>'}</div>
      ${saved.sources ? `<div style="margin-top:14px;padding-top:12px;border-top:1px solid #E8E4DC">
        <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;color:#7A6644;text-transform:uppercase;margin-bottom:4px">Documentary references (for which reading appears where)</div>
        <div style="font-size:12px;color:#555;font-style:italic;line-height:1.6">${escapeHtml(saved.sources)}</div>
        <div style="font-size:10px;color:#595959;margin-top:6px;line-height:1.5">Note: works named to identify which reading is recorded in which compilation. The semantic analysis above is grounded in linguistic facts, not scholar authority.</div>
      </div>` : ''}
      <div style="margin-top:14px;text-align:center">
        <button onclick="generateRiwayatAnalysis(${suraId},${ayaNum},${position},'${hafs.replace(/'/g,"\\'")}','${warsh.replace(/'/g,"\\'")}','${qalun.replace(/'/g,"\\'")}','${duri.replace(/'/g,"\\'")}',this)" 
          style="padding:6px 14px;background:#fff;color:#595959;border:1px solid #DDD;border-radius:6px;font-size:11px;cursor:pointer">Regenerate analysis</button>
      </div>`;
  } else {
    // No saved analysis — show comparison + Generate button
    modalBody.innerHTML = `
      ${comparisonHtml}
      <div style="background:linear-gradient(135deg,#FDFAF2,#F8F2DC);border:1px solid #D4A830;border-radius:10px;padding:14px;margin-top:14px;text-align:center">
        <div style="font-size:13px;color:#4A3B28;margin-bottom:10px;line-height:1.6">
          No technical analysis saved yet for this word.<br>
          <span style="font-size:11px;color:#8B7355">Generate an objective rasm + morphology + semantic analysis. No scholar-by-authority — only linguistic facts.</span>
        </div>
        <button id="rwa-gen-${suraId}-${ayaNum}-${position}" onclick="generateRiwayatAnalysis(${suraId},${ayaNum},${position},'${hafs.replace(/'/g,"\\'")}','${warsh.replace(/'/g,"\\'")}','${qalun.replace(/'/g,"\\'")}','${duri.replace(/'/g,"\\'")}',this)" 
          style="padding:9px 18px;background:#7d5f14;color:#fff;border:none;border-radius:8px;font-size:13px;font-weight:700;cursor:pointer">📚 Generate technical analysis</button>
      </div>`;
  }
}

// Calls Claude with a careful, honest prompt focused on whether the meaning
// of the word genuinely differs across the qirāʾāt readings. Saves the
// classification + explanation back to riwayat_word_analysis.
async function generateRiwayatAnalysis(suraId, ayaNum, position, hafs, warsh, qalun, duri, btn) {
  const original = btn.innerHTML;
  btn.disabled = true;
  btn.innerHTML = '<span class="spinner"></span> Analyzing... (this can take 15-30 seconds)';

  // The forms list for the prompt. Some readings may be empty.
  const forms = [];
  if (hafs) forms.push(`Hafs ʿan ʿĀṣim: ${hafs}`);
  if (warsh) forms.push(`Warsh ʿan Nāfiʿ: ${warsh}`);
  if (qalun) forms.push(`Qālūn ʿan Nāfiʿ: ${qalun}`);
  if (duri) forms.push(`Al-Duri ʿan Abi ʿAmr: ${duri}`);

  const prompt = `You are a linguistic analyst examining a qirāʾāt variant. Your job is OBJECTIVE TECHNICAL ANALYSIS — facts about letters, morphology, and grammar — not theological commentary or scholarly opinions.

The user is studying word #${position+1} of Sura ${suraId}, Verse ${ayaNum}. Here are the forms across canonical readings:

${forms.join('\n')}

ANALYSIS METHODOLOGY (follow this order strictly):

STEP 1 — RASM (consonantal skeleton) comparison.
Identify whether the bare letters (ignoring all diacritics) are:
(a) IDENTICAL — same letters in the same order
(b) DIFFERENT BY ONE OR MORE LETTERS — list the exact letter-level change

STEP 2 — DIACRITIC / VOCALIZATION comparison.
If the rasm is identical, identify what the vocalization difference is:
- Which exact diacritic (fatha / kasra / damma / sukun / shadda / tanwin) differs
- On which letter
- What grammatical category this changes (verb voice, verb tense, noun case, derivational form, etc.)

STEP 3 — MORPHOLOGICAL effect.
State the wazn (morphological pattern) of each form, e.g. fa'ala vs fu'ila, fā'il vs maf'ūl, mufa'il vs mufa''il. State what this morphological change does grammatically.

STEP 4 — SEMANTIC effect.
ONLY based on Steps 1–3, determine whether the meaning genuinely changes. Be honest:
- If the change is voice (active ↔ passive) and both yield coherent meaning, the meanings are RELATED but DIFFERENT (nuance or substantive)
- If the change is verb tense, the temporal sense changes (nuance or substantive)
- If the change is case ending only, often the meaning is preserved (none) but sometimes the syntactic role changes (nuance)
- If letters genuinely differ, the words may be different lexical items (substantive)

STEP 5 — Classify on the technical evidence:
- "none" — same rasm, same root, same morphology category; differences are purely phonetic
- "nuance" — same root, but morphology / voice / tense / case shifts the sense without changing the lexical item
- "substantive" — different rasm, OR different root, OR a morphological change that yields genuinely distinct lexical meaning

GROUND RULES:
- Do NOT cite scholars by way of authority ("Tabari said X"). Scholars are biased and disagree. Cite only LINGUISTIC FACTS.
- You may name technical works of qirāʾāt scholarship (Ibn Mujāhid's Kitāb al-Sabʿa, al-Dānī's al-Taysīr, Ibn al-Jazarī's al-Nashr) ONLY to identify which reading appears in which canonical compilation — not to settle meaning disputes.
- Do NOT default to "the meanings are the same" out of theological caution. If the morphology changes the sense, say so plainly.
- Do NOT default to "the meanings differ dramatically" for sensational effect. Most qirāʾāt variants are vocalic.
- If the variant is well-known to scholars (e.g., māliki vs maliki in 1:4, yakhda'ūna vs yukhādi'ūna in 2:9), describe the linguistic facts of that specific case.
- If you don't have enough information to be certain, say so explicitly rather than speculating.

Respond in this exact JSON format with no markdown fences, no preamble:
{
  "classification": "none|nuance|substantive",
  "rasm_analysis": "...",
  "vocalization_analysis": "...",
  "morphology_analysis": "...",
  "semantic_effect": "...",
  "sources": "..."
}

Where:
- "rasm_analysis" — 1-3 sentences stating whether the rasm is identical and exactly what differs at letter level
- "vocalization_analysis" — 1-3 sentences naming the specific diacritic difference and on which letter (or "n/a" if rasm differs)
- "morphology_analysis" — 1-3 sentences naming the wazn of each form and what grammatical category changes
- "semantic_effect" — 2-4 sentences explaining what this means for the verse's sense, honestly
- "sources" — comma-separated short list of works ONLY for documenting which reading appears where (not for resolving meaning)`;

  try {
    const text = await streamClaudeAPI({
      model: 'claude-sonnet-4-6',
      max_tokens: 2000,
      messages: [{ role: 'user', content: prompt }]
    });
    let cleaned = (text || '').trim().replace(/^```json\s*/i, '').replace(/```$/, '').trim();
    if (!cleaned) throw new Error('Empty AI response');
    let parsed;
    try { parsed = JSON.parse(cleaned); }
    catch(e) { throw new Error('AI response was not valid JSON: ' + cleaned.slice(0, 100)); }

    const cls = parsed.classification || 'none';
    // Compose a single explanation string from the 4 structured fields,
    // formatted as labeled sections so the saved record stays readable.
    const sections = [];
    if (parsed.rasm_analysis) sections.push(`RASM (consonantal skeleton):\n${parsed.rasm_analysis}`);
    if (parsed.vocalization_analysis) sections.push(`VOCALIZATION:\n${parsed.vocalization_analysis}`);
    if (parsed.morphology_analysis) sections.push(`MORPHOLOGY:\n${parsed.morphology_analysis}`);
    if (parsed.semantic_effect) sections.push(`SEMANTIC EFFECT:\n${parsed.semantic_effect}`);
    // Fallback if older response shape is returned
    if (sections.length === 0 && parsed.explanation) sections.push(parsed.explanation);
    const explanation = sections.join('\n\n');
    const sources = parsed.sources || '';

    // Save (upsert) to Supabase
    const upsertUrl = `${SUPABASE_URL}/rest/v1/riwayat_word_analysis?on_conflict=sura_id,aya_number,word_position`;
    await fetch(upsertUrl, {
      method: 'POST',
      headers: { ...HEADERS, 'Content-Type': 'application/json', 'Prefer': 'resolution=merge-duplicates,return=minimal' },
      body: JSON.stringify({
        sura_id: suraId, aya_number: ayaNum, word_position: position,
        hafs_word: hafs || null, warsh_word: warsh || null,
        qalun_word: qalun || null, duri_word: duri || null,
        meaning_classification: cls,
        explanation: explanation,
        sources: sources
      })
    });

    // Re-render the modal with the saved view by calling explainWord again
    explainWord(suraId, ayaNum, position, hafs, warsh, qalun, duri);

    // Re-color the highlighted spans in the verse panel
    applyRiwayatClassifications(suraId, ayaNum);
  } catch(e) {
    btn.disabled = false;
    btn.innerHTML = original;
    alert('Could not generate analysis: ' + e.message);
  }
}

function resolveGotoSuraId() {
  const raw = (document.getElementById('gotoSura').value || '').trim();
  if (!raw) return null;
  // Leading number wins (handles "47", "47 - Muhammad")
  const m = raw.match(/^(\d{1,3})/);
  if (m) {
    const n = parseInt(m[1]);
    if (n >= 1 && n <= 114) return n;
  }
  // Otherwise try matching by name
  const needle = raw.toLowerCase();
  const hit = allSuras.find(s => {
    const english = (s.sura_name_english || s.sura_name_translated || s.sura_name || '').toLowerCase();
    return english === needle || english.includes(needle);
  });
  return hit ? (hit.sura_id || hit.id) : null;
}

// A verse shown in many languages can be taller than a phone screen; centering
// it would hide its first lines, so a tall card is brought to the top instead.
function scrollVerseIntoView(card) {
  const tall = card.offsetHeight > window.innerHeight * 0.7;
  card.style.scrollMarginTop = '8px';
  card.scrollIntoView({ behavior: 'smooth', block: tall ? 'start' : 'center' });
}
async function gotoVerse() {
  const sura = resolveGotoSuraId();
  const aya = parseInt(document.getElementById('gotoAya').value);
  if (!sura) {
    alert('Please enter a valid Chapter number (1-114) or name');
    return;
  }
  if (aya && aya >= 1) window._pendingHistAya = aya;

  // Duplicate-request avoidance: already displayed (full sura or context range).
  if (aya && aya >= 1 && isVerseAlreadyLoaded(sura, aya)) {
    requestAnimationFrame(() => {
      const card = document.getElementById('vc-' + aya);
      if (card) {
        scrollVerseIntoView(card);
        highlightVerse(card);
      } else {
        alert('Verse ' + aya + ' not found in Sura ' + sura);
      }
    });
    return;
  }
  if (!aya && currentSura === sura && CURRENT_AYAS && CURRENT_AYAS.length > 1) {
    return; // already on this sura, no verse specified -- nothing to do
  }

  // Direct-verse context path: a specific chapter+verse request shows that
  // verse with 2 verses of surrounding context on each side (clamped to sura
  // boundaries), not the whole chapter -- previously even "53:5" paid the
  // full cost of loading all 62 verses of Sura 53, and far worse for long
  // suras like Al-Baqarah's 286. Full-sura browsing (sidebar selection)
  // still uses loadSura() unchanged below.
  if (aya && aya >= 1) {
    await loadVerseContext(sura, aya);
  } else {
    await loadSura(sura);
  }
}

// Lightweight single-verse loader for direct chapter:verse navigation.
// Mirrors loadSura()'s data shape (same fields, same render path) but scopes
// every request -- the Supabase query, the two external Arabic/transliteration
// lookups, and the extra-language verse_translations lookup -- to exactly the
// one requested aya instead of the whole sura. Full-sura browsing is
// untouched; this is only used by gotoVerse() for a direct verse request.
// Shared direct-navigation context loader. Used by every path that jumps to
// a specific verse (Go search, search-result clicks, cross-refs, story
// comparisons, deep links) instead of duplicating context-loading logic per
// caller. Fetches target verse plus `before`/`after` neighbors (clamped to
// sura boundaries) in ONE combined query per data source -- measured against
// live data, a 5-row range query costs the same as a 1-row query (both
// ~70-160ms), so there is no benefit to a slower two-phase "target first,
// then context" fetch, and a single combined fetch also makes duplicate
// target-fetching structurally impossible rather than something to guard against.
async function loadVerseContext(suraId, targetAya, before, after) {
  before = (before === undefined) ? 2 : before;
  after = (after === undefined) ? 2 : after;
  const info = allSuras.find(s => (s.sura_id || s.id) === suraId);
  const maxAya = info?.number_of_ayas || 9999;
  // Defensive clamp: some callers (cross-references, hadith-verse links,
  // story comparisons) can pass a verse number that doesn't actually exist
  // in this sura -- e.g. bad/stale linking data pointing at "49:50" when
  // Al-Hujurat only has 18 verses. Without this, the range math below
  // already clamps which rows get FETCHED (so no crash), but every display
  // string (history entry, URL, error messages, the auto-scroll target)
  // still used the raw, out-of-range number -- producing exactly that kind
  // of impossible "Verse 50 · 18 verses total" history entry. Clamping here,
  // before anything reads targetAya, fixes all of those call sites at once.
  if (targetAya < 1) targetAya = 1;
  if (targetAya > maxAya) targetAya = maxAya;
  // Window redistribution: if one side is clamped by a sura boundary, shift
  // the deficit to the other side so the context window stays at its full
  // size instead of just shrinking. E.g. 1:1 with before=2/after=2 has no
  // room before verse 1 -- rather than showing only 1:1-3, the 2 unused
  // "before" slots move to the after side, giving 1:1-5.
  let rangeStart = targetAya - before;
  let rangeEnd = targetAya + after;
  if (rangeStart < 1) {
    rangeEnd += (1 - rangeStart);
    rangeStart = 1;
  }
  if (rangeEnd > maxAya) {
    rangeStart -= (rangeEnd - maxAya);
    rangeEnd = maxAya;
    if (rangeStart < 1) rangeStart = 1; // sura itself shorter than the window
  }

  currentSura = suraId;
  document.querySelectorAll('.sura-item').forEach(el => el.classList.remove('active'));
  const activeEl = document.getElementById('si-' + suraId);
  if (activeEl) activeEl.classList.add('active');

  if (document.getElementById('gotoSura')) syncGotoSuraDisplay(suraId);
  document.getElementById('topArabic').textContent = ARABIC_NAMES[suraId] || info?.sura_name || '';
  document.getElementById('topEnglish').textContent = info?.sura_name_english || info?.sura_name_translated || info?.sura_name || '';
  document.getElementById('topMeta').innerHTML = `<span>${info?.number_of_ayas || ''} verses</span>`;
  // Hoisted to function scope (not just the try-block below) because the
  // reading-progress tracker call further down, in the second try-block,
  // reuses this same label.
  let label = '';
  try {
    const suraEnglish = info?.sura_name_english || info?.sura_name_translated || info?.sura_name || ('Sura ' + suraId);
    const suraArabic = ARABIC_NAMES[suraId] || '';
    label = suraArabic ? suraArabic + ' · ' + suraEnglish : suraEnglish;
    window._pendingHistAya = null; // already used by caller; avoid double-consuming
    const url = window.location.pathname + '?sura=' + suraId + '&aya=' + targetAya;
    const sub = histRef(suraId, targetAya, info?.number_of_ayas);
    // Same-sura entries collapse into one row (see qhistUpdateVerseProgress),
    // so a direct verse deep-link merges with any existing history row for
    // this sura instead of creating a second, separate one.
    if (window.qhistUpdateVerseProgress) qhistUpdateVerseProgress(label, url, '📖', sub);
    else if (window.qhistRecord) qhistRecord(label, url, '📖', sub);
  } catch (e) {}
  document.getElementById('verseArea').innerHTML = `<div class="loading"><span class="spinner"></span>Loading verse...</div>`;

  try {
    const ayaRows = await sbFetch('ayas', {
      select: 'sura_id,aya_number,arabic,aya_text,arabic_transliteration,english,tigrinya,tigrinya2,amharic,oromo,somali,german,urdu',
      sura_id: `eq.${suraId}`,
      aya_number: `gte.${rangeStart}`,
      and: `(aya_number.lte.${rangeEnd})`,
      order: 'aya_number'
    });

    if (!ayaRows.length) {
      document.getElementById('verseArea').innerHTML = `<div class="error-box">⚠️ Verse ${targetAya} not found in Sura ${suraId}.</div>`;
      return;
    }
    ayaRows.sort((a, b) => a.aya_number - b.aya_number);
    window._loadedContextRange = { sura: suraId, min: ayaRows[0].aya_number, max: ayaRows[ayaRows.length - 1].aya_number };

    // External Arabic/transliteration lookups, scoped to exactly the rows in
    // this range (parallel, one call per verse -- still tiny compared to a
    // whole-sura call, and stays proportional to context size, not sura length).
    // These lookups only polish the Arabic and transliteration, so a slow or stalled
    // response must never leave the reader stuck on "Loading verse...": each one
    // gives up after a few seconds and the verse shows with the stored text instead.
    const extFetch = (url) => {
      const ctl = typeof AbortController === 'function' ? new AbortController() : null;
      const timer = setTimeout(() => { if (ctl) ctl.abort(); }, 6000);
      return Promise.race([
        fetch(url, ctl ? { signal: ctl.signal } : undefined).then(r => r.json()),
        new Promise((_, reject) => setTimeout(() => reject(new Error('timeout')), 6500))
      ]).finally(() => clearTimeout(timer));
    };
    const [translitResults, arabicResults] = await Promise.all([
      Promise.all(ayaRows.map(a =>
        extFetch(`https://api.alquran.cloud/v1/ayah/${suraId}:${a.aya_number}/en.transliteration`)
          .then(d => ({ n: a.aya_number, text: d.data?.text || '' })).catch(() => ({ n: a.aya_number, text: '' }))
      )),
      Promise.all(ayaRows.map(a =>
        extFetch(`https://api.alquran.cloud/v1/ayah/${suraId}:${a.aya_number}/quran-uthmani`)
          .then(d => ({ n: a.aya_number, text: d.data?.text || '' })).catch(() => ({ n: a.aya_number, text: '' }))
      ))
    ]);
    const translitMap = {}, arabicMap = {};
    translitResults.forEach(r => { translitMap[r.n] = r.text; });
    arabicResults.forEach(r => { arabicMap[r.n] = r.text; });

    const VT_LANGS = { bn: 'bengali', ms: 'malay', es: 'spanish', zh: 'chinese', sw: 'swahili', ha: 'hausa', ti2: 'tigrinya2', sv: 'swedish', no: 'norwegian' };
    try {
      const keys = ayaRows.map(a => `${suraId}:${a.aya_number}`).join(',');
      const vtRows = await sbFetch('verse_translations', {
        select: 'verse_key,lang,text',
        verse_key: `in.(${keys})`,
        lang: `in.(${Object.keys(VT_LANGS).join(',')})`
      });
      const vtMap = {};
      vtRows.forEach(r => {
        const ayaNum = r.verse_key.split(':')[1];
        (vtMap[ayaNum] = vtMap[ayaNum] || {})[VT_LANGS[r.lang]] = r.text;
      });
      ayaRows.forEach(a => {
        const extra = vtMap[String(a.aya_number)] || {};
        Object.values(VT_LANGS).forEach(field => { a[field] = extra[field] || a[field] || ''; });
      });
    } catch (e) {
      ayaRows.forEach(a => { Object.values(VT_LANGS).forEach(field => { a[field] = a[field] || ''; }); });
    }

    ayaRows.forEach(a => {
      a.arabic_transliteration = translitMap[a.aya_number] || '';
      a.verified_arabic = arabicMap[a.aya_number] || '';
      if (a.aya_number === 1 && suraId !== 1 && suraId !== 9) {
        a.verified_arabic = stripLeadingBasmala(a.verified_arabic);
        a.arabic = stripLeadingBasmala(a.arabic);
        a.arabic_transliteration = stripLeadingBasmalaTranslit(a.arabic_transliteration);
      }
      if (!a.tigrinya) a.tigrinya = '';
    });

    document.getElementById('topMeta').innerHTML = `<span>${info?.number_of_ayas || ''} verses</span>`;
    renderVerses(ayaRows, suraId);
    applyLangState();
    // "View Full Sūrah" continuation — reuses the normal full-sura path
    // unchanged; full sura is never loaded automatically.
    const area = document.getElementById('verseArea');
    area.insertAdjacentHTML('afterbegin', `
      <div style="text-align:center;margin-bottom:14px;">
        <button onclick="loadSura(${suraId})" style="padding:7px 16px;background:#FDF8EE;border:1px solid #E8C97B;border-radius:20px;font-size:12px;font-weight:700;color:#7d5f14;cursor:pointer;">
          📖 View Full Sūrah (${info?.number_of_ayas || ''} verses)
        </button>
      </div>`);
    requestAnimationFrame(() => {
      const card = document.getElementById('vc-' + targetAya);
      if (card) {
        scrollVerseIntoView(card);
        highlightVerse(card);
      }
    });
    setTimeout(restoreVerseHighlights, 100);
    // Keep tracking which verse is on screen within this context window too,
    // so scrolling among the few surrounding verses still updates the
    // sura's Activity History entry to the exact verse being read.
    try {
      setTimeout(() => startVerseProgressTracker(suraId, label, info?.number_of_ayas || ''), 150);
    } catch (e) {}
  } catch (e) {
    document.getElementById('verseArea').innerHTML = `<div class="error-box">⚠️ Failed to load verse ${suraId}:${targetAya}. ${e.message}</div>`;
  }
}

// True if the requested verse is already visible without a new fetch: either
// the full sura is loaded, or it falls within the currently-loaded context range.
function isVerseAlreadyLoaded(suraId, ayaNum) {
  if (currentSura !== suraId) return false;
  if (CURRENT_AYAS && CURRENT_AYAS.length > 1 && !window._loadedContextRange) return true; // full sura loaded
  const r = window._loadedContextRange;
  if (r && r.sura === suraId && ayaNum >= r.min && ayaNum <= r.max) return true;
  return false;
}

function populateGotoSuraSelect() {
  const input = document.getElementById('gotoSura');
  const list = document.getElementById('gotoSuraList');
  if (!input || !list || !allSuras.length) return;
  list.innerHTML = allSuras.map(s => {
    const id = s.sura_id || s.id;
    const english = s.sura_name_english || s.sura_name_translated || s.sura_name || ('Sura ' + id);
    return `<option value="${id} - ${escapeHtml(english)}"></option>`;
  }).join('');
  const current = currentSura || (allSuras[0].sura_id || allSuras[0].id);
  syncGotoSuraDisplay(current);
}

function syncGotoSuraDisplay(id) {
  const input = document.getElementById('gotoSura');
  if (!input) return;
  const info = allSuras.find(s => (s.sura_id || s.id) === id);
  const english = info ? (info.sura_name_english || info.sura_name_translated || info.sura_name || ('Sura ' + id)) : ('Sura ' + id);
  input.value = `${id} - ${english}`;
  updateGotoAyaMax(id);
}

function onGotoSuraChange() {
  const id = resolveGotoSuraId();
  if (id) { syncGotoSuraDisplay(id); }
}

function updateGotoAyaMax(suraId) {
  const info = allSuras.find(s => (s.sura_id || s.id) === suraId);
  const count = (info && info.number_of_ayas) || 0;
  const ayaInput = document.getElementById('gotoAya');
  const maxLabel = document.getElementById('gotoAyaMax');
  if (ayaInput) ayaInput.max = count || '';
  if (maxLabel) maxLabel.textContent = count ? ('of ' + count) : '';
}

function gotoVerseStep(delta) {
  const input = document.getElementById('gotoAya');
  const max = parseInt(input.max) || 999;
  const cur = parseInt(input.value) || 1;
  const next = cur + delta;
  if (next >= 1 && next <= max) {
    input.value = next;
  }
  gotoVerse();
}


function highlightVerse(card) {
  // Remove any existing highlights
  document.querySelectorAll('.verse-highlight').forEach(el => {
    el.classList.remove('verse-highlight');
    el.style.transition = '';
    el.style.boxShadow = '';
    el.style.borderColor = '';
  });
  // Apply highlight
  card.style.transition = 'box-shadow 0.3s, border-color 0.3s';
  card.style.boxShadow = '0 0 0 3px #846e32, 0 4px 24px rgba(201,168,76,0.4)';
  card.style.borderColor = '#846e32';
  card.classList.add('verse-highlight');
  // Fade out after 7 seconds
  setTimeout(() => {
    card.style.boxShadow = '';
    card.style.borderColor = '';
  }, 7000);
}

// ─── Topic Index ─────────────────────────────────────────────────────────────
const TOPIC_INDEX = [
  { topic: "Aaron", ti: "ኣሮን", am: "አሮን", ar: "هارون", refs: [{s:4,a:163},{s:6,a:84},{s:7,a:122},{s:7,a:142},{s:7,a:150},{s:10,a:75},{s:19,a:53},{s:20,a:30},{s:20,a:70},{s:20,a:90},{s:20,a:92},{s:21,a:48},{s:23,a:45},{s:25,a:35},{s:26,a:13},{s:26,a:48},{s:28,a:34},{s:37,a:114},{s:37,a:120}] },
  { topic: "Abraham", ti: "ኣብርሃም", am: "አብርሃም", ar: "إبراهيم", refs: [{s:2,a:124},{s:2,a:125},{s:2,a:126},{s:2,a:127},{s:2,a:130},{s:2,a:132},{s:2,a:133},{s:2,a:135},{s:2,a:136},{s:2,a:140},{s:2,a:258},{s:2,a:259},{s:2,a:260},{s:3,a:33},{s:3,a:65},{s:3,a:67},{s:3,a:68},{s:3,a:84},{s:3,a:95},{s:3,a:97},{s:4,a:54},{s:4,a:125},{s:4,a:163},{s:6,a:74},{s:6,a:75},{s:6,a:76},{s:6,a:77},{s:6,a:78},{s:6,a:79},{s:6,a:83},{s:6,a:161},{s:9,a:70},{s:9,a:114},{s:11,a:69},{s:11,a:74},{s:11,a:75},{s:11,a:76},{s:14,a:35},{s:15,a:51},{s:16,a:120},{s:16,a:123},{s:19,a:41},{s:19,a:46},{s:19,a:47},{s:19,a:48},{s:19,a:49},{s:19,a:50},{s:19,a:58},{s:21,a:51},{s:21,a:60},{s:21,a:61},{s:21,a:62},{s:21,a:63},{s:21,a:64},{s:21,a:65},{s:21,a:66},{s:21,a:67},{s:21,a:68},{s:21,a:69},{s:22,a:26},{s:22,a:43},{s:22,a:78},{s:26,a:69},{s:29,a:16},{s:29,a:31},{s:33,a:7},{s:37,a:83},{s:37,a:104},{s:37,a:105},{s:37,a:106},{s:37,a:107},{s:37,a:108},{s:37,a:109},{s:37,a:110},{s:37,a:111},{s:37,a:112},{s:37,a:113},{s:38,a:45},{s:42,a:13},{s:43,a:26},{s:51,a:24},{s:53,a:37},{s:57,a:26},{s:60,a:4},{s:87,a:19}] },
  { topic: "Adam", ti: "ኣዳም", am: "አዳም", ar: "آدم", refs: [{s:2,a:31},{s:2,a:33},{s:2,a:35},{s:2,a:36},{s:2,a:37},{s:3,a:33},{s:3,a:59},{s:7,a:11},{s:7,a:19},{s:7,a:26},{s:7,a:27},{s:17,a:61},{s:18,a:50},{s:20,a:115},{s:20,a:116},{s:20,a:117},{s:20,a:120},{s:20,a:121}] },
  { topic: "Adultery / Fornication", ti: "ምንዝርና/ሕጋዊ ዘይኮነ ርክብ", am: "ዝሙት/አመንዝራነት", ar: "الزنا/الفاحشة", refs: [{s:4,a:15},{s:4,a:16},{s:4,a:24},{s:4,a:25},{s:24,a:2},{s:24,a:3},{s:24,a:4},{s:24,a:5},{s:24,a:6},{s:24,a:7},{s:24,a:8},{s:24,a:9},{s:24,a:10},{s:24,a:11},{s:33,a:30},{s:53,a:32},{s:60,a:10}] },
  { topic: "Angels", ti: "መልኣኽቲ", am: "መላእክት", ar: "الملائكة", refs: [{s:2,a:30},{s:2,a:31},{s:2,a:34},{s:2,a:97},{s:2,a:98},{s:2,a:102},{s:2,a:161},{s:2,a:177},{s:2,a:210},{s:2,a:248},{s:2,a:285},{s:3,a:18},{s:3,a:39},{s:3,a:42},{s:3,a:45},{s:3,a:80},{s:3,a:87},{s:3,a:124},{s:3,a:125},{s:4,a:97},{s:4,a:136},{s:4,a:166},{s:4,a:172},{s:6,a:8},{s:6,a:9},{s:6,a:50},{s:6,a:93},{s:6,a:111},{s:6,a:158},{s:7,a:11},{s:8,a:9},{s:8,a:12},{s:8,a:50},{s:11,a:12}] },
  { topic: "David", ti: "ዳዊት", am: "ዳዊት", ar: "داود", refs: [{s:2,a:251},{s:4,a:163},{s:5,a:78},{s:6,a:84},{s:17,a:55},{s:21,a:78},{s:21,a:79},{s:21,a:80},{s:27,a:15},{s:27,a:16},{s:34,a:10},{s:34,a:11},{s:34,a:13},{s:38,a:17},{s:38,a:20},{s:38,a:21},{s:38,a:22},{s:38,a:23},{s:38,a:24},{s:38,a:25},{s:38,a:26},{s:38,a:30}] },
  { topic: "Divorce", ti: "ፍትሕ", am: "ፍቺ", ar: "الطلاق", refs: [{s:2,a:226},{s:2,a:227},{s:2,a:228},{s:2,a:229},{s:2,a:230},{s:2,a:231},{s:2,a:232},{s:2,a:233},{s:2,a:234},{s:2,a:235},{s:2,a:236},{s:2,a:237},{s:2,a:238},{s:2,a:239},{s:2,a:240},{s:2,a:241},{s:33,a:49},{s:65,a:1},{s:66,a:5}] },
  { topic: "Elijah (Iliyas)", ti: "ኤልያስ (ኢልያስ)", refs: [{s:6,a:85},{s:37,a:123},{s:37,a:124},{s:37,a:125},{s:37,a:126},{s:37,a:127},{s:37,a:128},{s:37,a:129},{s:37,a:130},{s:37,a:131},{s:37,a:132}] },
  { topic: "Enoch (Idris)", ti: "ሄኖክ (ኢድሪስ)", refs: [{s:19,a:56},{s:19,a:57},{s:21,a:85}] },
  { topic: "Fasting", ti: "ጾም/ምጾም", am: "ጾም/መጾም", ar: "الصيام/الصوم", refs: [{s:2,a:183},{s:2,a:184},{s:2,a:185},{s:2,a:187},{s:2,a:196},{s:4,a:92},{s:5,a:89},{s:5,a:95},{s:19,a:26},{s:33,a:35},{s:58,a:4},{s:66,a:5}] },
  { topic: "Forgiveness / Atonement", ti: "ይቕረ ምባል/ስርየት", am: "ይቅርታ/ኃጢአት ማስተሰረይ", ar: "المغفرة/التكفير", refs: [{s:2,a:286},{s:3,a:133},{s:3,a:134},{s:3,a:135},{s:3,a:136},{s:3,a:195},{s:5,a:12},{s:61,a:11},{s:61,a:12},{s:64,a:9}] },
  { topic: "Gambling", ti: "ቅማር", am: "ቅማር", ar: "القمار/الميسر", refs: [{s:2,a:219},{s:5,a:90},{s:5,a:91}] },
  { topic: "Gospel", ti: "ወንጌል", am: "ወንጌል", ar: "الإنجيل", refs: [{s:3,a:3},{s:3,a:48},{s:3,a:65},{s:5,a:46},{s:5,a:47},{s:5,a:66},{s:5,a:68},{s:5,a:110},{s:7,a:157},{s:9,a:111},{s:48,a:29},{s:57,a:27}] },
  { topic: "Hajj (Pilgrimage)", ti: "ሓጅ (ጉዕዞ)", refs: [{s:2,a:158},{s:2,a:189},{s:2,a:196},{s:2,a:197},{s:3,a:97},{s:5,a:1},{s:5,a:95},{s:5,a:96},{s:9,a:3},{s:9,a:18},{s:9,a:19},{s:22,a:26},{s:22,a:27},{s:22,a:28},{s:22,a:29}] },
  { topic: "Hell", ti: "ገሃነም", am: "ሲኦል", ar: "جهنم/النار", refs: [{s:2,a:201},{s:2,a:206},{s:2,a:275},{s:3,a:12},{s:3,a:106},{s:3,a:162},{s:3,a:185},{s:3,a:197},{s:4,a:55},{s:4,a:56},{s:4,a:93},{s:4,a:97},{s:4,a:115},{s:4,a:121},{s:4,a:140},{s:4,a:169},{s:5,a:10},{s:5,a:86},{s:7,a:18},{s:7,a:41},{s:7,a:44},{s:7,a:179},{s:8,a:16},{s:8,a:36},{s:8,a:37},{s:9,a:35},{s:9,a:49},{s:9,a:63},{s:9,a:68},{s:9,a:73},{s:11,a:119},{s:13,a:18},{s:14,a:16},{s:14,a:29},{s:15,a:43},{s:16,a:29}] },
  { topic: "Houd", ti: "ሑድ", am: "ሑድ", ar: "هود", refs: [{s:7,a:65},{s:11,a:50},{s:11,a:51},{s:11,a:52},{s:11,a:53},{s:11,a:54},{s:11,a:55},{s:11,a:56},{s:11,a:57},{s:11,a:58},{s:11,a:59},{s:11,a:60},{s:11,a:89},{s:26,a:124}] },
  { topic: "Hypocrites", ti: "ግብዝና", am: "ግብዞች", ar: "المنافقون", refs: [{s:3,a:167},{s:4,a:61},{s:4,a:88},{s:4,a:138},{s:4,a:140},{s:4,a:142},{s:4,a:145},{s:8,a:49},{s:9,a:64},{s:9,a:67},{s:9,a:68},{s:9,a:73},{s:9,a:77},{s:9,a:97},{s:9,a:101},{s:29,a:11},{s:33,a:1},{s:33,a:12},{s:33,a:24},{s:33,a:48},{s:33,a:60},{s:33,a:73},{s:48,a:6},{s:57,a:13},{s:59,a:11},{s:63,a:1},{s:63,a:7},{s:63,a:8},{s:66,a:9}] },
  { topic: "Isaac", ti: "ይስሃቅ", am: "ይስሐቅ", ar: "إسحاق", refs: [{s:2,a:133},{s:2,a:136},{s:2,a:140},{s:3,a:84},{s:4,a:163},{s:6,a:84},{s:11,a:71},{s:12,a:6},{s:12,a:38},{s:14,a:39},{s:19,a:49},{s:21,a:72},{s:29,a:27},{s:37,a:112},{s:37,a:113},{s:38,a:45}] },
  { topic: "Ishmael", ti: "ኢስማኤል", am: "ኢስማኤል", ar: "إسماعيل", refs: [{s:2,a:125},{s:2,a:127},{s:2,a:133},{s:2,a:136},{s:2,a:140},{s:3,a:84},{s:4,a:163},{s:6,a:86},{s:14,a:39},{s:19,a:54},{s:21,a:85},{s:38,a:48}] },
  { topic: "Jacob", ti: "የዕቆብ", am: "የዕቆብ", ar: "يعقوب", refs: [{s:2,a:132},{s:2,a:133},{s:2,a:136},{s:2,a:140},{s:3,a:84},{s:4,a:163},{s:6,a:84},{s:11,a:71},{s:12,a:38},{s:12,a:68},{s:12,a:84},{s:12,a:85},{s:12,a:86},{s:12,a:87},{s:19,a:6},{s:19,a:49},{s:21,a:72},{s:29,a:27},{s:38,a:45}] },
  { topic: "Jesus (Isa)", ti: "ዲሳ (የሱስ) (ክርስቶስ)", refs: [{s:2,a:87},{s:2,a:253},{s:3,a:45},{s:3,a:46},{s:3,a:47},{s:3,a:48},{s:3,a:49},{s:3,a:50},{s:3,a:51},{s:3,a:52},{s:3,a:53},{s:3,a:54},{s:3,a:55},{s:3,a:59},{s:3,a:84},{s:4,a:157},{s:4,a:158},{s:4,a:159},{s:4,a:163},{s:4,a:171},{s:4,a:172},{s:5,a:17},{s:5,a:46},{s:5,a:72},{s:5,a:75},{s:5,a:78},{s:5,a:110},{s:5,a:112},{s:5,a:113},{s:5,a:114},{s:5,a:116},{s:5,a:117},{s:6,a:85},{s:9,a:30},{s:9,a:31},{s:19,a:29},{s:19,a:30},{s:19,a:31},{s:19,a:32},{s:19,a:33},{s:19,a:34},{s:23,a:50},{s:33,a:7},{s:42,a:13},{s:43,a:57},{s:43,a:59},{s:43,a:61},{s:43,a:63},{s:57,a:27},{s:61,a:6},{s:61,a:14}] },
  { topic: "Jihad", ti: "ጅሃድ", am: "ጅሃድ", ar: "الجهاد", refs: [{s:2,a:154},{s:2,a:218},{s:3,a:142},{s:3,a:169},{s:4,a:95},{s:5,a:35},{s:5,a:54},{s:8,a:72},{s:8,a:74},{s:8,a:75},{s:9,a:16},{s:9,a:19},{s:9,a:20},{s:9,a:24},{s:9,a:41},{s:9,a:44},{s:9,a:73},{s:9,a:81},{s:9,a:86},{s:9,a:88},{s:16,a:110},{s:22,a:78},{s:25,a:52},{s:29,a:6},{s:29,a:8},{s:29,a:69},{s:31,a:15},{s:47,a:31},{s:49,a:15},{s:60,a:1},{s:61,a:11},{s:66,a:9}] },
  { topic: "Jinn", ti: "ጅን", am: "ጂን", ar: "الجن", refs: [{s:6,a:100},{s:6,a:112},{s:6,a:128},{s:6,a:130},{s:7,a:38},{s:7,a:179},{s:11,a:119},{s:15,a:27},{s:17,a:88},{s:18,a:50},{s:27,a:17},{s:27,a:39},{s:32,a:13},{s:34,a:8},{s:34,a:12},{s:34,a:14},{s:34,a:41},{s:34,a:46},{s:37,a:158},{s:41,a:25},{s:41,a:29},{s:46,a:18},{s:46,a:29},{s:51,a:56},{s:55,a:15},{s:55,a:33},{s:55,a:39},{s:72,a:1},{s:72,a:5},{s:72,a:6},{s:114,a:6}] },
  { topic: "Job", ti: "ኣዮብ", am: "አዮብ", ar: "أيوب", refs: [{s:4,a:163},{s:6,a:84},{s:21,a:83},{s:21,a:84},{s:38,a:41}] },
  { topic: "Joseph", ti: "ዮሴፍ", am: "ዮሴፍ", ar: "يوسف", refs: [{s:6,a:84},{s:12,a:4},{s:12,a:5},{s:12,a:6},{s:12,a:7},{s:12,a:8},{s:12,a:100},{s:12,a:101},{s:12,a:102},{s:12,a:103},{s:12,a:104},{s:12,a:105},{s:12,a:106},{s:12,a:107},{s:12,a:108},{s:40,a:34}] },
  { topic: "Judgment Day", ti: "መዓልቲ ፍርዲ", am: "የፍርድ ቀን", ar: "يوم القيامة", refs: [{s:7,a:8},{s:15,a:35},{s:26,a:82},{s:37,a:20},{s:38,a:78},{s:40,a:18},{s:51,a:12},{s:56,a:56},{s:70,a:26},{s:74,a:46},{s:82,a:15},{s:82,a:16},{s:82,a:17},{s:82,a:18},{s:82,a:19},{s:83,a:11}] },
  { topic: "Lot", ti: "ሉጥ", am: "ሉጥ", ar: "لوط", refs: [{s:6,a:86},{s:7,a:80},{s:11,a:70},{s:11,a:74},{s:11,a:77},{s:11,a:78},{s:11,a:79},{s:11,a:80},{s:11,a:81},{s:15,a:59},{s:15,a:61},{s:21,a:71},{s:21,a:74},{s:22,a:43},{s:26,a:160},{s:26,a:169},{s:27,a:54},{s:29,a:26},{s:29,a:28},{s:29,a:29},{s:29,a:30},{s:29,a:31},{s:29,a:32},{s:29,a:33},{s:37,a:133},{s:38,a:13},{s:50,a:13},{s:54,a:33},{s:54,a:34},{s:66,a:10}] },
  { topic: "Mary (mother of Jesus)", ti: "ማርያም (ኣደ የሱስ)", refs: [{s:2,a:87},{s:2,a:253},{s:3,a:36},{s:3,a:37},{s:3,a:42},{s:3,a:43},{s:3,a:44},{s:3,a:45},{s:3,a:46},{s:3,a:47},{s:4,a:156},{s:4,a:171},{s:5,a:110},{s:19,a:16},{s:19,a:17},{s:19,a:18},{s:19,a:19},{s:19,a:20},{s:19,a:21},{s:19,a:22},{s:19,a:23},{s:19,a:24},{s:19,a:25},{s:19,a:26},{s:19,a:27},{s:19,a:28},{s:19,a:29},{s:19,a:30},{s:19,a:31},{s:19,a:32},{s:23,a:50},{s:66,a:12}] },
  { topic: "Moses", ti: "ሙሴ", am: "ሙሴ", ar: "موسى", refs: [{s:2,a:55},{s:2,a:56},{s:2,a:57},{s:2,a:58},{s:2,a:59},{s:2,a:60},{s:2,a:61},{s:2,a:87},{s:2,a:92},{s:2,a:108},{s:2,a:136},{s:2,a:246},{s:2,a:248},{s:3,a:84},{s:4,a:153},{s:5,a:20},{s:5,a:21},{s:5,a:22},{s:5,a:23},{s:5,a:24},{s:5,a:25},{s:5,a:26},{s:6,a:84},{s:6,a:91},{s:6,a:154},{s:7,a:103},{s:7,a:104},{s:7,a:105},{s:10,a:75},{s:10,a:76},{s:10,a:77},{s:10,a:80},{s:10,a:81},{s:10,a:82},{s:10,a:83},{s:10,a:84},{s:10,a:85},{s:10,a:86},{s:10,a:87},{s:10,a:88},{s:10,a:89},{s:11,a:17},{s:11,a:96},{s:11,a:110},{s:14,a:5},{s:17,a:2},{s:17,a:101},{s:18,a:60},{s:18,a:61},{s:18,a:62},{s:19,a:51},{s:19,a:52},{s:19,a:53},{s:20,a:9},{s:20,a:10},{s:20,a:11},{s:20,a:12},{s:20,a:13},{s:20,a:14},{s:20,a:15},{s:20,a:16},{s:20,a:17},{s:20,a:18},{s:20,a:19},{s:20,a:20},{s:20,a:99},{s:21,a:48},{s:22,a:44},{s:23,a:45},{s:23,a:46},{s:23,a:47},{s:23,a:48},{s:23,a:49},{s:25,a:35},{s:25,a:36},{s:26,a:10},{s:26,a:68},{s:27,a:7},{s:27,a:8},{s:27,a:9},{s:27,a:10},{s:27,a:11},{s:27,a:12},{s:27,a:13},{s:27,a:14},{s:28,a:3},{s:28,a:4},{s:28,a:5},{s:28,a:6},{s:28,a:7},{s:28,a:8},{s:28,a:48},{s:29,a:39},{s:29,a:40}] },
  { topic: "Noah", ti: "ኖህ", am: "ኖህ", ar: "نوح", refs: [{s:3,a:33},{s:4,a:163},{s:6,a:84},{s:7,a:59},{s:10,a:71},{s:11,a:25},{s:11,a:26},{s:11,a:27},{s:11,a:28},{s:11,a:29},{s:11,a:30},{s:11,a:31},{s:11,a:32},{s:11,a:33},{s:11,a:34},{s:11,a:35},{s:11,a:36},{s:11,a:37},{s:11,a:38},{s:11,a:39},{s:11,a:40},{s:11,a:41},{s:11,a:42},{s:11,a:43},{s:11,a:44},{s:11,a:45},{s:11,a:46},{s:11,a:47},{s:11,a:48},{s:11,a:49},{s:11,a:89},{s:17,a:3},{s:17,a:17},{s:19,a:58},{s:21,a:76},{s:22,a:42},{s:23,a:23},{s:25,a:37},{s:26,a:106},{s:26,a:116},{s:29,a:14},{s:33,a:7},{s:37,a:75},{s:37,a:79},{s:38,a:12},{s:42,a:13},{s:57,a:26},{s:66,a:10},{s:71,a:1}] },
  { topic: "Paradise / Gardens", ti: "ኣብኡ ኣፍላጎት ዝፈስስ ኣትክልቲ (ገነት)", am: "ወንዞቹ የሚፈሱባቸው የእትክልት ስፍራዎች (ገነት)", ar: "الجنة", refs: [{s:2,a:25},{s:2,a:266},{s:3,a:15},{s:3,a:136},{s:3,a:195},{s:3,a:198},{s:4,a:13},{s:4,a:57},{s:4,a:122},{s:5,a:12},{s:5,a:85},{s:5,a:119},{s:7,a:43},{s:9,a:72},{s:9,a:89},{s:9,a:100},{s:10,a:9},{s:13,a:35},{s:14,a:23},{s:16,a:31},{s:18,a:31},{s:22,a:14},{s:22,a:23},{s:44,a:51},{s:44,a:52},{s:44,a:53},{s:44,a:54},{s:44,a:55},{s:44,a:56},{s:44,a:57},{s:52,a:17},{s:52,a:18},{s:52,a:19},{s:52,a:20},{s:52,a:21},{s:52,a:22},{s:52,a:23},{s:52,a:24},{s:56,a:11},{s:56,a:12},{s:56,a:13},{s:56,a:14},{s:56,a:15},{s:56,a:16},{s:56,a:17},{s:56,a:18},{s:56,a:19},{s:56,a:20},{s:56,a:21},{s:56,a:22},{s:56,a:23},{s:56,a:24}] },
  { topic: "Prayer", ti: "ጸሎት(ታት)", am: "ጸሎት(ዎች)", ar: "الصلاة", refs: [{s:2,a:3},{s:2,a:43},{s:2,a:45},{s:2,a:83},{s:2,a:110},{s:2,a:125},{s:2,a:153},{s:2,a:157},{s:2,a:177},{s:2,a:238},{s:2,a:277},{s:4,a:43},{s:4,a:77},{s:4,a:101},{s:4,a:102},{s:4,a:103},{s:4,a:142},{s:4,a:162},{s:5,a:6},{s:5,a:12},{s:5,a:55},{s:5,a:58},{s:6,a:72},{s:6,a:162},{s:7,a:170},{s:8,a:3},{s:9,a:5},{s:9,a:11},{s:9,a:18},{s:9,a:54},{s:9,a:71},{s:9,a:99},{s:9,a:103},{s:10,a:87},{s:11,a:114},{s:13,a:22},{s:14,a:31},{s:14,a:37},{s:14,a:40}] },
  { topic: "Punishments", ti: "መቕጻዕቲ", am: "ቅጣቶች", ar: "العقوبات", refs: [{s:2,a:178},{s:4,a:15},{s:4,a:34},{s:5,a:33},{s:5,a:38},{s:7,a:124},{s:8,a:12},{s:20,a:71},{s:24,a:2},{s:24,a:4},{s:26,a:49},{s:33,a:26},{s:33,a:27},{s:47,a:4},{s:59,a:2}] },
  { topic: "Satan (Iblis)", ti: "ሲጣን (ኢብሊስ/ዲያብሎስ)", refs: [{s:2,a:34},{s:2,a:35},{s:2,a:36},{s:2,a:168},{s:2,a:208},{s:2,a:268},{s:3,a:175},{s:4,a:76},{s:5,a:90},{s:5,a:91},{s:7,a:11},{s:7,a:12},{s:7,a:13},{s:7,a:14},{s:7,a:15},{s:7,a:16},{s:7,a:17},{s:7,a:175},{s:7,a:200},{s:7,a:201},{s:8,a:11},{s:8,a:48},{s:12,a:5},{s:14,a:22},{s:15,a:30},{s:15,a:31},{s:15,a:32},{s:15,a:33},{s:15,a:34},{s:15,a:35},{s:16,a:63},{s:16,a:98},{s:17,a:27},{s:17,a:53},{s:17,a:61},{s:18,a:50},{s:19,a:44},{s:20,a:116},{s:22,a:52},{s:22,a:53},{s:24,a:21},{s:25,a:29},{s:34,a:20},{s:35,a:6},{s:36,a:60},{s:38,a:41},{s:38,a:75},{s:41,a:36},{s:43,a:62},{s:47,a:25},{s:58,a:19}] },
  { topic: "Solomon", ti: "ሰሎሞን", am: "ሰሎሞን", ar: "سليمان", refs: [{s:2,a:102},{s:4,a:163},{s:6,a:84},{s:21,a:78},{s:21,a:79},{s:21,a:80},{s:21,a:81},{s:27,a:15},{s:27,a:16},{s:27,a:17},{s:27,a:18},{s:27,a:19},{s:27,a:20},{s:27,a:30},{s:27,a:36},{s:27,a:38},{s:27,a:39},{s:27,a:40},{s:27,a:41},{s:27,a:42},{s:27,a:43},{s:27,a:44},{s:34,a:12},{s:34,a:13},{s:34,a:14},{s:38,a:30},{s:38,a:31},{s:38,a:32},{s:38,a:33},{s:38,a:34},{s:38,a:35},{s:38,a:36},{s:38,a:37},{s:38,a:38},{s:38,a:39},{s:38,a:40}] },
  { topic: "Torah", ti: "ኦሪት", am: "ቶራህ", ar: "التوراة", refs: [{s:2,a:78},{s:2,a:89},{s:2,a:91},{s:3,a:3},{s:3,a:48},{s:3,a:50},{s:3,a:65},{s:3,a:93},{s:5,a:43},{s:5,a:44},{s:5,a:46},{s:5,a:48},{s:5,a:66},{s:5,a:68},{s:5,a:110},{s:7,a:157},{s:9,a:111},{s:46,a:12},{s:48,a:29},{s:61,a:6},{s:62,a:5}] },
  { topic: "War / Engage in War", ti: "ኣብ ዉግእ ምስታፍ", am: "በጦርነት መሳተፍ", ar: "الجهاد/القتال", refs: [{s:2,a:190},{s:2,a:191},{s:2,a:192},{s:2,a:193},{s:2,a:194},{s:2,a:216},{s:2,a:217},{s:2,a:244},{s:2,a:246},{s:2,a:253},{s:3,a:111},{s:3,a:121},{s:3,a:167},{s:3,a:195},{s:4,a:74},{s:4,a:75},{s:4,a:76},{s:4,a:77},{s:4,a:84},{s:4,a:90},{s:5,a:24},{s:8,a:12},{s:8,a:15},{s:8,a:16},{s:8,a:39},{s:8,a:65},{s:8,a:67},{s:9,a:5},{s:9,a:12},{s:9,a:13},{s:9,a:14},{s:9,a:29},{s:9,a:36},{s:9,a:83},{s:9,a:107},{s:9,a:111},{s:9,a:123},{s:22,a:39},{s:22,a:58},{s:33,a:20},{s:47,a:4},{s:48,a:16},{s:48,a:22},{s:49,a:9},{s:57,a:10},{s:59,a:14},{s:61,a:4}] },
  { topic: "Women", ti: "ኣንስቲ", am: "ሴቶች", ar: "النساء", refs: [{s:2,a:221},{s:2,a:222},{s:2,a:223},{s:2,a:224},{s:2,a:225},{s:2,a:226},{s:2,a:227},{s:2,a:228},{s:2,a:229},{s:2,a:230},{s:4,a:3},{s:4,a:11},{s:4,a:12},{s:4,a:15},{s:4,a:19},{s:4,a:20},{s:4,a:21},{s:4,a:22},{s:4,a:23},{s:4,a:24},{s:4,a:25},{s:4,a:34},{s:4,a:43},{s:4,a:127},{s:4,a:128},{s:4,a:129},{s:5,a:5},{s:5,a:6},{s:24,a:2},{s:24,a:3},{s:24,a:4},{s:24,a:31},{s:24,a:32},{s:24,a:33},{s:24,a:60},{s:33,a:33},{s:33,a:35},{s:33,a:49},{s:33,a:50},{s:33,a:51},{s:33,a:52},{s:33,a:53},{s:33,a:59},{s:65,a:1},{s:65,a:4},{s:66,a:5}] },
  { topic: "Zacharias", ti: "ዘካርያስ", am: "ዘካርያስ", ar: "زكريا", refs: [{s:3,a:37},{s:3,a:38},{s:6,a:85},{s:19,a:2},{s:19,a:7},{s:21,a:89},{s:21,a:90}] },
  { topic: "John the Baptist (Yahya)", ti: "የህያ (የሃንስ መጥምቅ)", refs: [{s:3,a:39},{s:6,a:85},{s:19,a:7},{s:19,a:12},{s:21,a:90}] },
  { topic: "Jonah (Yunus)", ti: "የኑስ (ዮናስ)", refs: [{s:4,a:163},{s:6,a:86},{s:10,a:98},{s:21,a:87},{s:37,a:139},{s:68,a:48}] },
  { topic: "Alms-giving (Zakat)", ti: "ምጽዋት", refs: [{s:2,a:43},{s:2,a:83},{s:2,a:110},{s:2,a:177},{s:2,a:263},{s:2,a:264},{s:2,a:271},{s:2,a:276},{s:2,a:277},{s:4,a:77},{s:4,a:114},{s:4,a:162},{s:5,a:12},{s:5,a:55},{s:7,a:156},{s:9,a:5},{s:9,a:11},{s:9,a:18},{s:9,a:58},{s:9,a:60},{s:9,a:71},{s:9,a:79},{s:9,a:103},{s:19,a:31},{s:19,a:55},{s:21,a:73},{s:22,a:41},{s:22,a:78},{s:23,a:4},{s:24,a:37},{s:24,a:56},{s:27,a:3},{s:30,a:39},{s:31,a:4},{s:33,a:33},{s:41,a:7},{s:58,a:12},{s:58,a:13},{s:73,a:20},{s:98,a:5}] },
  { topic: "Inheritance", ti: "ውርሻ", am: "ውርስ", ar: "الميراث", refs: [{s:2,a:180},{s:4,a:11},{s:4,a:12},{s:4,a:33},{s:4,a:176}] },
  { topic: "Torment", ti: "ምፍትን", am: "ስቃይ", ar: "العذاب", refs: [{s:2,a:10},{s:2,a:104},{s:2,a:174},{s:2,a:178},{s:3,a:21},{s:3,a:77},{s:3,a:91},{s:3,a:177},{s:3,a:188},{s:4,a:18},{s:4,a:138},{s:4,a:161},{s:4,a:173},{s:5,a:36},{s:5,a:73},{s:5,a:94},{s:6,a:70},{s:9,a:3},{s:9,a:34},{s:9,a:39},{s:9,a:61},{s:9,a:74},{s:9,a:79},{s:9,a:90},{s:10,a:4},{s:10,a:88},{s:10,a:97},{s:11,a:26},{s:11,a:48},{s:14,a:22},{s:15,a:50},{s:16,a:63},{s:16,a:104},{s:16,a:117},{s:17,a:10},{s:22,a:25}] },
  { topic: "Terror", ti: "ሽብር", am: "ሽብር", ar: "الإرهاب/الرعب", refs: [{s:3,a:151},{s:8,a:12},{s:8,a:60},{s:33,a:26},{s:33,a:27},{s:59,a:2},{s:59,a:13}] },
  { topic: "People of the Book", ti: "ኣህሉ-መጻሓፍ (ኣይሁድ-ክርስቲያን)", am: "የመጻሕፍ ሰዎች (አይሁድ-ክርስቲያኖች)", ar: "أهل الكتاب", refs: [{s:2,a:62},{s:2,a:105},{s:2,a:109},{s:2,a:111},{s:2,a:113},{s:2,a:120},{s:2,a:140},{s:3,a:64},{s:3,a:65},{s:3,a:69},{s:3,a:70},{s:3,a:71},{s:3,a:72},{s:3,a:75},{s:3,a:98},{s:3,a:99},{s:3,a:110},{s:3,a:113},{s:3,a:199},{s:4,a:44},{s:4,a:46},{s:4,a:123},{s:4,a:153},{s:4,a:159},{s:4,a:171},{s:5,a:5},{s:5,a:14},{s:5,a:15},{s:5,a:18},{s:5,a:19},{s:5,a:47},{s:5,a:51},{s:5,a:59},{s:5,a:65},{s:5,a:68},{s:5,a:69},{s:5,a:77},{s:9,a:30},{s:29,a:46},{s:33,a:26},{s:57,a:29},{s:59,a:2},{s:59,a:11},{s:98,a:1},{s:98,a:4},{s:98,a:6}] },
  { topic: "Ad (people of)", ti: "ዓድ (ህዝቢ ዓድ)", refs: [{s:7,a:65},{s:7,a:74},{s:9,a:70},{s:11,a:50},{s:11,a:59},{s:11,a:60},{s:14,a:9},{s:22,a:42},{s:25,a:38},{s:26,a:123},{s:29,a:38},{s:38,a:12},{s:40,a:31},{s:41,a:13},{s:41,a:15},{s:50,a:13},{s:51,a:41},{s:53,a:50},{s:54,a:18},{s:69,a:4},{s:69,a:6},{s:89,a:6}] },
  { topic: "Thamud (people of)", ti: "ታሙድ", refs: [{s:7,a:73},{s:9,a:70},{s:11,a:61},{s:11,a:68},{s:11,a:95},{s:17,a:59},{s:25,a:38},{s:26,a:141},{s:27,a:45},{s:29,a:38},{s:38,a:13},{s:41,a:13},{s:41,a:17},{s:50,a:12},{s:51,a:43},{s:53,a:51},{s:54,a:23},{s:69,a:4},{s:69,a:5},{s:69,a:6},{s:69,a:7},{s:69,a:8},{s:85,a:18},{s:89,a:9},{s:91,a:11}] },
  { topic: "Companions of the Cave", ti: "ብጻይቲ ዋሻ", am: "የዋሻው ጓደኞች", ar: "أصحاب الكهف", refs: [{s:18,a:9},{s:18,a:10},{s:18,a:11},{s:18,a:12},{s:18,a:13},{s:18,a:14},{s:18,a:15},{s:18,a:16},{s:18,a:17},{s:18,a:18},{s:18,a:19},{s:18,a:20},{s:18,a:21},{s:18,a:22},{s:18,a:23},{s:18,a:24},{s:18,a:25},{s:18,a:26}] },
  { topic: "Muhammad (ﷺ) — by name", ti: "ሙሐመድ (ﷺ) — ብሽሙ", am: "ሙሐመድ (ﷺ) — በስሙ", ar: "مُحَمَّد", refs: [{s:3,a:144},{s:33,a:40},{s:47,a:2},{s:48,a:29}] },
  { topic: "Muhammad (ﷺ) — mission & character", ti: "ሙሐመድ — ዕላማን ባህርን", am: "ሙሐመድ — ተልዕኮና ባህሪ", ar: "محمد — الرسالة", refs: [{s:2,a:119},{s:2,a:151},{s:3,a:31},{s:4,a:64},{s:4,a:80},{s:7,a:157},{s:7,a:158},{s:9,a:128},{s:9,a:129},{s:21,a:107},{s:33,a:21},{s:33,a:45},{s:33,a:46},{s:34,a:28},{s:53,a:2},{s:53,a:3},{s:53,a:4},{s:68,a:4},{s:94,a:1},{s:94,a:4}] },
  { topic: "Muhammad (ﷺ) — Isra & Miraj", ti: "ምዕራጅ", am: "ምዕራጅ", ar: "الإسراء والمعراج", refs: [{s:17,a:1},{s:53,a:13},{s:53,a:14},{s:53,a:15},{s:53,a:16},{s:53,a:17},{s:53,a:18}] },
];

let allTopics = TOPIC_INDEX.map((t, idx) => ({ ...t, _idx: idx }));

// ============ Scholarly text formatter ============
function formatScholarlyText(raw) {
  if (!raw) return '';
  let t = raw.trim();

  // 1. Break before single scholar "X said" patterns
  t = t.replace(/\s+((?:Ibn|Abu|Al-|As-|At-|Imam|Prophet|Allah|`[A-Z])[^\n.]{2,60}?(?:said|narrated|reported|stated|mentioned|explained|commented)[,.]?)/g,
    '<br><br><strong>$1</strong>');

  // 2. Break before multi-scholar lists: "Name, Name, Name said that"
  t = t.replace(/([A-Z][a-z`']+(?:,\s[`A-Z][^\n.]{2,40}){2,})\s+(said that|said,|reported that)/g,
    '<br><br><strong>$1 $2</strong>');

  // 3. Break before verse references e.g. (9:5) or 16:48
  t = t.replace(/\s+(\(\d+:\d+\)|\b\d+:\d+\b)/g,
    '<br><br><em>$1</em>\u00a0');

  // 4. Break before parenthetical English translations (Al-Hamdu Lillah) or (So travel...)
  t = t.replace(/\s+(\([A-Z`][^)]{6,200}\))/g, '<br><em>$1</em>\u00a0');

  // 5. Break before common transition phrases
  t = t.replace(/\s+(In this Ayah|In other Ayat|[Mm]eaning[,]|Near the end|This refers|[Rr]eferring to|This means|The word|The verse|According to|This is because|Therefore,|Thus,|However,|Furthermore,|Additionally,|Allah said next,|Allah then said,|Allah also said,)/g,
    '<br><br>$1');

  // 6. Arabic-only lines: only break Arabic to its own line when it appears
  //    at a sentence boundary (after period or at start), NOT mid-quote
  t = t.replace(/([.،])\s*([\u0600-\u06FF][\u0600-\u06FF\s\u064B-\u065F]{8,})/g,
    '$1<br><span dir="rtl" style="font-family:\'Amiri\',serif;font-size:17px;color:#1a1a1a;display:block;text-align:right;margin:8px 0 4px;">$2</span>');

  // 7. Clean up leading breaks
  t = t.replace(/^(<br>)+/, '');

  // 8. Clean up excessive breaks
  t = t.replace(/(<br><br>){3,}/g, '<br><br>');

  return t;
}

// ============ Tafsir / Asbab / Hadith loaders ============
const traditionState = {}; // { "sura-aya-tafsir": "sunni", ... }

function tradKey(sura, aya, tab) { return `${sura}-${aya}-${tab}`; }

// Map granular tradition values from tafsir_entries.tradition column to the
// two-tab Sunni/Shia toggle. Database has values like 'sunni-classical',
// 'shia-imami', 'mutazila-rationalist', 'sunni-classical-historical',
// 'sunni-ashari-philosophical'. The toggle has only two buttons, so anything
// starting with 'shia' lands in Shia, everything else (including mutazila)
// lands in Sunni — Mutazila tafsir like al-Zamakhshari is widely read in
// Sunni-adjacent circles, so this is the most user-useful grouping.
function traditionMatchesTab(rowTradition, tab) {
  if (!rowTradition) return true;  // unlabeled rows show in both tabs
  const t = String(rowTradition).toLowerCase();
  if (tab === 'shia')  return t.startsWith('shia');
  if (tab === 'sunni') return !t.startsWith('shia');
  return true;
}

// Returns true if the entries array has any entry visible under the given tab.
function hasEntriesForTab(entries, tab) {
  if (!entries || !entries.length) return false;
  return entries.some(e => traditionMatchesTab(e.tradition, tab));
}

// Honest empty-state message for a tradition tab with no entries.
// Distinguishes Shia (where we're working on data) from generic empty.
function emptyTabMessage(tab, entryType) {
  if (tab === 'shia') {
    return `<div class="tradition-empty-state" style="color:#8B7355;font-size:13px;line-height:1.6;padding:24px 20px;text-align:center;background:#FDF8EE;border:1px dashed #D4C9A8;border-radius:8px;margin:12px">
      <div style="font-weight:700;color:#4A3B28;margin-bottom:8px">No Shia ${entryType} for this verse yet</div>
      <div>The platform is working to add Tafseer Hub-e-Ali (asws), al-Mizan, and related Shia ${entryType} sources. Coverage is being added gradually as permissions are obtained from copyright holders.</div>
    </div>`;
  }
  return `<div class="tradition-empty-state" style="color:#BBB;font-style:italic;font-size:13px;padding:20px;text-align:center">No ${entryType} found.</div>`;
}

// Map collection names to sunnah.com or archive.org URLs
const HADITH_SOURCES_MAP = {
  'sahih al-bukhari': 'https://sunnah.com/bukhari',
  'bukhari': 'https://sunnah.com/bukhari',
  'sahih muslim': 'https://sunnah.com/muslim',
  'muslim': 'https://sunnah.com/muslim',
  'sunan abu dawud': 'https://sunnah.com/abudawud',
  'abu dawud': 'https://sunnah.com/abudawud',
  'jami at-tirmidhi': 'https://sunnah.com/tirmidhi',
  'jami al-tirmidhi': 'https://sunnah.com/tirmidhi',
  'tirmidhi': 'https://sunnah.com/tirmidhi',
  'sunan an-nasai': 'https://sunnah.com/nasai',
  "sunan al-nasa'i": 'https://sunnah.com/nasai',
  'nasai': 'https://sunnah.com/nasai',
  'sunan ibn majah': 'https://sunnah.com/ibnmajah',
  'ibn majah': 'https://sunnah.com/ibnmajah',
  'muwatta malik': 'https://sunnah.com/malik',
  "al-muwatta": 'https://sunnah.com/malik',
  'malik': 'https://sunnah.com/malik',
  'musnad ahmad': 'https://archive.org/search?query=musnad+ahmad+ibn+hanbal',
  'ahmad': 'https://archive.org/search?query=musnad+ahmad+ibn+hanbal',
  'riyad al-salihin': 'https://sunnah.com/riyadussalihin',
  'bulugh al-maram': 'https://sunnah.com/bulugh',
  'mishkat al-masabih': 'https://archive.org/search?query=mishkat+al-masabih',
  'al-adab al-mufrad': 'https://sunnah.com/adab',
  'shamael muhammadiyah': 'https://sunnah.com/shamail',
  'forty hadith nawawi': 'https://sunnah.com/nawawi40',
};

function getHadithSourceUrl(collection) {
  if (!collection) return null;
  const key = collection.toLowerCase();
  for (const [k, url] of Object.entries(HADITH_SOURCES_MAP)) {
    if (key.includes(k)) return url;
  }
  return null;
}

function renderScholarEntries(entries, tradition, fallbackMsg) {
  // If there are no entries matching this tab, show fallback (which may already
  // be an honest empty-state message constructed by emptyTabMessage).
  if (!hasEntriesForTab(entries, tradition)) {
    return fallbackMsg;
  }

  // Filter entries by tradition
  const filteredEntries = entries.filter(e => traditionMatchesTab(e.tradition, tradition));

  // Check if these are hadith entries (have both text and ideally arabic_text fields)
  const isHadith = filteredEntries.some(e => e.text || e.text_english || e.arabic_text);

  // If hadith entries with split-pane capable structure, use split-pane renderer
  if (isHadith && typeof renderHadithSplitPaneList === 'function') {
    return renderHadithSplitPaneList(filteredEntries, true);
  }

  // Fall back to original single-column rendering for tafsir and other content
  return filteredEntries.map((e, idx) => {
    const sourceUrl = getHadithSourceUrl(e.scholar || '');
    const verifyLink = sourceUrl
      ? `<a href="${sourceUrl}" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;gap:3px;padding:2px 8px;background:#E8F4FD;border:1px solid #7FB3D3;border-radius:10px;font-size:10px;font-weight:700;color:#1A6FA8;text-decoration:none;margin-left:4px;">🔗 Verify Source</a>`
      : e.isAI ? `<span style="display:inline-flex;align-items:center;gap:3px;padding:2px 8px;background:#FEF9E7;border:1px solid #F0B429;border-radius:10px;font-size:10px;font-weight:700;color:#8A6A00;">⚠️ AI Synthesis — no direct link</span>` : '';
    return `
    <div class="scholar-entry" data-tradition="${e.tradition || ''}">
      <div class="scholar-name" style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
        <span>${e.scholar || 'Unknown'}</span>
        <span class="source-badge ${e.isAI ? 'source-ai' : 'source-sourced'}">${e.isAI ? 'AI Synthesis' : 'Sourced'}</span>
        ${verifyLink}
        <button onclick="speakScholarEntry(this)" data-text="${escapeHtml(e.text).replace(/"/g,'&quot;')}" style="padding:3px 8px;border:1px solid #D4C9A8;border-radius:12px;background:#FDF8EE;color:#7d5f14;font-size:10px;font-weight:700;cursor:pointer;flex-shrink:0;">🔊</button>
      </div>
      <div class="scholar-body">${formatScholarlyText(escapeHtml(e.text)).replace(/\n/g,'<br><br>')}</div>
      ${e.meta ? `<div class="scholar-meta">${escapeHtml(e.meta)}</div>` : ''}
    </div>
  `}).join('');
}

function buildTradToggle(sura, aya, tab, current) {
  return `<div class="tradition-toggle">
    <button class="tradition-btn ${current==='sunni'?'active':''}" onclick="setTradition(${sura},${aya},'${tab}','sunni')">Sunni</button>
    <button class="tradition-btn ${current==='shia'?'active':''}" onclick="setTradition(${sura},${aya},'${tab}','shia')">Shia</button>
  </div>`;
}

function setTradition(sura, aya, tab, tradition) {
  traditionState[tradKey(sura, aya, tab)] = tradition;
  const panel = document.getElementById(`tp-${aya}-${tab}`);
  if (!panel) return;
  panel.querySelectorAll('.tradition-btn').forEach(b => b.classList.remove('active'));
  const btns = panel.querySelectorAll('.tradition-btn');
  if (tradition === 'sunni' && btns[0]) btns[0].classList.add('active');
  if (tradition === 'shia' && btns[1]) btns[1].classList.add('active');
  panel.querySelectorAll('.scholar-entry').forEach(e => {
    const t = e.getAttribute('data-tradition');
    e.style.display = traditionMatchesTab(t, tradition) ? '' : 'none';
  });
}

// Track tafsir language preference per verse
const tafsirLangState = {};

function speakTafsirEntry(verseKey, idx) {
  if (!('speechSynthesis' in window)) { alert('Speech not supported on this browser'); return; }
  window.speechSynthesis.cancel();
  const entry = (window._tafsirSpeakData || {})[verseKey] && window._tafsirSpeakData[verseKey][idx];
  if (!entry) return;
  const parts = [];
  if (entry.ar) parts.push({ text: entry.ar, lang: 'ar-SA' });
  if (entry.en) parts.push({ text: entry.en, lang: 'en-US' });
  let i = 0;
  const speakNext = () => {
    if (i >= parts.length) return;
    const u = new SpeechSynthesisUtterance(parts[i].text);
    u.lang = parts[i].lang;
    u.rate = 0.9;
    u.onend = () => { i++; speakNext(); };
    window.speechSynthesis.speak(u);
  };
  speakNext();
}

// ============================================================
// TAFSIR RESEARCH COMPARISON VIEW
// Reads the proposition/voice-chain/evidence comparison-engine data
// (built for Pilots A/B/C) and renders it as an additional research
// mode alongside the normal scholar-by-scholar Tafsir list. Only
// appears when comparison data actually exists for a verse -- most
// verses have none yet, and the normal Tafsir list remains the
// default view in every case. Does not alter any research data;
// read-only against propositions/proposition_voice_chain/evidence_units/
// evidence_transmission_routes/proposition_evidence/
// voice_chain_attribution_conflicts/proposition_relationships/claim_types.
// ============================================================

// Research-question text lives in tafsir_research_topics/tafsir_research_topic_verses
// (fetched live below) rather than a hardcoded object -- a hardcoded lookup was
// acceptable for 5 locations but becomes maintenance debt once dozens/hundreds of
// verses are added. topic_key lets one question (e.g. Iblis's classification) span
// multiple verses (18:50 and 2:34) without duplicating the question text, while
// keeping genuinely distinct questions (53:5 vs 53:6) as separate rows.
async function fetchResearchQuestion(sura, aya) {
  try {
    const url = `${SUPABASE_URL}/rest/v1/tafsir_research_topic_verses?select=tafsir_research_topics(question_text)&sura=eq.${sura}&aya=eq.${aya}&limit=1`;
    const res = await fetch(url, { headers: HEADERS });
    if (!res.ok) return null;
    const rows = await res.json();
    return rows[0]?.tafsir_research_topics?.question_text || null;
  } catch (e) { return null; }
}

const TAFSIR_COMPARISON_SCHOLARS = ['tabari','ibn_kathir','qurtubi','jalalayn','saadi','ibn_abbas'];
const TAFSIR_SCHOLAR_LABELS = { tabari:'Tabari', ibn_kathir:'Ibn Kathir', qurtubi:'Qurtubi', jalalayn:'Jalalayn', saadi:'Sa\'di', ibn_abbas:'Ibn Abbas (attrib.)' };
const VOICE_TYPE_LABELS = {
  exegete_own_view: '🗣️ Own view',
  named_earlier_exegete: '📜 Reports',
  companion_report: '📜 Companion report',
  hadith_report: '📿 Hadith',
  unattributed_group: '💬 "Some say" (unattributed)'
};
const VERIFICATION_LABELS = {
  legacy_verification_unspecified: '⚪ Legacy (unspecified)',
  unreviewed: '⏳ Unreviewed',
  source_language_located: '⚠️ Disputed against the Arabic',
  reviewer_approved_translation_only: '✓ Translation-approved',
  source_language_proposition_verified: '✅ Source-verified',
  independently_reconstructed: '✅ Independently reconstructed',
  double_reviewed: '✅✅ Double-reviewed'
};

async function checkComparisonExists(sura, aya) {
  try {
    const url = `${SUPABASE_URL}/rest/v1/propositions?select=id,tafsir_entries!inner(sura,aya)&tafsir_entries.sura=eq.${sura}&tafsir_entries.aya=eq.${aya}&limit=1`;
    const res = await fetch(url, { headers: HEADERS });
    if (!res.ok) return false;
    const rows = await res.json();
    return Array.isArray(rows) && rows.length > 0;
  } catch (e) { return false; }
}

async function loadComparisonView(sura, aya) {
  const container = document.getElementById(`cmp-${aya}`);
  if (!container) return;
  container.innerHTML = `<div class="loading" style="padding:16px;"><span class="spinner"></span>Loading comparison...</div>`;

  try {
    const propUrl = `${SUPABASE_URL}/rest/v1/propositions?select=id,statement_en,verification_state,claim_types(code,label_en),tafsir_entries!inner(scholar_key,sura,aya)&tafsir_entries.sura=eq.${sura}&tafsir_entries.aya=eq.${aya}`;
    const propRes = await fetch(propUrl, { headers: HEADERS });
    const props = await propRes.json();

    if (!Array.isArray(props) || !props.length) {
      container.innerHTML = `<div class="info-box" style="color:#595959;font-style:italic;">No comparison data for ${sura}:${aya}.</div>`;
      return;
    }
    const ids = props.map(p => p.id).join(',');

    const [voiceRows, evidenceRows, relRows, entryCheckRows] = await Promise.all([
      fetch(`${SUPABASE_URL}/rest/v1/proposition_voice_chain?select=proposition_id,originating_voice_type,originating_voice_name,quoted_collection,sources(title,author)&proposition_id=in.(${ids})`, { headers: HEADERS }).then(r => r.json()).catch(() => []),
      fetch(`${SUPABASE_URL}/rest/v1/proposition_evidence?select=proposition_id,semantic_link_note,evidence_units(id,unit_type,attributed_authority_name,content_summary,independence_state,evidence_transmission_routes(id))&proposition_id=in.(${ids})`, { headers: HEADERS }).then(r => r.json()).catch(() => []),
      fetch(`${SUPABASE_URL}/rest/v1/proposition_relationships?select=from_proposition_id,to_proposition_id,notes,confidence,review_status,relationship_types(code,label_en)&or=(from_proposition_id.in.(${ids}),to_proposition_id.in.(${ids}))`, { headers: HEADERS }).then(r => r.json()).catch(() => []),
      fetch(`${SUPABASE_URL}/rest/v1/tafsir_entries?select=scholar_key&sura=eq.${sura}&aya=eq.${aya}`, { headers: HEADERS }).then(r => r.json()).catch(() => [])
    ]);

    // Voice-chain ids, needed to find any disputed-attribution rows that
    // reference them -- fetched via a second small query rather than
    // assuming the earlier query returned ids (it didn't select id).
    const voiceIdRows = await fetch(`${SUPABASE_URL}/rest/v1/proposition_voice_chain?select=id,proposition_id,originating_voice_name&proposition_id=in.(${ids})`, { headers: HEADERS }).then(r => r.json()).catch(() => []);
    const voiceIds = voiceIdRows.map(v => v.id).join(',');
    const conflictRows = voiceIds ? await fetch(`${SUPABASE_URL}/rest/v1/voice_chain_attribution_conflicts?select=shared_authority_name,conflict_note,status,voice_chain_id_a,voice_chain_id_b&or=(voice_chain_id_a.in.(${voiceIds}),voice_chain_id_b.in.(${voiceIds}))`, { headers: HEADERS }).then(r => r.json()).catch(() => []) : [];

    // Recorded defects for propositions whose statement was checked against
    // the Arabic and found not to match. Fetched here so a disputed statement
    // can show WHY it is disputed rather than only a small status label.
    const defectRows = await fetch(`${SUPABASE_URL}/rest/v1/proposition_defect_reader?select=proposition_id,defect_reason&proposition_id=in.(${ids})`, { headers: HEADERS }).then(r => r.json()).catch(() => []);
    const defectByProp = {};
    if (Array.isArray(defectRows)) defectRows.forEach(d => { defectByProp[d.proposition_id] = d.defect_reason; });

    // Group voice + evidence by proposition_id
    const voiceByProp = {}, evidenceByProp = {};
    voiceRows.forEach(v => { (voiceByProp[v.proposition_id] = voiceByProp[v.proposition_id] || []).push(v); });
    evidenceRows.forEach(e => { (evidenceByProp[e.proposition_id] = evidenceByProp[e.proposition_id] || []).push(e); });

    // Group propositions by claim type (the research-question axis),
    // then list every scholar's proposition under it -- deliberately NOT
    // computing an auto agreement/disagreement count or majority badge;
    // that oversimplification was explicitly identified and corrected
    // during Pilot B's review, and this view does not reintroduce it.
    const byClaimType = {};
    props.forEach(p => {
      const ct = p.claim_types?.label_en || 'Uncategorized';
      (byClaimType[ct] = byClaimType[ct] || []).push(p);
    });

    let html = `<div style="background:#FFFBF0;border:1px solid #E8C97B;border-radius:10px;padding:14px;margin-bottom:14px;">`;
    const researchQuestion = await fetchResearchQuestion(sura, aya);
    if (researchQuestion) {
      html += `<div style="font-size:12px;font-weight:700;color:#8B5E0A;margin-bottom:4px;">RESEARCH QUESTION</div>
                <div style="font-size:13px;color:#3a2f1a;line-height:1.5;">${escapeHtml(researchQuestion)}</div>`;
    }
    html += `</div>`;

    // Coverage / source-data limitations -- checked live, not hardcoded,
    // so it stays correct if entries are ever added later.
    const presentScholars = new Set(entryCheckRows.map(r => r.scholar_key));
    const missing = TAFSIR_COMPARISON_SCHOLARS.filter(s => !presentScholars.has(s));
    if (missing.length) {
      html += `<div style="background:#FFF3E0;border:1px solid #E0A040;border-radius:8px;padding:10px 14px;margin-bottom:14px;font-size:12px;color:#8B5A00;">
        ⚠️ <b>Source-data limitation:</b> no entry available for ${missing.map(m => TAFSIR_SCHOLAR_LABELS[m]).join(', ')} at ${sura}:${aya}. Not present in the underlying dataset -- not the same as that commentator having no view.
      </div>`;
    }

    Object.entries(byClaimType).forEach(([ctLabel, plist]) => {
      html += `<div style="margin-bottom:18px;">
        <div style="font-size:11px;font-weight:700;letter-spacing:0.05em;color:#7d5f14;text-transform:uppercase;margin-bottom:8px;">${escapeHtml(ctLabel)}</div>`;
      plist.forEach(p => {
        const scholarKey = p.tafsir_entries.scholar_key;
        const scholarLabel = TAFSIR_SCHOLAR_LABELS[scholarKey] || scholarKey;
        const vchain = voiceByProp[p.id] || [];
        const evid = evidenceByProp[p.id] || [];
        const verLabel = VERIFICATION_LABELS[p.verification_state] || p.verification_state;
        const defect = defectByProp[p.id];

        html += `<div style="background:#fff;border:1px solid #E8E4DC;border-radius:8px;padding:12px 14px;margin-bottom:8px;">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px;margin-bottom:6px;flex-wrap:wrap;">
            <span style="font-size:12px;font-weight:700;color:#5A4A2A;">${escapeHtml(scholarLabel)}</span>
            <span style="font-size:10px;color:#595959;white-space:nowrap;">${verLabel}</span>
          </div>
          <div style="font-size:13px;color:#222;line-height:1.5;margin-bottom:8px;">${escapeHtml(p.statement_en)}</div>`;

        if (defect) {
          html += `<div style="font-size:12px;color:#8a4a1a;background:#FDF3E7;border:1px solid #F0DCC4;border-radius:6px;padding:8px 10px;margin-bottom:8px;">
            <b>Checked against the Arabic and disputed.</b> ${escapeHtml(defect)} This statement was extracted from the record and does not fully match its Arabic; it is shown so the record is complete, not as an established claim.</div>`;
        }

        if (vchain.length) {
          html += `<div style="font-size:11px;color:#666;margin-bottom:4px;">`;
          vchain.forEach(v => {
            const label = VOICE_TYPE_LABELS[v.originating_voice_type] || v.originating_voice_type;
            const name = v.originating_voice_name ? `: <b>${escapeHtml(v.originating_voice_name)}</b>` : '';
            const coll = v.quoted_collection ? ` <span style="color:#595959;">(${escapeHtml(v.quoted_collection)})</span>` : '';
            html += `<div>${label}${name}${coll}</div>`;
          });
          html += `</div>`;
        }

        if (evid.length) {
          html += `<div style="font-size:11px;color:#7A6A3A;border-top:1px dashed #E8E4DC;padding-top:6px;margin-top:6px;">`;
          evid.forEach(e => {
            const eu = e.evidence_units;
            if (!eu) return;
            const routeCount = (eu.evidence_transmission_routes || []).length;
            const routeNote = routeCount > 1 ? ` — ${routeCount} transmission routes, counted as one report` : (routeCount === 1 ? ` — 1 route` : '');
            html += `<div>📎 Evidence: ${eu.attributed_authority_name ? escapeHtml(eu.attributed_authority_name) + ' — ' : ''}${escapeHtml(eu.content_summary || eu.unit_type)}${routeNote} <span style="color:#595959;">[independence: ${eu.independence_state}]</span></div>`;
          });
          html += `</div>`;
        }
        html += `</div>`;
      });
      html += `</div>`;
    });

    if (conflictRows.length) {
      html += `<div style="background:#FDECEA;border:1px solid #E0968C;border-radius:8px;padding:12px 14px;margin-top:6px;">
        <div style="font-size:12px;font-weight:700;color:#B03A2E;margin-bottom:4px;">⚠️ DISPUTED ATTRIBUTION — UNRESOLVED</div>`;
      conflictRows.forEach(c => {
        html += `<div style="font-size:12px;color:#7a2a20;line-height:1.5;margin-bottom:4px;"><b>${escapeHtml(c.shared_authority_name)}:</b> ${escapeHtml(c.conflict_note)}</div>`;
      });
      html += `</div>`;
    }

    if (relRows.length) {
      html += `<div style="background:#EEF3F8;border:1px solid #A9C2D9;border-radius:8px;padding:12px 14px;margin-top:10px;">
        <div style="font-size:12px;font-weight:700;color:#2E5A8A;margin-bottom:4px;">🔗 CROSS-REFERENCE RELATIONSHIPS</div>`;
      relRows.forEach(r => {
        html += `<div style="font-size:12px;color:#2E4A6A;line-height:1.5;margin-bottom:4px;">
          <b>${escapeHtml(r.relationship_types?.label_en || '')}</b> (confidence: ${r.confidence}, ${r.review_status.replace('_',' ')}): ${escapeHtml(r.notes || '')}
        </div>`;
      });
      html += `</div>`;
    }

    container.innerHTML = html;
  } catch (e) {
    container.innerHTML = `<div class="error-box">⚠️ Failed to load comparison view: ${e.message}</div>`;
  }
}

function toggleComparisonView(sura, aya) {
  const container = document.getElementById(`cmp-${aya}`);
  if (!container) return;
  const showing = container.style.display !== 'none';
  container.style.display = showing ? 'none' : 'block';
  if (!showing && !container.dataset.loaded) {
    container.dataset.loaded = '1';
    loadComparisonView(sura, aya);
  }
}


function formatTafsirEnglish(text) {
  // Format display only: preserve wording and escape all source HTML.
  return String(text).split(/\n\s*\n|\n(?=#{1,6}\s)/).filter(Boolean).map(block => {
    const heading=block.match(/^#{1,6}\s+(.+)$/);
    if(heading)return '<h4>'+escapeHtml(heading[1])+'</h4>';
    let chunks=[block.trim()];
    if(block.length>850 && typeof Intl.Segmenter==='function'){
      const sentences=Array.from(new Intl.Segmenter('en',{granularity:'sentence'}).segment(block),x=>x.segment);
      chunks=[];let group='';
      sentences.forEach(sentence=>{group+=sentence;if(group.length>=450){chunks.push(group);group='';}});
      if(group)chunks.push(group);
    }
    return chunks.map(part=>{
      const safe=escapeHtml(part.trim()).replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
      return '<p>'+safe.replace(/\n/g,'<br>')+'</p>';
    }).join('');
  }).join('');
}

async function loadTafsirPanel(sura, aya) {
  const panel = document.getElementById(`tp-${aya}-tafsir`);
  if (!panel || !panel.querySelector('.loading')) return;
  const tabBtn = document.getElementById(`tafsir-tab-${aya}`);
  const current = traditionState[tradKey(sura, aya, 'tafsir')] || 'sunni';
  let defaultLang = tafsirLangState[`${sura}:${aya}`] || 'both';
  let allRows = [];
  try {
    allRows = await sbFetch('tafsir_entries', {
      select: 'source_name,scholar_name,tradition,content,scholar_key,language',
      sura: `eq.${sura}`,
      aya: `eq.${aya}`
    });
  } catch {}
  // Detect available languages AFTER fetching
  const availableLangs = new Set(allRows.map(r => r.language));
  // If 'both' is requested but not all core languages available, pick the first available
  if (defaultLang === 'both' && (!availableLangs.has('ar') || !availableLangs.has('en'))) {
    if (availableLangs.has('en')) defaultLang = 'en';
    else if (availableLangs.has('ar')) defaultLang = 'ar';
    else if (availableLangs.has('ti')) defaultLang = 'ti';
    else defaultLang = Array.from(availableLangs)[0];
  }
  const lang = defaultLang;
  if (tabBtn) tabBtn.textContent = allRows.length > 0 ? `Tafsir (${allRows.length})` : 'Tafsir';
  // Non-blocking: check for comparison-engine data in parallel with the
  // normal render below. Most verses have none; this never delays the
  // ordinary Tafsir list from appearing.
  checkComparisonExists(sura, aya).then(exists => {
    if (!exists) return;
    const btn = document.getElementById(`cmp-toggle-${aya}`);
    if (btn) btn.style.display = 'inline-block';
  });

  function buildTafsirContent(lang) {
    // Group by scholar_key — support multiple languages
    const scholars = {};
    const langCodes = new Set();
    allRows.forEach(r => {
      const key = r.scholar_key || r.scholar_name;
      if (!scholars[key]) scholars[key] = { name: r.source_name || r.scholar_name, tradition: r.tradition, ar: null, en: null, ti: null };
      if (r.language === 'ar') scholars[key].ar = r.content;
      else if (r.language === 'en') scholars[key].en = r.content;
      else if (r.language === 'ti') scholars[key].ti = r.content;
      langCodes.add(r.language);
    });

    if (Object.keys(scholars).length === 0) {
      return `<div class="info-box" style="color:#595959;font-style:italic;">No tafsir in database for ${sura}:${aya}. Use the AI Analysis tab instead.</div>`;
    }

    const hasAr = allRows.some(r => r.language === 'ar');
    const hasEn = allRows.some(r => r.language === 'en');
    const hasTi = allRows.some(r => r.language === 'ti');

    // Lang toggle bar
    let toggleBar = `<div style="display:flex;gap:6px;margin-bottom:12px;flex-wrap:wrap;">`;
    if (hasEn) toggleBar += `<button onclick="setTafsirLang(${sura},${aya},'en')" style="padding:5px 14px;border-radius:20px;border:2px solid ${lang==='en'?'#886a1f':'#D4C9A8'};background:${lang==='en'?'#886a1f':'#fff'};color:${lang==='en'?'#fff':'#666'};font-size:12px;font-weight:700;cursor:pointer;">English</button>`;
    if (hasAr) toggleBar += `<button onclick="setTafsirLang(${sura},${aya},'ar')" style="padding:5px 14px;border-radius:20px;border:2px solid ${lang==='ar'?'#886a1f':'#D4C9A8'};background:${lang==='ar'?'#886a1f':'#fff'};color:${lang==='ar'?'#fff':'#666'};font-size:12px;font-weight:700;cursor:pointer;">عربي</button>`;
    if (hasTi) toggleBar += `<button onclick="setTafsirLang(${sura},${aya},'ti')" style="padding:5px 14px;border-radius:20px;border:2px solid ${lang==='ti'?'#886a1f':'#D4C9A8'};background:${lang==='ti'?'#886a1f':'#fff'};color:${lang==='ti'?'#fff':'#666'};font-size:12px;font-weight:700;cursor:pointer;">ትግርኛ</button>`;
    if ((hasAr && hasEn) || (hasTi && (hasAr || hasEn))) toggleBar += `<button onclick="setTafsirLang(${sura},${aya},'both')" style="padding:5px 14px;border-radius:20px;border:2px solid ${lang==='both'?'#886a1f':'#D4C9A8'};background:${lang==='both'?'#886a1f':'#fff'};color:${lang==='both'?'#fff':'#666'};font-size:12px;font-weight:700;cursor:pointer;">Both</button>`;
    if (hasAr && hasEn) {
      toggleBar += `<button onclick="analyzeTafsirAccuracy(${sura},${aya})" style="padding:5px 14px;border-radius:20px;border:2px solid #2E7D32;background:#E8F5E9;color:#2E7D32;font-size:12px;font-weight:700;cursor:pointer;">🔍 Accuracy</button>`;
      // Option B: auto-loading compact fidelity badge (score shown without a click; full breakdown still opens via the button above)
      toggleBar += `<span id="fidbadge-${sura}-${aya}" style="display:none;"></span>`;
      setTimeout(function(){ loadTafsirBadge(sura, aya); }, 0);
    }
    // Research Comparison toggle -- hidden by default; a parallel, non-blocking
    // check in loadTafsirPanel reveals it only when comparison data actually
    // exists for this verse (currently: 53:5, 53:6, 18:50, 2:34, 38:33).
    toggleBar += `<button id="cmp-toggle-${aya}" onclick="toggleComparisonView(${sura},${aya})" style="display:none;padding:5px 14px;border-radius:20px;border:2px solid #6A4FA0;background:#F1ECFA;color:#6A4FA0;font-size:12px;font-weight:700;cursor:pointer;">🔬 Research Comparison</button>`;
    toggleBar += `</div><div id="cmp-${aya}" style="display:none;margin-bottom:14px;"></div>`;

    let html = toggleBar;
    const speakStore = [];
    Object.entries(scholars).forEach(([key, s]) => {
      if (current !== 'all' && !traditionMatchesTab(s.tradition, current)) return;
      const idx = speakStore.length;
      speakStore.push({ ar: s.ar || '', en: s.en || '', ti: s.ti || '' });
      html += `<div class="scholar-entry" data-tafsir-verse="${sura}:${aya}" data-tafsir-index="${idx}" data-tafsir-lang="${escapeHtml(lang)}">`;
      html += `<div class="scholar-name" style="display:flex;align-items:center;justify-content:space-between;gap:8px;"><span>${escapeHtml(s.name || key)}</span><button onclick="speakTafsirEntry('${sura}:${aya}',${idx})" title="Listen" style="flex-shrink:0;border:1px solid #D4C9A8;background:#FAF6EA;border-radius:50%;width:28px;height:28px;font-size:13px;cursor:pointer;">🔊</button></div>`;
      html += '<div class="tafsir-language-pair' + (lang === 'both' ? ' bilingual' : '') + '">';
      if (lang === 'en' || lang === 'both') {
        html += '<section class="tafsir-language-column" lang="en" dir="ltr"><div class="tafsir-language-label">English</div><div class="scholar-body">' + (s.en ? formatTafsirEnglish(s.en) : '<em>English translation not available.</em>') + '</div></section>';
      }
      if (lang === 'ar' || lang === 'both') {
        html += '<section class="tafsir-language-column tafsir-arabic-column" lang="ar" dir="rtl"><div class="tafsir-language-label">العربية</div><div class="scholar-body">' + (s.ar ? escapeHtml(s.ar) : '<em>النص العربي غير متوفر</em>') + '</div></section>';
      }
      html += '</div>';
      html += `</div>`;
    });
    window._tafsirSpeakData = window._tafsirSpeakData || {};
    window._tafsirSpeakData[`${sura}:${aya}`] = speakStore;
    return html;
  }

  panel.innerHTML = buildTradToggle(sura, aya, 'tafsir', current) + buildTafsirContent(lang);
  // store builder for lang switching + rows for accuracy analysis
  panel._buildTafsirContent = buildTafsirContent;
  panel._tradKey = {sura, aya, current};
  panel._allRows = allRows;
}

function setTafsirLang(sura, aya, lang) {
  tafsirLangState[`${sura}:${aya}`] = lang;
  const panel = document.getElementById(`tp-${aya}-tafsir`);
  if (panel && panel._buildTafsirContent) {
    const current = traditionState[tradKey(sura, aya, 'tafsir')] || 'sunni';
    const savedRows = panel._allRows;
    const savedBuilder = panel._buildTafsirContent;
    panel.innerHTML = buildTradToggle(sura, aya, 'tafsir', current) + savedBuilder(lang);
    panel._buildTafsirContent = savedBuilder; // re-attach
    panel._allRows = savedRows; // re-attach rows for accuracy analyzer
  }
}

async function loadAsbabPanel(sura, aya) {
  const panel = document.getElementById(`tp-${aya}-asbab`);
  if (!panel || !panel.querySelector('.loading')) return;
  const tabBtn = document.getElementById(`asbab-tab-${aya}`);
  const current = traditionState[tradKey(sura, aya, 'asbab')] || 'sunni';
  let entries = [];
  try {
    const rows = await sbFetch('asbab_al_nuzul', {
      select: 'scholar,tradition,reason_text,source',
      sura_id: `eq.${sura}`,
      aya_number: `eq.${aya}`
    });
    entries = rows.map(r => ({
      scholar: r.scholar || 'Classical narration',
      tradition: r.tradition,
      text: r.reason_text,
      meta: r.source || null,
      isAI: false
    }));
  } catch {}
  if (tabBtn) tabBtn.textContent = entries.length > 0 ? `Asbāb (${entries.length})` : 'Asbāb';
  if (entries.length === 0) {
    entries = [{
      scholar: 'No recorded asbāb',
      tradition: current,
      text: `No classical reports (Al-Wahidi, As-Suyuti) in database for ${sura}:${aya}. Many verses have no specific revelation context; this does not indicate a gap in the record. Add entries to the asbab_al_nuzul table as you collect them.`,
      meta: null,
      isAI: true
    }];
  }
  panel.innerHTML = buildTradToggle(sura, aya, 'asbab', current) +
    renderScholarEntries(entries, current, 'No asbāb al-nuzūl found.');
}

function rowToHadithEntry(r) {
  let body = r.hadith_text || '';
  if (r.similarity_note) body += `\n\nSimilarity: ${r.similarity_note}`;
  if (r.difference_note) body += `\n\nDifference: ${r.difference_note}`;
  const metaParts = [];
  if (r.narrator) metaParts.push(`Narrator: ${r.narrator}`);
  if (r.collection) metaParts.push(r.collection);
  if (r.reference) metaParts.push('📖 ' + r.reference);

  // Grade badge — infer from hadith_grade or collection name
  const inferredGrade = (r.hadith_grade && r.hadith_grade !== 'ai_synthesis') ? r.hadith_grade :
    (r.collection||'').toLowerCase().includes('sahih') ? 'Sahih' :
    (r.collection||'').toLowerCase().includes('hasan') ? 'Hasan' : '';
  let gradeBadge = '';
  if (inferredGrade) {
    const g = inferredGrade.toLowerCase();
    const gradeColor = g.includes('sahih') ? '#1A7A48' :
                       g.includes('hasan') ? '#1A6FA8' :
                       g.includes('daif') || g.includes('weak') ? '#C0621A' : '#666';
    const gradeBg = g.includes('sahih') ? '#D5F5E3' :
                    g.includes('hasan') ? '#D6EAF8' :
                    g.includes('daif') || g.includes('weak') ? '#FDEBD0' : '#F0F0F0';
    gradeBadge = `<span style="display:inline-block;padding:2px 8px;border-radius:10px;font-size:10px;font-weight:700;background:${gradeBg};color:${gradeColor};border:1px solid ${gradeColor};margin-left:6px;">${inferredGrade}</span>`;
  }

  // Mark AI-generated hadiths clearly
  const isAIGenerated = r.hadith_grade === 'ai_synthesis' || r.is_ai_generated;

  return {
    scholar: (r.collection || 'Hadith') + (gradeBadge ? ' ' + gradeBadge : ''),
    tradition: r.tradition,
    text: body,
    meta: metaParts.join(' · ') || null,
    isAI: isAIGenerated,
    aya_number: r.aya_number,
    gradeBadge
  };
}

function jumpToVerse(sura, aya) {
  const card = document.getElementById('vc-' + aya);
  if (card) {
    card.scrollIntoView({ behavior: 'smooth', block: 'start' });
    const hadithBtn = document.getElementById(`hadith-tab-${aya}`);
    if (hadithBtn) setTimeout(() => hadithBtn.click(), 400);
  } else {
    const suraInput = document.getElementById('sura-input');
    const ayaInput = document.getElementById('aya-input');
    if (suraInput && ayaInput) {
      suraInput.value = sura;
      ayaInput.value = aya;
      const goBtn = document.querySelector('button[onclick*="go"], button[onclick*="Go"], button[onclick*="search"]');
      if (goBtn) goBtn.click();
    }
  }
}

function switchToTafsir(aya) {
  const tafsirBtn = document.getElementById(`tafsir-tab-${aya}`);
  if (tafsirBtn) tafsirBtn.click();
}

function rowToHadithEntryFromCorpus(r) {
  const metaParts = [];
  if (r.collection) metaParts.push(r.collection);
  if (r.hadith_number) metaParts.push('📖 ' + r.hadith_number);
  let gradeBadge = '';
  const g = (r.grade || '').toLowerCase();
  if (g) {
    const gradeColor = g.includes('sahih') ? '#1A7A48' : g.includes('hasan') ? '#1A6FA8' : (g.includes('daif') || g.includes('weak')) ? '#C0621A' : '#666';
    const gradeBg = g.includes('sahih') ? '#D5F5E3' : g.includes('hasan') ? '#D6EAF8' : (g.includes('daif') || g.includes('weak')) ? '#FDEBD0' : '#F0F0F0';
    gradeBadge = `<span style="display:inline-block;padding:2px 8px;border-radius:10px;font-size:10px;font-weight:700;background:${gradeBg};color:${gradeColor};border:1px solid ${gradeColor};margin-left:6px;">${r.grade}</span>`;
  }
  return {
    scholar: r.narrator || r.collection || 'Hadith',
    collection: r.collection || '',
    tradition: r.tradition,
    text: r.text_english || '',
    arabic_text: r.text_arabic || '',
    grade: r.grade || '',
    narrator: r.narrator || '',
    meta: metaParts.join(' · ') || null,
    isAI: false,
    aya_number: r.aya_number,
    gradeBadge,
    sourceUrl: r.source_url,
    _fromLinkTable: true
  };
}

async function loadHadithComparison(sura, aya, container) {
  container.innerHTML = `<div class="hadith-compare-loading" style="padding:12px 14px;font-size:12px;color:#8B7355;font-style:italic;">⚖️ Comparing linked hadith for consistency…</div>`;
  try {
    const resp = await fetch('/.netlify/functions/hadith-compare', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ sura, aya })
    });
    const data = await resp.json();
    if (data.error) { container.innerHTML = ''; return; }

    const contentNotesHtml = (data.content_notes && data.content_notes.length) ? data.content_notes.map(n => {
      const idx = n.hadith_idx;
      const consensusLabel = { settled: 'Well-established scholarly response', debated: 'Scholars differ on the resolution', unaddressed: 'Not resolved in available scholarship' }[n.scholarly_consensus] || '';
      return `<div style="padding:8px 0;border-top:1px dashed #D8CBA0;font-size:12px;">
        <div style="font-weight:600;color:#8A5A1A;margin-bottom:3px;">📖 Hadith [${idx}] — apparent difficulty</div>
        <div style="color:#3a3a3a;margin-bottom:3px;"><b>Reading literally:</b> ${escapeHtml(n.issue || '')}</div>
        <div style="color:#3a3a3a;"><b>Scholarly response:</b> ${escapeHtml(n.scholarly_response || '')}</div>
        ${consensusLabel ? `<div style="color:#8B7355;font-style:italic;margin-top:2px;font-size:11px;">${consensusLabel}</div>` : ''}
      </div>`;
    }).join('') : '';

    if (data.verdict === 'single') {
      if (!contentNotesHtml) { container.innerHTML = ''; return; }
      container.innerHTML = `
        <div class="hadith-compare-panel" style="margin:12px 14px;padding:12px;border-radius:10px;background:#FEF9E7;border:1px solid #8A6A0033;">
          ${contentNotesHtml}
        </div>`;
      return;
    }
    if (data.verdict === 'none') { container.innerHTML = ''; return; }

    const verdictMeta = {
      corroborating: { icon: '✅', label: 'Hadith corroborate each other', color: '#1A7A48', bg: '#D5F5E3' },
      mixed:         { icon: '⚖️', label: 'Hadith differ in some details', color: '#8A6A00', bg: '#FEF9E7' },
      contradictory: { icon: '⚠️', label: 'Hadith contain real contradictions', color: '#A6321A', bg: '#FDECEA' }
    }[data.verdict] || { icon: '⚖️', label: 'Mixed evidence', color: '#8A6A00', bg: '#FEF9E7' };

    let pairsHtml = '';
    if (data.pairs && data.pairs.length) {
      const relMeta = {
        corroborating: { icon: '✅', color: '#1A7A48' },
        differs_in_detail: { icon: '➖', color: '#8A6A00' },
        contradicting: { icon: '⚠️', color: '#A6321A' }
      };
      pairsHtml = data.pairs.map(p => {
        const m = relMeta[p.relation] || relMeta.differs_in_detail;
        return `<div style="display:flex;gap:8px;padding:6px 0;border-bottom:1px solid #F0ECE0;font-size:12px;">
          <span style="flex-shrink:0;color:${m.color};">${m.icon}</span>
          <span><b>[${p.hadith_a}] × [${p.hadith_b}]</b> — ${escapeHtml(p.note || '')}</span>
        </div>`;
      }).join('');
    }

    const refsHtml = (data.hadith_refs || []).map(r =>
      `<span style="display:inline-block;margin:2px 4px 2px 0;padding:2px 7px;background:#F5F3EC;border-radius:8px;font-size:10px;color:#6B5A2A;">[${r.idx}] ${escapeHtml(r.collection || '')}${r.reference ? ' #' + escapeHtml(String(r.reference)) : ''} · ${r.tradition || '?'} · ${r.grade || 'ungraded'}</span>`
    ).join('');

    container.innerHTML = `
      <div class="hadith-compare-panel" style="margin:12px 14px;padding:12px;border-radius:10px;background:${verdictMeta.bg};border:1px solid ${verdictMeta.color}33;">
        <div style="display:flex;align-items:center;gap:8px;font-weight:700;font-size:13px;color:${verdictMeta.color};margin-bottom:6px;">
          <span>${verdictMeta.icon}</span><span>${verdictMeta.label}</span>
          <span style="font-weight:500;font-size:11px;color:#8B7355;margin-left:auto;">${data.sampled ? `${data.hadith_count} of ${data.total_linked_count} hadith compared (sample)` : `${data.hadith_count} hadith compared`}</span>
        </div>
        <div style="font-size:12.5px;color:#3a3a3a;line-height:1.6;margin-bottom:8px;">${escapeHtml(data.summary || '')}</div>
        ${pairsHtml ? `<div style="margin:8px 0;">${pairsHtml}</div>` : ''}
        ${data.reliability_note ? `<div style="font-size:11.5px;color:#6B5A2A;font-style:italic;border-top:1px solid ${verdictMeta.color}33;padding-top:8px;margin-top:4px;">🔍 Reliability: ${escapeHtml(data.reliability_note)}</div>` : ''}
        ${contentNotesHtml ? `<div style="margin-top:4px;">${contentNotesHtml}</div>` : ''}
        <div style="margin-top:8px;">${refsHtml}</div>
      </div>`;
  } catch (e) {
    container.innerHTML = '';
  }
}

async function loadHadithPanel(sura, aya) {
  const panel = document.getElementById(`tp-${aya}-hadith`);
  if (!panel || !panel.querySelector('.loading')) return;
  const tabBtn = document.getElementById(`hadith-tab-${aya}`);
  const current = traditionState[tradKey(sura, aya, 'hadith')] || 'sunni';

  let directEntries = [];
  let suraHadith = [];

  // Hide AI-synthesized hadith from display: they are AI-generated and their
  // references (incl. those attributed to canonical collections) are unverified.
  // Only show entries backed by a real, sourced narration.
  const isRealHadith = r => (r.hadith_grade || '').toLowerCase() !== 'ai_synthesis' && !r.is_ai_generated;

  try {
    const rows = await sbFetch('hadith_connections', {
      select: 'hadith_text,narrator,collection,reference,hadith_grade,tradition,similarity_note,difference_note,aya_number,is_ai_generated',
      sura_id: `eq.${sura}`,
      aya_number: `eq.${aya}`
    });
    directEntries = rows.filter(isRealHadith).map(rowToHadithEntry);
  } catch {}

  // Merge in hadith linked via hadith_verse_links -> hadith_corpus_canonical
  // (a separate source populated by the pattern-extraction automation).
  // Combined so the tab shows the COMPLETE set of linked hadith, not just
  // whichever table happened to be queried first.
  try {
    const linkRows = await sbFetch('hadith_verse_links', {
      select: 'hadith_id',
      sura_id: `eq.${sura}`,
      aya_number: `eq.${aya}`
    });
    if (linkRows.length) {
      const ids = linkRows.map(r => r.hadith_id).join(',');
      const corpusRows = await sbFetch('hadith_corpus_canonical', {
        select: 'id,collection,hadith_number,tradition,text_english,text_arabic,narrator,grade,source_url,aya_number',
        id: `in.(${ids})`
      });
      const existingKeys = new Set(directEntries.map(e => (e.scholar || '') + '|' + (e.text || '').slice(0, 60)));
      corpusRows.forEach(r => {
        if (!r.text_english) return;
        const entry = rowToHadithEntryFromCorpus(r);
        const key = (entry.scholar || '') + '|' + (entry.text || '').slice(0, 60);
        if (!existingKeys.has(key)) { directEntries.push(entry); existingKeys.add(key); }
      });
    }
  } catch {}

  if (directEntries.length === 0) {
    try {
      const rows = await sbFetch('hadith_connections', {
        select: 'hadith_text,narrator,collection,reference,hadith_grade,tradition,similarity_note,difference_note,aya_number,is_ai_generated',
        sura_id: `eq.${sura}`,
        order: 'aya_number',
        limit: 50
      });
      suraHadith = rows.filter(isRealHadith).map(rowToHadithEntry);
    } catch {}

    // Also pull the sura-wide hadith_verse_links -> hadith_corpus_canonical
    // data (the same source merged into directEntries above) — without this,
    // the fallback only ever draws from the older, much smaller
    // hadith_connections table and misses most of what's actually linked.
    try {
      const linkRows = await sbFetch('hadith_verse_links', {
        select: 'hadith_id,aya_number',
        sura_id: `eq.${sura}`,
        order: 'aya_number',
        limit: 200
      });
      if (linkRows.length) {
        const ayaById = {};
        linkRows.forEach(r => { ayaById[r.hadith_id] = r.aya_number; });
        const ids = linkRows.map(r => r.hadith_id).join(',');
        const corpusRows = await sbFetch('hadith_corpus_canonical', {
          select: 'id,collection,hadith_number,tradition,text_english,grade,source_url',
          id: `in.(${ids})`
        });
        const existingKeys = new Set(suraHadith.map(e => (e.scholar || '') + '|' + (e.text || '').slice(0, 60)));
        corpusRows.forEach(r => {
          if (!r.text_english) return;
          const entry = rowToHadithEntryFromCorpus({ ...r, aya_number: ayaById[r.id] });
          const key = (entry.scholar || '') + '|' + (entry.text || '').slice(0, 60);
          if (!existingKeys.has(key)) { suraHadith.push(entry); existingKeys.add(key); }
        });
      }
    } catch {}
  }

  if (tabBtn) {
    tabBtn.textContent = directEntries.length > 0
      ? `Hadith (${directEntries.length})`
      : (suraHadith.length > 0 ? 'Hadith ◆' : 'Hadith');
  }

  let html = '';

  if (directEntries.length > 0) {
    html += buildTradToggle(sura, aya, 'hadith', current);
    html += `<div class="hadith-section-divider"><span class="hadith-section-title">Hadith linked to ${sura}:${aya} (${directEntries.length})</span></div>`;
    html += `<div id="hadith-compare-${aya}"></div>`;
    html += renderScholarEntries(directEntries, current, '');
    html += `<button class="hadith-action-btn secondary" onclick="switchToTafsir(${aya})">📖 Read Tafsīr for context</button>`;
    panel.innerHTML = html;
    if (directEntries.length >= 1) {
      const cmpContainer = document.getElementById(`hadith-compare-${aya}`);
      if (cmpContainer) loadHadithComparison(sura, aya, cmpContainer);
    }
    return;
  }

  html += `<div class="hadith-empty-notice">
    <b>No hadith directly linked to ${sura}:${aya}</b><br>
    <span style="font-weight:500;font-size:12px">This is common — most verses do not have a specific narration tied to them. Below are related hadith from the same sūrah for educational study.</span>
  </div>`;

  if (suraHadith.length > 0) {
    const grouped = {};
    suraHadith.forEach(e => {
      const k = e.aya_number;
      if (!grouped[k]) grouped[k] = [];
      grouped[k].push(e);
    });
    const verseNumbers = Object.keys(grouped).map(Number).sort((a, b) => a - b);

    html += `<div class="hadith-section-divider"><span class="hadith-section-title">Related Verses with Hadith in this Sūrah</span></div>`;
    verseNumbers.slice(0, 8).forEach(v => {
      const items = grouped[v];
      const preview = (items[0].text || '').slice(0, 120) + (items[0].text && items[0].text.length > 120 ? '…' : '');
      html += `<div class="hadith-related-verse-card" onclick="jumpToVerse(${sura},${v})">
        <span class="hadith-verse-badge">${sura}:${v}</span>
        <span class="hadith-verse-preview">${escapeHtml(preview)}</span>
        <span class="hadith-verse-count">${items.length} hadith</span>
      </div>`;
    });

    if (verseNumbers.length > 0) {
      // Build a sample spread across several verses (not just the first one
      // with hadith), and balanced across traditions — otherwise an
      // id-ordered pick tends to front-load one tradition (e.g. Sunni
      // entries happen to cluster at lower āyah numbers in some sūrahs),
      // making the toggle exist but the other tradition look empty even
      // when it isn't.
      const flatAll = [];
      verseNumbers.forEach(v => grouped[v].forEach(item => flatAll.push(item)));
      const bucket = t => flatAll.filter(e => (e.tradition || '').toLowerCase().startsWith(t));
      const sample = [...bucket('shia').slice(0, 6), ...flatAll.filter(e => !(e.tradition || '').toLowerCase().startsWith('shia')).slice(0, 6)];
      html += `<div class="hadith-section-divider"><span class="hadith-section-title">Sample Hadith from this Sūrah</span></div>`;
      html += buildTradToggle(sura, aya, 'hadith', current);
      html += renderScholarEntries(sample, current, emptyTabMessage(current, 'hadith'));
    }
  } else {
    html += `<div class="hadith-empty-notice" style="background:#F5F3EC">
      <b>No hadith available for Sūrah ${sura} yet</b><br>
      <span style="font-weight:500;font-size:12px">Coverage is being added gradually as more hadith are linked to verses.</span>
    </div>`;
  }

  html += `<div class="hadith-section-divider"><span class="hadith-section-title">Continue Your Study</span></div>`;
  html += `<div style="display:flex;gap:8px;flex-wrap:wrap">
    <button class="hadith-action-btn" onclick="switchToTafsir(${aya})">📖 Read Tafsīr of this verse</button>
    <button class="hadith-action-btn secondary" onclick="document.getElementById('xref-tab-${aya}').click()">🔗 View Cross-References</button>
  </div>`;

  panel.innerHTML = html;
}

// ============ Chronological view ============
let chronoData = null;
let chronoTradition = 'sunni';

function setChronoTradition(t) {
  chronoTradition = t;
  document.getElementById('chrono-btn-sunni').style.background = t==='sunni' ? '#846e32' : '#fff';
  document.getElementById('chrono-btn-sunni').style.color = t==='sunni' ? '#fff' : '#999';
  document.getElementById('chrono-btn-shia').style.background = t==='shia' ? '#846e32' : '#fff';
  document.getElementById('chrono-btn-shia').style.color = t==='shia' ? '#fff' : '#999';
  renderChrono();
}

async function loadChrono() {
  if (chronoData) { renderChrono(); return; }
  const list = document.getElementById('chronoList');
  try {
    const rows = await sbFetch('chronological_order', {
      select: 'sura_id,revelation_order,revelation_place,sunni_order,shia_order',
      order: 'revelation_order'
    });
    chronoData = rows;
    renderChrono();
  } catch(e) {
    list.innerHTML = `<div style="color:#BBB;font-style:italic;font-size:12px;padding:20px;text-align:center">Could not load chronological order.<br><span style="font-size:10px;color:#EEA">${e.message}</span></div>`;
    console.error('Chrono load error:', e);
  }
}

function renderChrono() {
  const list = document.getElementById('chronoList');
  if (!chronoData || chronoData.length === 0) {
    list.innerHTML = `<div style="color:#BBB;font-style:italic;font-size:12px;padding:20px;text-align:center">No chronological data in database.</div>`;
    return;
  }

  const sunniSource = `<div style="background:#FDF8EE;border:1px solid #E8C97B;border-radius:8px;padding:10px 12px;margin:8px 12px;font-size:11px;color:#8B7355;line-height:1.6">
    <b style="color:#846e32">Sunni Source:</b> Based on the narration of Ibn Abbas as recorded by Al-Suyuti in <i>Al-Itqan fi Ulum al-Quran</i> and Ibn al-Nadim's <i>Al-Fihrist</i>. This is the most widely accepted order among Sunni scholars.
  </div>`;
  const shiaSource = `<div style="background:#E8F4FD;border:1px solid #AED6F1;border-radius:8px;padding:10px 12px;margin:8px 12px;font-size:11px;color:#2471A3;line-height:1.6">
    <b style="color:#2980B9">Shia Source:</b> Based on narrations from Imam Ja'far al-Sadiq and recorded in Al-Ya'qubi's <i>Tarikh</i> and Sheikh al-Tusi's <i>Al-Tibyan</i>. Differences reflect distinct chains of transmission (isnad) preserved in Shia hadith collections.
  </div>`;

  const sourceNote = chronoTradition === 'shia' ? shiaSource : sunniSource;
  const diffNote = `<div style="background:#F8F6F0;border:1px solid #E8E4DC;border-radius:8px;padding:8px 12px;margin:0 12px 8px;font-size:10px;color:#595959;">
    <span style="background:#FDEBD0;border-radius:3px;padding:1px 6px;color:#E67E22;font-weight:700;">≠</span> = order differs between traditions
  </div>`;

  const orderKey = chronoTradition === 'shia' ? 'shia_order' : 'sunni_order';
  const sorted = [...chronoData].sort((a, b) => {
    const oa = a[orderKey] ?? a.revelation_order ?? 999;
    const ob = b[orderKey] ?? b.revelation_order ?? 999;
    return oa - ob;
  });

  const rows = sorted.map(c => {
    const info = allSuras.find(s => (s.sura_id || s.id) === c.sura_id) || {};
    const arabic = info.sura_name_arabic || info.name_arabic || ARABIC_NAMES[c.sura_id] || `سورة ${c.sura_id}`;
    const english = info.sura_name_english || info.name_english || '';
    const sunni = c.sunni_order ?? c.revelation_order ?? '?';
    const shia = c.shia_order ?? '?';
    const differs = sunni !== shia && shia !== '?';
    const placeClass = c.revelation_place === 'medinan' ? 'place-medinan' : 'place-meccan';
    const placeLabel = c.revelation_place === 'medinan' ? 'Medinan' : 'Meccan';
    const diffBadge = differs ? `<span style="background:#FDEBD0;border-radius:3px;padding:1px 5px;font-size:9px;color:#E67E22;font-weight:700;margin-left:4px;">≠</span>` : '';

    return `<div class="chrono-item" onclick="selectSura(${c.sura_id}); switchSidebarTab('suras')" style="border-bottom:1px solid #F0EDE6;padding:7px 10px;gap:6px;${differs ? 'background:#FFFBF3;' : ''}">
      <div style="display:flex;flex-direction:column;align-items:center;min-width:52px;gap:2px;">
        <div style="font-size:9px;color:#2980B9;font-weight:700;">S</div>
        <div style="font-size:12px;color:#2980B9;font-weight:700;">${sunni}</div>
        <div style="font-size:9px;color:#E67E22;font-weight:700;margin-top:2px;">Sh</div>
        <div style="font-size:12px;color:#E67E22;font-weight:700;">${shia}</div>
      </div>
      <div class="chrono-body" style="flex:1;min-width:0;">
        <div style="font-family:'Amiri',serif;font-size:14px;color:#1a1a1a;">${escapeHtml(arabic)}${diffBadge}</div>
        <div style="font-size:11px;color:#8B7355;">${c.sura_id}. ${escapeHtml(english)}</div>
        <div style="margin-top:2px;"><span class="chrono-place ${placeClass}">${placeLabel}</span></div>
      </div>
    </div>`;
  }).join('');

  list.innerHTML = sourceNote + diffNote +
    `<div style="display:flex;padding:4px 10px;background:#F8F6F0;border-bottom:1px solid #E8E4DC;">
      <div style="min-width:52px;font-size:9px;font-weight:700;color:#595959;text-align:center;">SUNNI / SHIA</div>
      <div style="font-size:9px;font-weight:700;color:#595959;margin-left:6px;">SURA</div>
    </div>` + rows;
}

// ============ Bookmarks & Notes (localStorage) ============
function bmKey(suraId, ayaNum) { return `bm_${suraId}_${ayaNum}`; }
function noteKey(suraId, ayaNum) { return `note_${suraId}_${ayaNum}`; }

function isBookmarked(ayaNum, suraId) {
  return !!localStorage.getItem(bmKey(suraId, ayaNum));
}

function toggleBookmark(ayaNum, suraId) {
  const key = bmKey(suraId, ayaNum);
  const btn = document.getElementById('bm-' + ayaNum);
  const showToast = (msg, color) => {
    const t = document.createElement('div');
    t.style.cssText = `position:fixed;bottom:100px;left:50%;transform:translateX(-50%);background:${color};color:#fff;padding:8px 18px;border-radius:20px;font-size:13px;font-weight:700;z-index:999999;`;
    t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(() => t.remove(), 1800);
  };
  if (localStorage.getItem(key)) {
    localStorage.removeItem(key);
    if (btn) btn.textContent = '🏷️';
    showToast('Bookmark removed', '#8a7a5a');
  } else {
    const aya = CURRENT_AYAS.find(a => a.aya_number === ayaNum) || {};
    const arabic = getSafeArabicText(aya) || aya.arabic || '';
    const english = aya.english || '';
    const tigrinya = aya.tigrinya || aya.aya_text || '';
    try {
      localStorage.setItem(key, JSON.stringify({ suraId, ayaNum, arabic, english, tigrinya, savedAt: new Date().toISOString() }));
      if (btn) btn.textContent = '🔖';
      showToast('🔖 Bookmarked ' + suraId + ':' + ayaNum, '#886a1f');
    } catch(err) {
      showToast('Bookmark failed to save — storage may be full/blocked', '#B23A3A');
    }
  }
  renderSavedList();
}

let currentNoteKey = null;
let currentNoteSura = null;
let currentNoteAya = null;
function openNote(ayaNum, suraId) {
  try {
    currentNoteKey = noteKey(suraId, ayaNum);
    currentNoteSura = suraId;
    currentNoteAya = ayaNum;
    const labelEl = document.getElementById('noteVerseLabel');
    const editorEl = document.getElementById('noteText');
    const modalEl = document.getElementById('noteModal');
    if (!modalEl) { alert('Note dialog not found in page. Please refresh.'); return; }
    if (labelEl) labelEl.textContent = `${suraId}:${ayaNum}`;
    if (editorEl) editorEl.innerHTML = localStorage.getItem(currentNoteKey) || '';
    modalEl.classList.add('open');
    setTimeout(() => { if (editorEl) editorEl.focus(); }, 50);
  } catch(err) {
    alert('Could not open note: ' + err.message);
  }
}

function saveNote() {
  if (!currentNoteKey) return;
  const editorEl = document.getElementById('noteText');
  const html = editorEl ? editorEl.innerHTML.trim() : '';
  // Strip if it's just empty tags like <br> or <div><br></div>
  const plain = editorEl ? editorEl.innerText.trim() : '';
  if (plain) localStorage.setItem(currentNoteKey, html);
  else localStorage.removeItem(currentNoteKey);
  document.getElementById('noteModal').classList.remove('open');
  renderSavedList();
}

function deleteNote() {
  if (currentNoteKey) localStorage.removeItem(currentNoteKey);
  document.getElementById('noteModal').classList.remove('open');
  renderSavedList();
}

// ─── Social Media Card generator ──────────────────────────────────
const SOCIAL_FORMATS_MAIN = {
  tiktok: { w: 1080, h: 1920 },
  square: { w: 1080, h: 1080 },
  story:  { w: 1080, h: 1920 },
  wide:   { w: 1200, h: 675 },
};
/* These styles affect the downloaded card itself, not the verse toolbar. */
const SOCIAL_STYLES_MAIN = {
  midnight: { label:'Midnight Gold', a:'#061229', b:'#12356E', c:'#0B2149', primary:'#FFD640', text:'#FFE97A', border:'rgba(255,214,64,0.90)', glow:'rgba(255,214,64,0.20)', motif:'rgba(255,214,64,0.12)' },
  emerald: { label:'Emerald Garden', a:'#062B27', b:'#0B5A4C', c:'#123B31', primary:'#E9CB70', text:'#FFF0B4', border:'rgba(233,203,112,0.92)', glow:'rgba(233,203,112,0.18)', motif:'rgba(233,203,112,0.12)' },
  parchment: { label:'Classic Parchment', a:'#F7E9C8', b:'#E6C982', c:'#FFF8E8', primary:'#77551E', text:'#34250E', border:'rgba(119,85,30,0.90)', glow:'rgba(173,123,39,0.16)', motif:'rgba(119,85,30,0.11)' },
  rose: { label:'Rose & Night', a:'#210D25', b:'#5B1B4A', c:'#172346', primary:'#F3C873', text:'#FFF0CE', border:'rgba(243,200,115,0.92)', glow:'rgba(243,200,115,0.19)', motif:'rgba(243,200,115,0.12)' }
};
let _socialMainSura = null, _socialMainAya = null, _socialMainFormat = 'tiktok', _socialMainStyle = 'midnight';
let _socialNavigationContext = null;  // {type, theme, verses}
let _socialMainVerseList = null, _socialMainVerseListIdx = 0;
let _currentCrossRefList = null; // Store cross-ref list for social card navigation
let _socialMainVerse = null;
// Which languages appear on the CARD. Seeded from the page's global
// langState the first time a card is opened, but kept separate after
// that: choosing what to publish is not the same choice as what to
// read on the page, and changing one should not silently change the other.
let _socialMainLangs = null;

function wrapCanvasTextMain(ctx, text, maxWidth){
  const words = (text || '').split(' ');
  const lines = [];
  let line = '';
  for (const word of words) {
    const test = line ? line + ' ' + word : word;
    if (ctx.measureText(test).width > maxWidth && line) { lines.push(line); line = word; }
    else line = test;
  }
  if (line) lines.push(line);
  return lines;
}

const SOCIAL_FIELD_MAP = {
  arabic:'arabic', translit:'arabic_transliteration', english:'english', tigrinya:'tigrinya',
  amharic:'amharic', oromo:'oromo', somali:'somali', german:'german', urdu:'urdu', swedish:'swedish', norwegian:'norwegian', tigrinya2:'tigrinya2',
  bengali:'bengali', malay:'malay', spanish:'spanish', chinese:'chinese', swahili:'swahili', hausa:'hausa',
};
const SOCIAL_VT_LANGS = { bn:'bengali', ms:'malay', es:'spanish', zh:'chinese', sw:'swahili', ha:'hausa' };


// Open social card and set current cross-ref list
function openSocialCardWithCrossRefList(sura, aya, verseListJson) {
  try {
    _currentCrossRefList = JSON.parse(verseListJson);
  } catch(e) {
    _currentCrossRefList = null;
  }
  openSocialCardMain(sura, aya);
}


async function openSocialCardMain(sura, aya, crossRefTheme){
  _socialMainSura = sura; _socialMainAya = aya; _socialMainFormat = 'tiktok'; _socialMainStyle = 'midnight';
  _socialMainVerseList = null; _socialMainVerseListIdx = 0;
  document.getElementById('socialOverlayMain').style.display = 'flex';
  document.getElementById('socialCanvasLoadingMain').style.display = 'block';
  document.getElementById('socialCanvasMain').style.display = 'none';
  const _lw = document.getElementById('scm-langs-wrap');
  if (_lw) _lw.style.display = 'none';
  setSocialFormatMainUI('tiktok');
  setSocialStyleMain('midnight');
  
  // DEBUGGING: Log the theme being passed
  console.log('[OPEN CARD] sura=' + sura + ', aya=' + aya + ', theme=' + (crossRefTheme || 'null'));
  console.log('[OPEN CARD] Cache keys available:', window._crossRefThemeLists ? Object.keys(window._crossRefThemeLists) : 'NO CACHE');
  
  try {
    const res = await fetch(`${SUPABASE_URL}/rest/v1/ayas?select=arabic,arabic_transliteration,english,tigrinya,amharic,oromo,somali,german,urdu&sura_id=eq.${sura}&aya_number=eq.${aya}`,
      { headers: { apikey: SUPABASE_KEY, Authorization: 'Bearer ' + SUPABASE_KEY } });
    const rows = await res.json();
    _socialMainVerse = rows[0] || {};
    // The 6 newer languages live in verse_translations, not as ayas columns.
    const vtRes = await fetch(`${SUPABASE_URL}/rest/v1/verse_translations?select=lang,text&verse_key=eq.${sura}:${aya}&lang=in.(${Object.keys(SOCIAL_VT_LANGS).join(',')})`,
      { headers: { apikey: SUPABASE_KEY, Authorization: 'Bearer ' + SUPABASE_KEY } });
    const vtRows = await vtRes.json();
    if (Array.isArray(vtRows)) vtRows.forEach(r => { _socialMainVerse[SOCIAL_VT_LANGS[r.lang]] = r.text; });
    resetSocialLangsMain();
    document.getElementById('socialCanvasLoadingMain').style.display = 'none';
    document.getElementById('socialCanvasMain').style.display = 'inline-block';
    drawSocialCardMain();
  } catch(e) {
    document.getElementById('socialCanvasLoadingMain').textContent = 'Could not load verse text.';
  }
  
  // Set cross-reference navigation context at the END (outside try-catch)
  if (crossRefTheme && window._crossRefThemeLists && window._crossRefThemeLists[crossRefTheme]) {
    const verseList = window._crossRefThemeLists[crossRefTheme];
    _socialNavigationContext = {
      type: 'cross-reference',
      theme: crossRefTheme,
      verses: verseList
    };
    console.log('[DEBUG] Context SET at END of openSocialCardMain:', _socialNavigationContext);
  } else {
    _socialNavigationContext = null;
  }
}

// Open social card with cross-reference verse list for navigation
async function openSocialCardWithList(sura, aya, idx, verseListJson) {
  _socialMainVerseList = JSON.parse(verseListJson);
  _socialMainVerseListIdx = idx;
  // Update nav button states
  updateSocialCardNavButtons();
  await openSocialCardMain(sura, aya);
}

// Navigate within verse list
// Cross-references now use qhXrefCard() -> the shared social-card.js modal.

function navigateSocialCardList(direction) {
  const currentKey = String(_socialMainSura) + ':' + String(_socialMainAya);
  const ctx = _socialNavigationContext;
  
  // DEBUGGING
  console.log('[NAVIGATE] direction=' + direction + ', current=' + currentKey);
  console.log('[NAVIGATE] context type=' + (ctx ? ctx.type : 'NULL'));
  if (ctx) console.log('[NAVIGATE] context verses=' + ctx.verses.join(' → '));

  // If we have a cross-reference context, use it
  if (ctx && ctx.type === 'cross-reference' && Array.isArray(ctx.verses) && ctx.verses.length > 0) {
    console.log('[DEBUG] Using cross-ref context, verses:', ctx.verses);
    const currentIdx = ctx.verses.indexOf(currentKey);
    console.log('[DEBUG] Current index:', currentIdx);
    
    if (currentIdx !== -1) {
      const newIdx = currentIdx + direction;
      console.log('[DEBUG] New index:', newIdx);
      if (newIdx >= 0 && newIdx < ctx.verses.length) {
        const parts = ctx.verses[newIdx].split(':');
        console.log('[DEBUG] Moving to:', ctx.verses[newIdx]);
        // Save context before calling (in case it gets cleared)
        const savedContext = _socialNavigationContext;
        openSocialCardMain(Number(parts[0]), Number(parts[1]));
        // Restore context after (so next navigation still works)
        _socialNavigationContext = savedContext;
        return;
      }
    }
  }
  
  console.log('[DEBUG] No cross-ref context, using chapter fallback');

  // Fallback: chapter navigation
  const newAya = _socialMainAya + direction;
  const surahLengths = {1:7,2:286,3:200,4:176,5:120,6:165,7:206,8:75,9:129,10:109,11:123,12:111,13:43,14:52,15:99,16:128,17:111,18:110,19:98,20:135,21:112,22:78,23:118,24:64,25:77,26:227,27:93,28:88,29:69,30:60,31:34,32:30,33:73,34:54,35:45,36:83,37:182,38:88,39:75,40:85,41:54,42:53,43:89,44:59,45:37,46:35,47:38,48:29,49:18,50:45,51:60,52:49,53:62,54:55,55:78,56:96,57:29,58:22,59:24,60:13,61:14,62:11,63:11,64:18,65:12,66:12,67:30,68:52,69:52,70:44,71:28,72:28,73:20,74:56,75:40,76:31,77:50,78:40,79:46,80:42,81:29,82:19,83:36,84:45,85:22,86:17,87:19,88:26,89:30,90:20,91:15,92:21,93:11,94:8,95:8,96:19,97:5,98:8,99:8,100:11,101:11,102:8,103:3,104:9,105:5,106:4,107:7,108:3,109:6,110:3,111:5,112:4,113:5,114:6};
  const maxAya = surahLengths[_socialMainSura] || _socialMainAya;
  if (newAya < 1 || newAya > maxAya) return;
  openSocialCardMain(_socialMainSura, newAya);
}
// Update nav buttons visibility based on position in list
function updateSocialCardNavButtons() {
  const prevBtn = document.getElementById('scm-nav-prev');
  const nextBtn = document.getElementById('scm-nav-next');
  if (!prevBtn || !nextBtn || !_socialMainVerseList) return;
  
  prevBtn.style.opacity = _socialMainVerseListIdx > 0 ? '1' : '0.3';
  prevBtn.style.pointerEvents = _socialMainVerseListIdx > 0 ? 'auto' : 'none';
  nextBtn.style.opacity = _socialMainVerseListIdx < _socialMainVerseList.length - 1 ? '1' : '0.3';
  nextBtn.style.pointerEvents = _socialMainVerseListIdx < _socialMainVerseList.length - 1 ? 'auto' : 'none';
}
function closeSocialCardMain(){ document.getElementById('socialOverlayMain').style.display = 'none'; }

function setSocialFormatMainUI(fmt){
  ['tiktok','square','story','wide'].forEach(f => {
    const btn = document.getElementById('scm-fmt-' + f);
    btn.style.background = f === fmt ? '#846e32' : '#fff';
    btn.style.color = f === fmt ? '#fff' : '#1a1a1a';
  });
}
function setSocialStyleMain(style){
  if (!SOCIAL_STYLES_MAIN[style]) return;
  _socialMainStyle = style;
  Object.keys(SOCIAL_STYLES_MAIN).forEach(key => {
    const button = document.getElementById('scm-style-' + key);
    if (button) button.style.boxShadow = key === style ? '0 0 0 2px #846e32 inset' : 'none';
  });
  try { drawSocialCardMain(); } catch(e) { console.error('drawSocialCardMain failed:', e); }
}

function drawSocialMotifMain(ctx, W, H, theme){
  const step = Math.max(75, Math.round(W * 0.12));
  ctx.save();
  ctx.strokeStyle = theme.motif;
  ctx.lineWidth = Math.max(1, W * 0.0015);
  for (let x = step / 2; x < W; x += step) {
    for (let y = step / 2; y < H; y += step) {
      ctx.beginPath();
      for (let i = 0; i < 8; i++) {
        const a = -Math.PI / 2 + i * Math.PI / 4;
        const r = step * (i % 2 ? 0.24 : 0.42);
        const px = x + Math.cos(a) * r, py = y + Math.sin(a) * r;
        if (!i) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.closePath(); ctx.stroke();
    }
  }
  if (H > W) {
    ctx.beginPath();
    ctx.arc(W / 2, H * 0.38, W * 0.31, Math.PI, 0);
    ctx.lineTo(W * 0.81, H * 0.72); ctx.lineTo(W * 0.19, H * 0.72); ctx.closePath();
    ctx.strokeStyle = theme.motif; ctx.lineWidth = Math.max(2, W * 0.003); ctx.stroke();
  }
  ctx.restore();
}

function setSocialFormatMain(fmt){
  _socialMainFormat = fmt;
  setSocialFormatMainUI(fmt);
  try { drawSocialCardMain(); } catch(e) { console.error('drawSocialCardMain failed:', e); }
}

function drawSocialCardMain(){
  if (!_socialMainVerse) return;
  const fmt = SOCIAL_FORMATS_MAIN[_socialMainFormat];
  const canvas = document.getElementById('socialCanvasMain');
  canvas.width = fmt.w; canvas.height = fmt.h;
  const ctx = canvas.getContext('2d');
  const W = fmt.w, H = fmt.h;
  const pad = W * 0.085;
  const contentWidth = W - pad * 2;
  const theme = SOCIAL_STYLES_MAIN[_socialMainStyle] || SOCIAL_STYLES_MAIN.midnight;

  const bg = ctx.createLinearGradient(0, 0, W, H);
  bg.addColorStop(0, theme.c); bg.addColorStop(0.5, theme.b); bg.addColorStop(1, theme.a);
  ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);

  const glow = ctx.createRadialGradient(W/2, H*0.44, 0, W/2, H*0.44, Math.max(W, H) * 0.62);
  glow.addColorStop(0, theme.glow);
  glow.addColorStop(0.45, theme.motif);
  glow.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = glow; ctx.fillRect(0, 0, W, H);

  const vig = ctx.createRadialGradient(W/2, H/2, Math.min(W, H) * 0.28, W/2, H/2, Math.max(W, H) * 0.78);
  vig.addColorStop(0, 'rgba(4,12,28,0)'); vig.addColorStop(1, 'rgba(4,12,28,0.62)');
  ctx.fillStyle = vig; ctx.fillRect(0, 0, W, H);
  drawSocialMotifMain(ctx, W, H, theme);

  ctx.strokeStyle = theme.border; ctx.lineWidth = Math.max(2, W * 0.0045);
  ctx.strokeRect(pad*0.42, pad*0.42, W - pad*0.84, H - pad*0.84);
  ctx.strokeStyle = theme.motif; ctx.lineWidth = Math.max(1, W * 0.0016);
  ctx.strokeRect(pad*0.64, pad*0.64, W - pad*1.28, H - pad*1.28);

  ctx.textAlign = 'center';

  const activeLangs = Object.keys(ALL_LANGS).filter(k => _socialMainLangs && _socialMainLangs[k] && _socialMainVerse[SOCIAL_FIELD_MAP[k]]);
  const hasArabic = activeLangs.includes('arabic');
  const otherLangs = activeLangs.filter(k => k !== 'arabic');

  // TikTok overlays UI on the bottom (~35%) and top bar — keep the verse in the
  // upper safe zone so captions/buttons/live UI never cover it.
  /* Mobile platforms cover only the outer lower edge. Using 78% of the
     canvas keeps the copy readable instead of shrinking it into the top half. */
  const topLimit = _socialMainFormat === 'tiktok' ? H * 0.055 : pad * 1.15;
  const bottomLimit = _socialMainFormat === 'tiktok' ? H * 0.78 : H - pad * 1.55;
  const avail = bottomLimit - topLimit;

  // Measure the whole composition at a given scale. Type starts LARGE and
  // only shrinks if the content genuinely needs the room, so a short verse
  // fills the card instead of floating in empty space.
  function buildLayout(sc){
    const blocks = [];
    let total = 0;
    const titleSize = Math.round(W * 0.026 * sc);
    const titleGap = W * 0.038 * sc;
    blocks.push({ type:'title', size:titleSize, gapAfter:titleGap });
    total += titleSize + titleGap;

    if (hasArabic) {
      const aSize = Math.round(W * 0.100 * sc);
      ctx.direction = 'rtl';
      ctx.font = `${aSize}px "Times New Roman", serif`;
      const lines = wrapCanvasTextMain(ctx, _socialMainVerse.arabic, contentWidth);
      ctx.direction = 'ltr';
      const lh = aSize * 1.52;
      const gapAfter = otherLangs.length ? W * 0.055 * sc : 0;
      blocks.push({ type:'arabic', size:aSize, lines, lh, gapAfter });
      total += lines.length * lh + gapAfter;
    }

    otherLangs.forEach((k, i) => {
      const fSize = Math.round(W * 0.052 * sc);
      const labelSize = Math.round(W * 0.020 * sc);
      ctx.direction = (k === 'urdu') ? 'rtl' : 'ltr';
      ctx.font = `${k === 'english' ? 'italic ' : ''}${fSize}px Georgia, serif`;
      const lines = wrapCanvasTextMain(ctx, _socialMainVerse[SOCIAL_FIELD_MAP[k]], contentWidth * 0.94);
      ctx.direction = 'ltr';
      const lh = fSize * 1.44;
      const gapAfter = (i === otherLangs.length - 1) ? 0 : W * 0.042 * sc;
      blocks.push({ type:'lang', key:k, size:fSize, labelSize, lines, lh, gapAfter });
      total += labelSize * 2.3 + lines.length * lh + gapAfter;
    });

    return { blocks, total };
  }

  // Find the LARGEST scale that still fits, rather than only shrinking from
  // 1.0 -- otherwise a short verse on a tall canvas (Story) leaves the type
  // marooned in the middle. Descending search: first fit wins.
  let scale = 1.75, layout = buildLayout(scale);
  while (layout.total > avail * 0.94 && scale > 0.30) { scale -= 0.03; layout = buildLayout(scale); }

  // Vertically centre the finished block: no more dead space at the bottom.
  let cursor = topLimit + Math.max(0, (avail - layout.total) / 2);

  layout.blocks.forEach(b => {
    if (b.type === 'title') {
      ctx.fillStyle = theme.primary;
      ctx.font = `700 ${b.size}px Georgia, serif`;
      ctx.letterSpacing = `${Math.round(W*0.004)}px`;
      ctx.fillText(`CHAPTER ${_socialMainSura} • VERSE ${_socialMainAya}`, W/2, cursor + b.size);
      ctx.letterSpacing = '0px';
      // thin gold rule under the reference
      const ruleY = cursor + b.size + b.gapAfter * 0.45;
      const ruleW = Math.min(contentWidth * 0.34, W * 0.30);
      const rg = ctx.createLinearGradient(W/2 - ruleW/2, 0, W/2 + ruleW/2, 0);
      rg.addColorStop(0, 'rgba(255,214,64,0)');
      rg.addColorStop(0.5, theme.border);
      rg.addColorStop(1, 'rgba(255,214,64,0)');
      ctx.fillStyle = rg;
      ctx.fillRect(W/2 - ruleW/2, ruleY, ruleW, Math.max(1, W*0.0018));
      cursor += b.size + b.gapAfter;

    } else if (b.type === 'arabic') {
      ctx.direction = 'rtl';
      ctx.font = `${b.size}px "Times New Roman", serif`;
      ctx.fillStyle = theme.primary;
      ctx.shadowColor = theme.glow;
      ctx.shadowBlur = W * 0.022;
      b.lines.forEach(line => { ctx.fillText(line, W/2, cursor + b.size * 0.92); cursor += b.lh; });
      ctx.shadowBlur = 0; ctx.shadowColor = 'transparent';
      ctx.direction = 'ltr';
      cursor += b.gapAfter;

    } else {
      ctx.fillStyle = theme.primary;
      ctx.font = `700 ${b.labelSize}px Georgia, serif`;
      ctx.letterSpacing = `${Math.round(W*0.0045)}px`;
      ctx.fillText(ALL_LANGS[b.key].label.toUpperCase(), W/2, cursor + b.labelSize);
      ctx.letterSpacing = '0px';
      cursor += b.labelSize * 2.3;

      ctx.direction = (b.key === 'urdu') ? 'rtl' : 'ltr';
      ctx.font = `${b.key === 'english' ? 'italic ' : ''}${b.size}px Georgia, serif`;
      ctx.fillStyle = theme.text;
      b.lines.forEach(line => { ctx.fillText(line, W/2, cursor + b.size * 0.9); cursor += b.lh; });
      ctx.direction = 'ltr';
      cursor += b.gapAfter;
    }
  });

  ctx.font = `700 ${Math.round(W * 0.021)}px Georgia, serif`;
  ctx.fillStyle = theme.primary;
  ctx.letterSpacing = `${Math.round(W*0.005)}px`;
  ctx.fillText('quranhikma.com', W/2, _socialMainFormat === 'tiktok' ? H * 0.85 : H - pad * 0.72);
  ctx.letterSpacing = '0px';
}

function socialAvailableLangsMain(){
  // Only languages that genuinely have text for THIS verse are offered --
  // never show a toggle that would produce an empty section.
  return Object.keys(ALL_LANGS).filter(k => {
    const v = _socialMainVerse && _socialMainVerse[SOCIAL_FIELD_MAP[k]];
    return typeof v === 'string' && v.trim();
  });
}

function renderSocialLangChipsMain(){
  const wrap = document.getElementById('scm-langs-wrap');
  const box = document.getElementById('scm-langs');
  if (!wrap || !box) return;
  const avail = socialAvailableLangsMain();
  if (!avail.length) { wrap.style.display = 'none'; return; }
  wrap.style.display = 'block';
  box.innerHTML = avail.map(k => {
    const on = !!(_socialMainLangs && _socialMainLangs[k]);
    return '<button onclick="toggleSocialLangMain(\'' + k + '\')"'
      + ' aria-pressed="' + (on ? 'true' : 'false') + '"'
      + ' style="padding:5px 11px;border-radius:20px;cursor:pointer;font-size:12px;font-weight:700;'
      + 'border:1.5px solid ' + (on ? '#846e32' : '#D4C9A8') + ';'
      + 'background:' + (on ? '#846e32' : '#fff') + ';'
      + 'color:' + (on ? '#fff' : '#5f6f81') + ';">'
      + escapeHtml(ALL_LANGS[k].label) + '</button>';
  }).join('');
}

function toggleSocialLangMain(k){
  if (!_socialMainLangs) return;
  const note = document.getElementById('scm-langs-note');
  const selected = socialAvailableLangsMain().filter(x => _socialMainLangs[x]);
  // Turning off the last remaining language would render a card with no
  // verse text on it, so block that and say why instead of failing quietly.
  if (_socialMainLangs[k] && selected.length <= 1) {
    if (note) { note.style.display = 'block'; setTimeout(() => { note.style.display = 'none'; }, 2200); }
    return;
  }
  if (note) note.style.display = 'none';
  _socialMainLangs[k] = !_socialMainLangs[k];
  renderSocialLangChipsMain();
  try { drawSocialCardMain(); } catch(e) { console.error('drawSocialCardMain failed:', e); }
}

function resetSocialLangsMain(){
  const avail = socialAvailableLangsMain();
  if (!avail.length) return;
  _socialMainLangs = {};
  // Reset returns to the page's current language choices, falling back to
  // Arabic + English if that would leave the card empty.
  avail.forEach(k => { _socialMainLangs[k] = !!langState[k]; });
  if (!avail.some(k => _socialMainLangs[k])) {
    avail.forEach(k => { if (k === 'arabic' || k === 'english') _socialMainLangs[k] = true; });
    if (!avail.some(k => _socialMainLangs[k])) _socialMainLangs[avail[0]] = true;
  }
  const note = document.getElementById('scm-langs-note');
  if (note) note.style.display = 'none';
  renderSocialLangChipsMain();
  try { drawSocialCardMain(); } catch(e) { console.error('drawSocialCardMain failed:', e); }
}

function downloadSocialCardMain(){
  const canvas = document.getElementById('socialCanvasMain');
  const link = document.createElement('a');
  link.download = `quran-${_socialMainSura}-${_socialMainAya}-${_socialMainFormat}.png`;
  link.href = canvas.toDataURL('image/png');
  link.click();
}

// ─── Note rich-text helpers ──────────────────────────────────────
// execCommand is deprecated but still works in every current browser.
// It's the simplest way to add bold/italic/underline/highlight/color
// without pulling in a heavy editor library.
function noteCmd(command) {
  const editor = document.getElementById('noteText');
  if (!editor) return;
  editor.focus();
  document.execCommand(command, false, null);
}
function noteHighlight(color) {
  const editor = document.getElementById('noteText');
  if (!editor) return;
  editor.focus();
  // styleWithCSS makes execCommand emit <span style="..."> instead of legacy <font>
  try { document.execCommand('styleWithCSS', false, true); } catch(e) {}
  document.execCommand('hiliteColor', false, color);
}
function noteColor(color) {
  const editor = document.getElementById('noteText');
  if (!editor) return;
  editor.focus();
  try { document.execCommand('styleWithCSS', false, true); } catch(e) {}
  document.execCommand('foreColor', false, color);
}

// ─── Share note (works with any verse + note) ────────────────────
async function shareNote() {
  const editor = document.getElementById('noteText');
  if (!editor) return;
  const noteText = editor.innerText.trim();
  const sura = currentNoteSura;
  const aya = currentNoteAya;
  // Pull verse text from the open verse card if available
  let verseArabic = '', verseEnglish = '';
  const card = document.getElementById('vc-' + aya);
  if (card) {
    verseArabic = card.querySelector('.verse-arabic')?.innerText?.trim() || '';
    verseEnglish = card.querySelector('.verse-english')?.innerText?.trim() || '';
  }
  // Build the share text
  const lines = [];
  lines.push(`Quran ${sura}:${aya}`);
  if (verseArabic) lines.push('', verseArabic);
  if (verseEnglish) lines.push('', verseEnglish);
  if (noteText) {
    lines.push('', '— My note —', noteText);
  }
  lines.push('', `https://qurangeez-quran-scholar-api.hf.space/`);
  const shareText = lines.join('\n');
  const shareData = {
    title: `Quran ${sura}:${aya}`,
    text: shareText
  };
  // Try the native share sheet first (phones)
  if (navigator.share) {
    try {
      await navigator.share(shareData);
      return;
    } catch(err) {
      // User cancelled or share failed — fall through to clipboard
      if (err && err.name === 'AbortError') return;
    }
  }
  // Fallback: copy to clipboard (desktop, or when share unavailable)
  if (navigator.clipboard && navigator.clipboard.writeText) {
    try {
      await navigator.clipboard.writeText(shareText);
      alert('Note copied to clipboard. Paste it into any email or message.');
      return;
    } catch(err) {}
  }
  // Last fallback: open mail client
  const subject = encodeURIComponent(`Quran ${sura}:${aya}`);
  const body = encodeURIComponent(shareText);
  window.location.href = `mailto:?subject=${subject}&body=${body}`;
}

// ─── Per-verse copy & share ────────────────────────────────────────
// Reads only the language lines that are currently visible (lang-* classes
// honor the user's toggle state), so what gets copied = what's on screen.
// Copy Arabic independently of its interactive display. This preserves the source
// Qur'an codepoints, vowels, and waqf marks while removing layout-only line breaks.
function qhNormalizeArabicPaste(value) {
  return String(value || '').replace(/\s+/g, ' ').trim();
}
function qhPlainArabicFromVerse(el) {
  if (!el) return '';
  if (el.dataset && el.dataset.rawArabic) {
    return qhNormalizeArabicPaste(el.dataset.rawArabic);
  }
  const clone = el.cloneNode(true);
  clone.querySelectorAll(
    '.wbw-translit,.wbw-english,.qh-harakat-guide,.qh-vowel-overlay,' +
    '.qh-mobile-word-speaker,.qh-mobile-word-dictionary,.qh-word-actions-popover'
  ).forEach(node => node.remove());
  clone.querySelectorAll('.wbw-word,.qh-tappable-word,.wbw-pause-mark').forEach(node => {
    const ar = node.querySelector('.wbw-arabic');
    const text = ar ? ar.textContent : node.textContent;
    node.replaceWith(document.createTextNode(' ' + text + ' '));
  });
  return qhNormalizeArabicPaste(clone.textContent);
}
// Used by the selection toolbar AND native Ctrl+C / Copy from mobile browsers.
// Only adapt a selection that is entirely inside one Arabic verse; other languages
// and mixed-language research selections keep their normal browser behavior.
function qhCleanArabicSelectionText(range) {
  if (!range) return null;
  const start = range.startContainer.nodeType === 1 ? range.startContainer : range.startContainer.parentElement;
  const end = range.endContainer.nodeType === 1 ? range.endContainer : range.endContainer.parentElement;
  const arabic = start && start.closest && start.closest('.verse-arabic.lang-arabic');
  if (!arabic || !end || !arabic.contains(end)) return null;
  const fragment = range.cloneContents();
  fragment.querySelectorAll(
    '.wbw-translit,.wbw-english,.qh-harakat-guide,.qh-vowel-overlay,' +
    '.qh-mobile-word-speaker,.qh-mobile-word-dictionary,.qh-word-actions-popover'
  ).forEach(node => node.remove());
  fragment.querySelectorAll('.wbw-word,.qh-tappable-word,.wbw-pause-mark').forEach(node => {
    const ar = node.querySelector('.wbw-arabic');
    const word = ar ? ar.textContent : node.textContent;
    node.replaceWith(document.createTextNode(' ' + word + ' '));
  });
  const clean = qhNormalizeArabicPaste(fragment.textContent);
  return clean || null;
}
document.addEventListener('copy', function(event) {
  const selection = window.getSelection && window.getSelection();
  if (!selection || selection.isCollapsed || !selection.rangeCount || !event.clipboardData) return;
  const clean = qhCleanArabicSelectionText(selection.getRangeAt(0));
  if (clean === null) return;
  event.clipboardData.setData('text/plain', clean);
  event.preventDefault();
});

function buildVerseShareText(ayaNum, suraId, cardEl) {
  // If a specific card element is provided, use it (for search-result cards
  // which don't have the standard vc-{n} ID). Otherwise fall back to the
  // main verse view by ID.
  let card = cardEl || document.getElementById('vc-' + ayaNum);
  if (!card) return { title: '', text: '' };
  // Most cards have a .verse-body; result cards don't. Scan the card itself
  // if there's no .verse-body inside.
  const body = card.querySelector('.verse-body') || card;
  if (!body) return { title: '', text: '' };
  // Only collect language lines that are not display:none
  const labels = {
    'lang-arabic': 'Arabic',
    'lang-translit': 'Transliteration',
    'lang-english': 'English',
    'lang-tigrinya': 'Tigrinya',
    'lang-amharic': 'Amharic',
    'lang-oromo': 'Oromo',
    'lang-somali': 'Somali'
  };
  const lines = [`Quran ${suraId}:${ayaNum}`, ''];
  for (const cls of Object.keys(labels)) {
    const el = body.querySelector('.' + cls);
    if (!el) continue;
    if (el.offsetParent === null) continue; // hidden via display:none
    // Arabic must paste as a normal continuous verse even in word-by-word
    // study mode, where innerText includes card breaks and transliterations.
    const text = cls === 'lang-arabic'
      ? qhPlainArabicFromVerse(el)
      : (el.innerText || '').trim();
    if (!text) continue;
    lines.push(`[${labels[cls]}]`);
    lines.push(text);
    lines.push('');
  }
  lines.push(`https://qurangeez-quran-scholar-api.hf.space/`);
  return {
    title: `Quran ${suraId}:${ayaNum}`,
    text: lines.join('\n').replace(/\n{3,}/g, '\n\n')
  };
}

async function copyVerse(ayaNum, suraId, evt) {
  const cardEl = evt && evt.currentTarget ? evt.currentTarget.closest('[data-result-card], .verse-card') : null;
  const { text } = buildVerseShareText(ayaNum, suraId, cardEl);
  if (!text) return;
  const btn = document.getElementById('copy-' + ayaNum);
  const original = btn ? btn.textContent : '';
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(text);
    } else {
      // Fallback for older browsers — temp textarea + execCommand
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      document.body.removeChild(ta);
    }
    if (btn) {
      btn.textContent = '✓';
      setTimeout(() => { btn.textContent = original || '📋'; }, 1200);
    }
  } catch(err) {
    alert('Could not copy: ' + err.message);
  }
}

async function shareVerse(ayaNum, suraId) {
  const data = buildVerseShareText(ayaNum, suraId);
  if (!data.text) return;
  if (navigator.share) {
    try {
      await navigator.share({ title: data.title, text: data.text });
      return;
    } catch(err) {
      if (err && err.name === 'AbortError') return;
    }
  }
  // No native share — fall back to copy
  if (navigator.clipboard && navigator.clipboard.writeText) {
    try {
      await navigator.clipboard.writeText(data.text);
      alert('Verse copied to clipboard. Paste it into any app.');
      return;
    } catch(err) {}
  }
  // Last fallback: mailto
  const subject = encodeURIComponent(data.title);
  const body = encodeURIComponent(data.text);
  window.location.href = `mailto:?subject=${subject}&body=${body}`;
}

// ─── Floating selection toolbar ──────────────────────────────
// When the user selects text inside a verse / search result / concordance,
// a small floating bar appears with Copy and Share buttons.
// Tapping outside the selection (or clearing) hides it.
let _selectionBarEl = null;
function ensureSelectionBar() {
  if (_selectionBarEl) return _selectionBarEl;
  const bar = document.createElement('div');
  bar.id = 'selectionBar';
  bar.style.cssText = 'position:fixed;display:none;z-index:1500;background:#fff;border:2px solid #886a1f;border-radius:24px;box-shadow:0 4px 16px rgba(0,0,0,0.2);padding:4px;gap:4px;align-items:center;';
  bar.innerHTML = `
    <button id="sel-copy-btn" type="button" style="display:flex;align-items:center;gap:4px;padding:6px 12px;background:#FDF5DE;color:#7d5f14;border:none;border-radius:18px;font-size:13px;font-weight:700;cursor:pointer;">📋 Copy</button>
    <button id="sel-share-btn" type="button" style="display:flex;align-items:center;gap:4px;padding:6px 12px;background:#fff;color:#1A6FA8;border:1px solid #1A6FA8;border-radius:18px;font-size:13px;font-weight:700;cursor:pointer;">📤 Share</button>
  `;
  // Use mousedown/touchstart so the click happens before the selection is lost
  const handlerCopy = async (e) => {
    e.preventDefault();
    e.stopPropagation();
    await copySelection();
  };
  const handlerShare = async (e) => {
    e.preventDefault();
    e.stopPropagation();
    await shareSelection();
  };
  bar.querySelector('#sel-copy-btn').addEventListener('mousedown', handlerCopy);
  bar.querySelector('#sel-copy-btn').addEventListener('touchstart', handlerCopy, { passive: false });
  bar.querySelector('#sel-share-btn').addEventListener('mousedown', handlerShare);
  bar.querySelector('#sel-share-btn').addEventListener('touchstart', handlerShare, { passive: false });
  document.body.appendChild(bar);
  _selectionBarEl = bar;
  return bar;
}

function hideSelectionBar() {
  if (_selectionBarEl) _selectionBarEl.style.display = 'none';
}

function selectionInsideAllowedArea() {
  const sel = window.getSelection();
  if (!sel || sel.isCollapsed || !sel.rangeCount) return null;
  const range = sel.getRangeAt(0);
  const text = qhCleanArabicSelectionText(range) || sel.toString().trim();
  if (text.length < 2) return null;
  // Only show inside verse area, search results, or concordance
  let node = range.commonAncestorContainer;
  if (node.nodeType === 3) node = node.parentNode;
  const allowed = node.closest('#verseArea, #searchResults, #lexiconConcordance');
  if (!allowed) return null;
  return { range, text };
}

function showSelectionBar() {
  const data = selectionInsideAllowedArea();
  if (!data) { hideSelectionBar(); return; }
  const bar = ensureSelectionBar();
  bar.style.display = 'flex';
  // Position above the selection
  const rect = data.range.getBoundingClientRect();
  // Wait one tick so the bar is rendered with size
  requestAnimationFrame(() => {
    const barRect = bar.getBoundingClientRect();
    const margin = 8;
    let top = rect.top - barRect.height - margin;
    if (top < margin) top = rect.bottom + margin; // not enough room above → put below
    let left = rect.left + (rect.width / 2) - (barRect.width / 2);
    const maxLeft = window.innerWidth - barRect.width - margin;
    if (left < margin) left = margin;
    if (left > maxLeft) left = maxLeft;
    bar.style.top = top + 'px';
    bar.style.left = left + 'px';
  });
}

async function copySelection() {
  const data = selectionInsideAllowedArea();
  if (!data) return;
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(data.text);
    } else {
      const ta = document.createElement('textarea');
      ta.value = data.text;
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      document.body.removeChild(ta);
    }
    // Visual confirmation
    const btn = _selectionBarEl && _selectionBarEl.querySelector('#sel-copy-btn');
    if (btn) {
      const orig = btn.innerHTML;
      btn.innerHTML = '✓ Copied';
      setTimeout(() => { btn.innerHTML = orig; hideSelectionBar(); }, 900);
    } else {
      hideSelectionBar();
    }
  } catch(err) {
    alert('Could not copy: ' + err.message);
  }
}

async function shareSelection() {
  const data = selectionInsideAllowedArea();
  if (!data) return;
  // Try to also include the verse reference if the selection is inside a single verse-card
  let title = 'Quran';
  const range = data.range;
  let node = range.commonAncestorContainer;
  if (node.nodeType === 3) node = node.parentNode;
  const card = node.closest && node.closest('.verse-card');
  if (card && card.id && card.id.startsWith('vc-')) {
    title = `Quran verse ${card.id.replace('vc-', '')}`;
  }
  const shareData = { title, text: data.text };
  if (navigator.share) {
    try {
      await navigator.share(shareData);
      hideSelectionBar();
      return;
    } catch(err) {
      if (err && err.name === 'AbortError') return;
    }
  }
  // Fallback: copy to clipboard
  if (navigator.clipboard && navigator.clipboard.writeText) {
    try {
      await navigator.clipboard.writeText(data.text);
      alert('Copied to clipboard.');
      hideSelectionBar();
      return;
    } catch(err) {}
  }
  // Last fallback: mailto
  const subject = encodeURIComponent(title);
  const body = encodeURIComponent(data.text);
  window.location.href = `mailto:?subject=${subject}&body=${body}`;
}

// Hook: show/hide bar as the user changes selection
document.addEventListener('selectionchange', function() {
  // Small delay so finger-up on phone has time to finalize the selection
  clearTimeout(window._selBarTimer);
  window._selBarTimer = setTimeout(showSelectionBar, 200);
});
// Hide when user taps outside (but not on the bar itself)
document.addEventListener('mousedown', function(e) {
  if (_selectionBarEl && !_selectionBarEl.contains(e.target)) {
    // Don't hide immediately — let selectionchange decide
  }
});

function clearAllBookmarks() {
  if (!confirm('Clear all bookmarks and notes?')) return;
  Object.keys(localStorage).forEach(k => {
    if (k.startsWith('bm_') || k.startsWith('note_')) localStorage.removeItem(k);
  });
  renderSavedList();
}

function renderSavedList() {
  const list = document.getElementById('savedList');
  if (!list) return;
  const bookmarks = Object.keys(localStorage)
    .filter(k => k.startsWith('bm_'))
    .map(k => JSON.parse(localStorage.getItem(k)))
    .sort((a, b) => a.suraId - b.suraId || a.ayaNum - b.ayaNum);

  const savedTab = document.getElementById('tab-saved');
  if (savedTab) savedTab.textContent = bookmarks.length > 0 ? `Saved (${bookmarks.length})` : 'Saved';

  if (bookmarks.length === 0) {
    list.innerHTML = `<div style="color:#BBB;font-style:italic;font-size:12px;padding:20px;text-align:center">No saved verses yet.<br>Tap 🏷️ on any verse to bookmark it.</div>`;
    return;
  }
  list.innerHTML = bookmarks.map(b => {
    const note = localStorage.getItem(noteKey(b.suraId, b.ayaNum));
    const info = allSuras.find(s => (s.sura_id || s.id) === b.suraId) || {};
    const suraName = info.sura_name_english || `Sura ${b.suraId}`;
    return `<div style="padding:10px 14px;border-bottom:1px solid #F0EDE6;cursor:pointer;" onclick="navToVerse(${b.suraId},${b.ayaNum});switchSidebarTab('suras')">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <span style="font-size:12px;font-weight:700;color:#846e32">${b.suraId}:${b.ayaNum} — ${suraName}</span>
        <button onclick="event.stopPropagation();openNote(${b.ayaNum},${b.suraId})" style="background:none;border:none;font-size:14px;cursor:pointer;">📝</button>
      </div>
      <div style="font-size:12px;color:#555;margin-top:3px;line-height:1.5;">${b.english ? b.english.substring(0,80) + (b.english.length>80?'…':'') : ''}</div>
      ${note ? `<div style="font-size:11px;color:#8B7355;margin-top:4px;font-style:italic;background:#FDF8EE;padding:4px 8px;border-radius:6px;">📝 ${(() => { const tmp = document.createElement('div'); tmp.innerHTML = note; const plain = tmp.innerText.trim(); return escapeHtml(plain.substring(0,60)) + (plain.length>60?'…':''); })()}</div>` : ''}
    </div>`;
  }).join('');
}

function switchSidebarTab(tab) {
  ['suras','topics','lexicon','chrono','saved','variants','themes'].forEach(t => {
    const isCurrent = t === tab;
    const panel = document.getElementById('panel-' + t);
    if (panel) panel.style.display = isCurrent ? 'flex' : 'none';
    const btn = document.getElementById('tab-' + t);
    if (btn) {
      btn.style.background = isCurrent ? '#FDF8EE' : '#fff';
      btn.style.color = isCurrent ? '#846e32' : '#999';
      btn.style.borderBottom = isCurrent ? '2px solid #846e32' : '2px solid transparent';
    }
  });
  if (tab === 'topics') renderTopics(window.sortByControversy(allTopics));
  if (tab === 'lexicon') loadLexicon();
  if (tab === 'chrono') loadChrono();
  if (tab === 'saved') renderSavedList();
  if (tab === 'variants') loadVariantsPanel();
  if (tab === 'themes') loadThemesPanel();
}

let lexiconData = [];
let lexiconLoaded = false;

function buildFallbackLexicon() {
  return [
    { id: 1, word: 'الله', transliteration: 'Allah', root: '—', quranic_meaning: 'God; the proper divine name used throughout the Qur’an.', surah_number: 1, ayah_number: 1 },
    { id: 2, word: 'الرحمن', transliteration: 'ar-Rahman', root: 'ر ح م', quranic_meaning: 'The Entirely Merciful; emphasizes vast mercy.', surah_number: 1, ayah_number: 3 },
    { id: 3, word: 'الرحيم', transliteration: 'ar-Rahim', root: 'ر ح م', quranic_meaning: 'The Especially Merciful; emphasizes ongoing mercy.', surah_number: 1, ayah_number: 3 },
    { id: 4, word: 'دين', transliteration: 'din', root: 'د ي ن', quranic_meaning: 'Judgment, recompense, religion, way of accountability.', surah_number: 1, ayah_number: 4 },
    { id: 5, word: 'صراط', transliteration: 'sirat', root: 'ص ر ط', quranic_meaning: 'Path, road, the straight way.', surah_number: 1, ayah_number: 6 },
    { id: 6, word: 'هدى', transliteration: 'huda', root: 'ه د ي', quranic_meaning: 'Guidance, direction toward truth.', surah_number: 2, ayah_number: 2 },
    { id: 7, word: 'كتاب', transliteration: 'kitab', root: 'ك ت ب', quranic_meaning: 'Book, written revelation, decree.', surah_number: 2, ayah_number: 2 },
    { id: 8, word: 'آية', transliteration: 'ayah', root: 'أ ي ي', quranic_meaning: 'Sign, token, verse, evidence.', surah_number: 2, ayah_number: 248 }
  ];
}


async function loadLexicon() {
  // Don't preload — 82,627 words is too large to preload
  // Show a search prompt instead; search queries Supabase directly
  const list = document.getElementById('lexiconList');
  if (list) list.innerHTML = `
    <div style="padding:20px 16px;text-align:center;color:#8B7355;">
      <div style="font-family:'Amiri',serif;font-size:28px;margin-bottom:10px;">القرآن الكريم</div>
      <div style="font-size:13px;font-weight:700;color:#846e32;margin-bottom:6px;">82,627 word entries</div>
      <div style="font-size:12px;color:#595959;line-height:1.6;">Type or paste any Arabic word above to search the full lexicon. You can search by Arabic word, root, or English meaning.</div>
      <div style="margin-top:14px;display:flex;flex-wrap:wrap;gap:6px;justify-content:center;">
        <span onclick="searchLexicon('الله')" style="font-family:'Amiri',serif;font-size:16px;padding:4px 12px;border:1px solid #E8C97B;border-radius:16px;cursor:pointer;background:#FDF8EE;color:#846e32;">الله</span>
        <span onclick="searchLexicon('رحمن')" style="font-family:'Amiri',serif;font-size:16px;padding:4px 12px;border:1px solid #E8C97B;border-radius:16px;cursor:pointer;background:#FDF8EE;color:#846e32;">رحمن</span>
        <span onclick="searchLexicon('صلاة')" style="font-family:'Amiri',serif;font-size:16px;padding:4px 12px;border:1px solid #E8C97B;border-radius:16px;cursor:pointer;background:#FDF8EE;color:#846e32;">صلاة</span>
        <span onclick="searchLexicon('جنة')" style="font-family:'Amiri',serif;font-size:16px;padding:4px 12px;border:1px solid #E8C97B;border-radius:16px;cursor:pointer;background:#FDF8EE;color:#846e32;">جنة</span>
        <span onclick="searchLexicon('نور')" style="font-family:'Amiri',serif;font-size:16px;padding:4px 12px;border:1px solid #E8C97B;border-radius:16px;cursor:pointer;background:#FDF8EE;color:#846e32;">نور</span>
        <span onclick="searchLexicon('mercy')" style="font-size:13px;padding:4px 12px;border:1px solid #E8C97B;border-radius:16px;cursor:pointer;background:#FDF8EE;color:#846e32;">mercy</span>
        <span onclick="searchLexicon('prayer')" style="font-size:13px;padding:4px 12px;border:1px solid #E8C97B;border-radius:16px;cursor:pointer;background:#FDF8EE;color:#846e32;">prayer</span>
        <span onclick="searchLexicon('paradise')" style="font-size:13px;padding:4px 12px;border:1px solid #E8C97B;border-radius:16px;cursor:pointer;background:#FDF8EE;color:#846e32;">paradise</span>
      </div>
    </div>`;
  // Also update the search input placeholder
  const inp = document.getElementById('lexiconSearch');
  if (inp) inp.placeholder = 'Type Arabic word or English meaning...';
}

// Global store for lexicon words currently displayed
let _currentLexWords = [];

function renderLexicon(words) {
  const list = document.getElementById('lexiconList');
  if (!words.length) { list.innerHTML = '<div style="color:#BBB;padding:16px;font-size:13px;text-align:center">No words found.</div>'; return; }
  _currentLexWords = words;
  list.innerHTML = words.map((w, idx) => `
    <div style="border-bottom:1px solid #F0EDE5;cursor:pointer;background:#fff;" data-lex-idx="${idx}" onclick="onLexiconClick(this)">
      <div style="padding:10px 16px;display:flex;align-items:center;gap:10px;">
        <div style="font-family:'Amiri',serif;font-size:22px;color:#1a1a1a;direction:rtl;min-width:60px;text-align:right">${w.word||''}</div>
        <div style="flex:1;">
          <div style="font-size:12px;font-weight:700;color:#846e32">${w.transliteration||''}</div>
          <div style="font-size:11px;color:#8B7355;margin-top:1px">${w.root||''}</div>
          <div style="font-size:11px;color:#444;margin-top:1px;line-height:1.4">${w.quranic_meaning ? w.quranic_meaning.slice(0,60) + (w.quranic_meaning.length>60?'…':'') : ''}</div>
        </div>
        <div style="font-size:10px;color:#BBB;flex-shrink:0">${w.surah_number||''}:${w.ayah_number||''}</div>
      </div>
    </div>`).join('');
}

async function searchLexicon(q, closeBar) {
  if (closeBar && window.innerWidth <= 768) closeSidebar();
  const raw = (q || '').trim();
  if (!raw) {
    renderLexicon(lexiconData);
    const sp = document.getElementById('searchResultsPanel');
    if (sp) sp.style.display = 'none';
    const va = document.getElementById('verseArea');
    if (va) va.style.display = '';
    return;
  }

  // Show loading in lexicon list
  const list = document.getElementById('lexiconList');
  if (list) list.innerHTML = '<div class="loading"><span class="spinner"></span>Searching...</div>';

  // Always query Supabase directly — don't limit to preloaded 500
  const cols = 'id,sura_id,aya_number,word_position,arabic_word,original_meaning,root_word,modern_meaning,meaning_evolution,scholarly_explanation,lexicon_sources';
  let results = [];
  try {
    // Search arabic_word, root_word, and original_meaning in parallel
    const tasks = [
      sbSearch('word_analysis', cols, 'arabic_word', raw).catch(() => []),
      sbSearch('word_analysis', cols, 'root_word', raw).catch(() => []),
      sbSearch('word_analysis', cols, 'original_meaning', raw).catch(() => [])
    ];
    // Also try stripping diacritics for Arabic searches
    const stripped = raw.replace(/[ً-ٰٟۖ-ۭ]/g, '');
    if (stripped !== raw && stripped.length >= 2) {
      tasks.push(sbSearch('word_analysis', cols, 'arabic_word', stripped).catch(() => []));
    }
    const all = (await Promise.all(tasks)).flat();
    const seen = new Set();
    results = all.filter(r => {
      if (seen.has(r.id)) return false;
      seen.add(r.id); return true;
    }).map(r => ({
      id: r.id, word: r.arabic_word, transliteration: '',
      root: r.root_word || '', quranic_meaning: r.original_meaning || '',
      modern_meaning: r.modern_meaning || '',
      meaning_evolution: r.meaning_evolution || '',
      scholarly_explanation: r.scholarly_explanation || '',
      lexicon_sources: r.lexicon_sources || '',
      surah_number: r.sura_id, ayah_number: r.aya_number
    }));
  } catch {
    results = [];
  }

  // Fall back to local data if nothing found
  if (!results.length) {
    results = lexiconData.filter(w =>
      (w.word||'').includes(raw) || (w.quranic_meaning||'').toLowerCase().includes(raw.toLowerCase())
    );
  }

  renderLexicon(results);

  // Always run concordance — show matching verses in main panel, skip dictionary card
  clearTimeout(window._lexConcordanceTimer);
  window._lexConcordanceTimer = setTimeout(async () => {
    if (raw.length >= 2) {
      const panel = document.getElementById('searchResultsPanel');
      const resultsDiv = document.getElementById('searchResults');
      const countDiv = document.getElementById('searchCount');
      panel.style.display = 'flex';
      document.getElementById('verseArea').style.display = 'none';
      countDiv.textContent = 'Concordance: ' + raw;
      resultsDiv.innerHTML = '<div style="padding:20px;text-align:center;color:#BBB;font-style:italic"><span class="spinner"></span> Searching all verses...</div>';
      // Use a fake word object with the search term
      loadLexiconConcordance({ word: raw, id: null });
    }
  }, 350);
}

async function showLexiconConcordanceOnly(w) {
  showLexiconDetailByWord(w);
}

function onLexiconClick(el) {
  const idx = parseInt(el.getAttribute('data-lex-idx'));
  const w = _currentLexWords[idx];
  if (!w) return;
  showLexiconDetailByWord(w);
}

async function showLexiconDetailByWord(word) {
  // Close sidebar and properly show search results panel
  closeSidebar();
  const panel = document.getElementById('searchResultsPanel');
  const resultsDiv = document.getElementById('searchResults');
  const countDiv = document.getElementById('searchCount');
  const verseArea = document.getElementById('verseArea');
  // Hide verse area, show search panel
  if (verseArea) verseArea.style.display = 'none';
  if (panel) { panel.style.display = 'flex'; panel.style.flexDirection = 'column'; }
  // Show clear search button
  const clearBtn = document.getElementById('clearSearch');
  if (clearBtn) clearBtn.style.display = '';
  countDiv.textContent = `Lexicon: ${word.word||''}`;

  const dictHtml = renderLexiconDictionary(word);
  const dictId = word.id ? `lexiconDictionary-${word.id}` : 'lexiconDictionary-inline';

  // Stacked layout: word card on top, concordance below
  resultsDiv.innerHTML = `
    <div style="max-width:700px;margin:0 auto;">

      <!-- Word detail card -->
      <div style="background:#fff;border:2px solid #E8C97B;border-radius:12px;padding:16px;margin-bottom:20px;">
        <div style="text-align:center;padding-bottom:12px;border-bottom:1px solid #F0EDE5;margin-bottom:12px;">
          <div style="font-family:'Amiri',serif;font-size:42px;color:#1a1a1a;direction:rtl;line-height:1.5">${escapeHtml(word.word||'')}</div>
          ${word.transliteration ? `<div style="font-size:12px;color:#846e32;font-weight:700;margin-top:4px">${escapeHtml(word.transliteration)}</div>` : ''}
          <div style="font-size:11px;color:#8B7355;margin-top:4px">${word.surah_number||''}:${word.ayah_number||''}</div>
        </div>
        <div id="${dictId}">${dictHtml}</div>
      </div>

      <!-- Concordance below -->
      <div style="font-size:12px;color:#8B7355;font-weight:700;letter-spacing:0.5px;text-transform:uppercase;margin-bottom:10px;display:flex;align-items:center;gap:8px;">
        📖 Concordance — Every verse containing this word
        <span id="concordanceCount" style="font-size:11px;color:#846e32;font-weight:600;background:#FDF5DE;border:1px solid #E8C97B;border-radius:10px;padding:1px 8px;"></span>
      </div>
      <div id="lexiconConcordance">
        <div style="padding:20px;text-align:center;color:#BBB;font-style:italic"><span class="spinner"></span> Loading concordance...</div>
      </div>

    </div>`;

  // Load concordance immediately in parallel — don't wait
  loadLexiconConcordance(word);
}

async function showLexiconDetail(id) {
  const word = lexiconData.find(w => w.id === id);
  if (!word) return;
  showLexiconDetailByWord(word);
}

function renderLexiconDictionary(word) {
  const root = word.root || detectRoot(word.word || '');
  const sections = [];
  sections.push({
    label: 'Root',
    color: '#846e32',
    bg: '#FDF8EE',
    content: root ? escapeHtml(root) : 'Not detected',
    isAI: false
  });
  sections.push({
    label: 'Original Meaning (Quranic-era)',
    color: '#8B7355',
    bg: '#F8F5F0',
    content: word.quranic_meaning ? escapeHtml(word.quranic_meaning) : '<em style="color:#BBB">Not stored.</em>',
    isAI: false
  });
  if (word.modern_meaning) {
    sections.push({
      label: 'Modern Meaning',
      color: '#1A6FA8',
      bg: '#E8F4FD',
      content: escapeHtml(word.modern_meaning),
      isAI: false
    });
  } else {
    sections.push({
      label: 'Modern Meaning',
      color: '#1A6FA8',
      bg: '#E8F4FD',
      content: `<em style="color:#595959">Not yet stored.</em><br><button onclick="generateLexiconField(${word.id},'modern_meaning',this)" style="margin-top:8px;padding:6px 14px;background:#1A6FA8;color:#fff;border:none;border-radius:6px;font-size:12px;font-weight:700;cursor:pointer;">✨ Generate with AI</button>`,
      isAI: true
    });
  }
  if (word.meaning_evolution) {
    sections.push({
      label: 'How the Meaning Evolved',
      color: '#9B7EC9',
      bg: '#F8F0FF',
      content: escapeHtml(word.meaning_evolution),
      isAI: false
    });
  } else {
    sections.push({
      label: 'How the Meaning Evolved',
      color: '#9B7EC9',
      bg: '#F8F0FF',
      content: `<em style="color:#595959">Not yet stored.</em><br><button onclick="generateLexiconField(${word.id},'meaning_evolution',this)" style="margin-top:8px;padding:6px 14px;background:#9B7EC9;color:#fff;border:none;border-radius:6px;font-size:12px;font-weight:700;cursor:pointer;">✨ Generate with AI</button>`,
      isAI: true
    });
  }

  // Scholarly explanation — multi-paragraph analysis grounded in classical lexicographic tradition.
  // Saved alongside the lexicon_sources field that names the traditions referenced.
  if (word.scholarly_explanation) {
    sections.push({
      label: 'Scholarly Explanation',
      color: '#2E5D38',
      bg: '#EAF5EE',
      // Preserve paragraph breaks from the AI output — render as paragraphs, escape each.
      content: word.scholarly_explanation
        .split(/\n{2,}/)
        .map(p => `<p style="margin:0 0 10px 0">${escapeHtml(p.trim())}</p>`)
        .join(''),
      isAI: false
    });
    if (word.lexicon_sources) {
      sections.push({
        label: 'Lexicographic Tradition Referenced',
        color: '#7A6644',
        bg: '#F5F0E5',
        content: `<div style="font-style:italic;font-size:12px;line-height:1.6">${escapeHtml(word.lexicon_sources)}</div><div style="font-size:11px;color:#595959;margin-top:8px;line-height:1.5">Note: this names the classical lexicographic tradition the analysis draws on. Specific page citations are not provided because they cannot be verified from this interface — for citable scholarship, consult the named works directly.</div>`,
        isAI: false
      });
    }
  } else {
    sections.push({
      label: 'Scholarly Explanation',
      color: '#2E5D38',
      bg: '#EAF5EE',
      content: `<em style="color:#595959">Multi-paragraph scholarly analysis, drawing on the classical Arabic lexicographic tradition (Mufradāt, Lisān al-ʿArab, Tāj al-ʿArūs, etc.) and modern Arabic usage.</em><br><button onclick="generateScholarlyExplanation(${word.id},this)" style="margin-top:10px;padding:8px 16px;background:#2E5D38;color:#fff;border:none;border-radius:6px;font-size:12px;font-weight:700;cursor:pointer;">📚 Generate Scholarly Analysis</button>`,
      isAI: true
    });
  }

  return sections.map(s => `
    <div style="background:${s.bg};border-radius:8px;padding:12px;margin-bottom:8px;">
      <div style="font-size:10px;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:${s.color};margin-bottom:6px">${escapeHtml(s.label)}</div>
      <div style="font-size:13px;color:#333;line-height:1.7">${s.content}</div>
    </div>`).join('');
}

async function loadLexiconConcordance(word) {
  // Support being called from typed search (searchResults) or word click (lexiconConcordance)
  const box = document.getElementById('lexiconConcordance') || document.getElementById('searchResults');
  if (!box) return;
  const arabicWord = word.word || '';
  const englishHint = (word.quranic_meaning || '').split(/[,;.]/)[0].trim(); // first sense
  try {
    // Search by Arabic word in arabic / arabic_warsh / arabic_qalun, plus English hint in english/translations
    const cols = 'sura_id,aya_number,arabic,english,amharic,oromo,somali,aya_text';
    const tasks = [];
    if (arabicWord) tasks.push(sbSearch('ayas', cols, 'arabic', arabicWord));
    // Also search the raw typed word directly in English and Tigrinya
    const rawTerm = arabicWord || englishHint;
    if (rawTerm && rawTerm.length >= 2) {
      tasks.push(sbSearch('ayas', cols, 'english', rawTerm).catch(() => []));
      tasks.push(sbSearch('ayas', cols, 'aya_text', rawTerm).catch(() => []));
      tasks.push(sbSearch('ayas', cols, 'amharic', rawTerm).catch(() => []));
      tasks.push(sbSearch('ayas', cols, 'oromo', rawTerm).catch(() => []));
      tasks.push(sbSearch('ayas', cols, 'somali', rawTerm).catch(() => []));
    } else if (englishHint && englishHint.length >= 3) {
      tasks.push(sbSearch('ayas', cols, 'english', englishHint).catch(() => []));
    }
    const results = await Promise.all(tasks);
    const seen = new Set();
    const all = results.flat().filter(v => {
      const key = `${v.sura_id}:${v.aya_number}`;
      if (seen.has(key)) return false;
      seen.add(key); return true;
    }).sort(function(a,b){var sa=window.controversyScore(a),sb=window.controversyScore(b);if(sb!==sa)return sb-sa;return(a.sura_id||0)-(b.sura_id||0)||(a.aya_number||0)-(b.aya_number||0);});

    if (!all.length) {
      box.innerHTML = `<div style="padding:20px;text-align:center;color:#BBB;font-style:italic">No verses found for this word.</div>`;
      return;
    }

    const keywords = [arabicWord, englishHint].filter(k => k && k.length >= 2);
    function hl(text) {
      if (!text) return '';
      let out = text;
      keywords.forEach(kw => {
        if (!kw) return;
        const escaped = kw.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        out = out.replace(new RegExp(`(${escaped})`, 'gi'),
          '<mark style="background:#FFE066;color:#1a1a1a;border-radius:3px;padding:0 2px;font-weight:700;">$1</mark>');
      });
      return out;
    }

    const countEl = document.getElementById('concordanceCount');
    if (countEl) countEl.textContent = all.length + ' verse' + (all.length===1?'':'s');
    const headerCount = '';

    box.innerHTML = headerCount + all.map(v => {
      const suraInfo = allSuras.find(s => (s.sura_id||s.id) === v.sura_id);
      const translit = transliterateArabic(v.arabic || '');
      return `
      <div style="background:#fff;border:1px solid #E8E4DC;border-radius:10px;margin-bottom:10px;overflow:hidden;cursor:pointer;" onclick="gotoResult(${v.sura_id},${v.aya_number},event)">
        <div style="background:#FDF8EE;border-bottom:1px solid #E8C97B;padding:8px 14px;display:flex;align-items:center;gap:8px;">
          <div style="width:24px;height:24px;border-radius:50%;background:#846e32;color:#fff;display:flex;align-items:center;justify-content:center;font-size:10px;font-weight:700;flex-shrink:0">${v.sura_id}</div>
          <div style="flex:1;min-width:0;">
            <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
              <span style="font-family:'Amiri',serif;font-size:15px;color:#1a1a1a;font-weight:700">${ARABIC_NAMES[v.sura_id]||''}</span>
              <span style="font-size:12px;color:#7d5f14;font-weight:700">${suraInfo?.sura_name_english || suraInfo?.sura_name_translated || ''}</span>
            </div>
            <div style="font-size:11px;color:#8B7355;margin-top:1px">Surah ${v.sura_id}, Verse ${v.aya_number}</div>
          </div>
          <div style="font-size:12px;font-weight:700;color:#fff;background:#7d5f14;border-radius:10px;padding:2px 8px;flex-shrink:0">${v.sura_id}:${v.aya_number}</div>
          <div style="font-size:10px;color:#595959;flex-shrink:0">↗</div>
        </div>
        <div style="padding:12px 14px;">
          ${v.arabic ? `<div class="lang-arabic" style="font-family:'Amiri',serif;font-size:20px;direction:rtl;text-align:right;line-height:1.8;margin-bottom:6px;${!langState.arabic?'display:none;':''}">${hl(v.arabic)}</div>` : ''}
          ${translit ? `<div class="lang-translit" style="font-size:13px;color:#555;line-height:1.6;font-style:italic;margin-bottom:4px;letter-spacing:0.3px;${!langState.translit?'display:none;':''}">${hl(translit)}</div>` : ''}
          ${v.english ? `<div class="lang-english" style="font-size:13px;color:#444;line-height:1.6;font-style:italic;margin-bottom:4px;${!langState.english?'display:none;':''}">${hl(v.english)}</div>` : ''}
          ${(v.tigrinya||v.aya_text) ? `<div class="lang-tigrinya" style="font-size:12px;color:#1A1A1A;line-height:1.5;margin-bottom:3px;font-family:'Noto Sans Ethiopic',sans-serif;${!langState.tigrinya?'display:none;':''}">${hl(v.tigrinya||v.aya_text)}</div>` : ''}
          ${v.amharic ? `<div class="lang-amharic" style="font-size:12px;color:#6B8E6B;line-height:1.5;margin-bottom:3px;${!langState.amharic?'display:none;':''}">${hl(v.amharic)}</div>` : ''}
          ${v.oromo ? `<div class="lang-oromo" style="font-size:12px;color:#5B7355;line-height:1.5;margin-bottom:3px;${!langState.oromo?'display:none;':''}">${hl(v.oromo)}</div>` : ''}
          ${v.somali ? `<div class="lang-somali" style="font-size:12px;color:#355573;line-height:1.5;${!langState.somali?'display:none;':''}">${hl(v.somali)}</div>` : ''}
        </div>
      </div>`;
    }).join('');
  } catch(e) {
    box.innerHTML = `<div style="padding:20px;color:#C0392B;font-size:13px">Concordance error: ${escapeHtml(e.message)}</div>`;
  }
}

// ─── Generate missing lexicon fields with Claude API ────────────────────
async function generateLexiconField(wordId, field, btn) {
  const word = lexiconData.find(w => w.id === wordId);
  if (!word) return;
  const original = btn.innerHTML;
  btn.disabled = true;
  btn.innerHTML = '<span class="spinner"></span> Generating...';
  const prompt = field === 'modern_meaning'
    ? `In one or two concise sentences, explain how the Arabic word "${word.word}" (${word.transliteration || ''}) is used in MODERN Standard Arabic today. Focus only on present-day usage and meaning. Do not discuss the Quranic meaning. Plain text, no markdown.`
    : `In two or three concise sentences, explain how the meaning of the Arabic word "${word.word}" (${word.transliteration || ''}) has shifted from its Quranic-era meaning ("${word.quranic_meaning || 'unspecified'}") to its modern usage. Focus on the semantic evolution: what it meant then, what it means now, and what changed. Plain text, no markdown.`;
  try {
    const text = await streamClaudeAPI({
      model: 'claude-sonnet-4-6',
      max_tokens: 400,
      messages: [{ role: 'user', content: prompt }]
    });
    if (!text) throw new Error('Empty AI response');
    // Save back to Supabase so we don't regenerate
    const updateUrl = `${SUPABASE_URL}/rest/v1/word_analysis?id=eq.${wordId}`;
    await fetch(updateUrl, {
      method: 'PATCH',
      headers: { ...HEADERS, 'Content-Type': 'application/json', 'Prefer': 'return=minimal' },
      body: JSON.stringify({ [field]: text })
    });
    // Update in-memory copy
    word[field] = text;
    // Re-render the dictionary panel
    const dictBox = document.getElementById('lexiconDictionary-' + wordId);
    if (dictBox) dictBox.innerHTML = renderLexiconDictionary(word);
  } catch(e) {
    btn.disabled = false;
    btn.innerHTML = original;
    alert('Could not generate: ' + e.message);
  }
}

// Generate a multi-paragraph scholarly explanation rooted in the classical
// Arabic lexicographic tradition. We name the lexicons drawn upon but do
// NOT invent specific page citations.
async function generateScholarlyExplanation(wordId, btn) {
  const word = lexiconData.find(w => w.id === wordId);
  if (!word) return;
  const original = btn.innerHTML;
  btn.disabled = true;
  btn.innerHTML = '<span class="spinner"></span> Researching... (this may take 10-20 seconds)';

  const prompt = `You are an Arabic lexicographer providing a scholarly analysis of the Quranic word "${word.word}" (root: ${word.root || 'detect from the word'}). The word's classical Quranic meaning is recorded as: "${word.quranic_meaning || 'unspecified'}".

Provide a substantive multi-paragraph scholarly explanation (4-6 paragraphs) covering:

1. **Root analysis** — the three-letter root and its core semantic field across related words.
2. **Classical Quranic usage** — how the word functions in Quranic Arabic, with reference to how classical lexicographers (al-Khalil ibn Ahmad in Kitab al-ʿAyn, al-Raghib al-Isfahani in Mufradāt al-Qurʾān, Ibn Manzur in Lisān al-ʿArab, al-Zabidi in Tāj al-ʿArūs) treat it.
3. **Pre-Islamic / etymological background** — earlier Semitic cognates (Aramaic, Syriac, Hebrew, Ethiopic) where reasonably attested. If uncertain, say so.
4. **Semantic evolution** — how the range of meaning has shifted from 7th-century usage to Modern Standard Arabic, including any narrowing, broadening, or specialization that occurred.
5. **Modern usage** — how the word is used today in MSA and which classical senses remain dominant.

Important constraints:
- Do NOT invent specific page numbers, volume numbers, or precise quotations from these lexicons. Reference them by name only.
- If the etymology of a particular point is uncertain or contested, state that openly. Do not fabricate certainty.
- Write in clear, accessible English. Transliterate Arabic terms using standard scholarly conventions where helpful.
- Use double line breaks between paragraphs (\\n\\n).

Then on a separate line at the very end, prefix with "SOURCES:" and list the lexicographic works your analysis draws on, comma-separated. Example: "SOURCES: Mufradāt al-Qurʾān (al-Raghib al-Isfahani), Lisān al-ʿArab (Ibn Manzur), Tāj al-ʿArūs (al-Zabidi)".

Plain text, no markdown headers or asterisks.`;

  try {
    const text = await streamClaudeAPI({
      model: 'claude-sonnet-4-6',
      max_tokens: 2000,
      messages: [{ role: 'user', content: prompt }]
    });
    if (!text) throw new Error('Empty AI response');

    // Parse out the SOURCES: line at the bottom
    let scholarly = text.trim();
    let sources = '';
    const idx = scholarly.lastIndexOf('SOURCES:');
    if (idx >= 0) {
      sources = scholarly.slice(idx + 'SOURCES:'.length).trim();
      scholarly = scholarly.slice(0, idx).trim();
    }

    // Save both fields back to Supabase
    const updateUrl = `${SUPABASE_URL}/rest/v1/word_analysis?id=eq.${wordId}`;
    await fetch(updateUrl, {
      method: 'PATCH',
      headers: { ...HEADERS, 'Content-Type': 'application/json', 'Prefer': 'return=minimal' },
      body: JSON.stringify({
        scholarly_explanation: scholarly,
        lexicon_sources: sources
      })
    });

    // Update in-memory copy
    word.scholarly_explanation = scholarly;
    word.lexicon_sources = sources;

    // Re-render the dictionary panel
    const dictBox = document.getElementById('lexiconDictionary-' + wordId);
    if (dictBox) dictBox.innerHTML = renderLexiconDictionary(word);
  } catch(e) {
    btn.disabled = false;
    btn.innerHTML = original;
    alert('Could not generate scholarly explanation: ' + e.message);
  }
}

// Topic search now does double duty:
//   - empty input: show curated topic list (Aaron, Abraham, etc.)
//   - any text:    treat as concordance query, run a global word search
//                  across all 7 languages and show highlighted verses in main area.
let topicSearchTimer = null;
function filterTopics() {
  const raw = document.getElementById('topicSearch').value;
  const q = raw.trim();
  if (!q) {
    // Empty: hide concordance results, restore the curated list
    const sp = document.getElementById('searchResultsPanel');
    if (sp) sp.style.display = 'none';
    const va = document.getElementById('verseArea');
    if (va) va.style.display = '';
    renderTopics(window.sortByControversy(allTopics));
    return;
  }
  // Non-empty: filter the curated list as a hint AND launch concordance.
  const lc = q.toLowerCase();
  const filtered = allTopics.filter(t =>
    t.topic.toLowerCase().includes(lc) ||
    (t.ti && t.ti.includes(q)) ||
    (t.am && t.am.includes(q)) ||
    (t.ar && t.ar.includes(q))
  );
  renderTopics(window.sortByControversy(filtered));
  // Debounce concordance call so we don't hammer Supabase on every keystroke
  clearTimeout(topicSearchTimer);
  topicSearchTimer = setTimeout(() => {
    if (q.length >= 2) runWordSearch(q);
  }, 350);
}

function renderTopics(topics) {
  const list = document.getElementById('topicList');
  if (!topics.length) { list.innerHTML = '<div style="padding:20px;color:#BBB;font-style:italic;font-size:13px;text-align:center">No topics found.</div>'; return; }
  list.innerHTML = topics.map((t) => `
    <div style="border-bottom:1px solid #F0EDE5;">
      <div onclick="toggleTopic(${t._idx})" style="display:flex;align-items:center;padding:10px 16px;cursor:pointer;gap:8px;">
        <div style="flex:1;">
          <div style="font-size:13px;font-weight:700;color:#1a1a1a">${t.topic}</div>
          ${t.ti ? `<div style="font-size:11px;color:#8B7355;margin-top:1px">${t.ti}</div>` : ''}
          ${t.am ? `<div style="font-size:11px;color:#6B8E6B;margin-top:1px">${t.am}</div>` : ''}
          ${t.ar ? `<div style="font-size:13px;color:#846e32;margin-top:2px;font-family:'Amiri',serif;direction:rtl;text-align:right">${t.ar}</div>` : ''}
        </div>
        <div style="font-size:10px;color:#BBB">${t.refs.length} refs</div>
        <div id="topic-arrow-${t._idx}" style="font-size:10px;color:#846e32">▼</div>
      </div>
      <div id="topic-refs-${t._idx}" style="display:none;padding:0 16px 12px;">
        <div style="display:flex;flex-wrap:wrap;gap:5px;margin-bottom:10px;">
          ${t.refs.map(r => `<button onclick="jumpToRef(${r.s},${r.a})" style="padding:3px 8px;background:#FDF8EE;border:1px solid #E8C97B;border-radius:10px;font-size:11px;color:#846e32;cursor:pointer;font-weight:700;">${r.s}:${r.a}</button>`).join('')}
        </div>
        <button onclick="openCompare(${t._idx})" style="width:100%;padding:8px;background:#846e32;color:#fff;border:none;border-radius:8px;font-size:12px;font-weight:700;cursor:pointer;letter-spacing:0.5px;">⚖ Compare Story Across Suras</button>
      </div>
    </div>`).join('');
}

function toggleTopic(i) {
  const refs = document.getElementById('topic-refs-' + i);
  const arrow = document.getElementById('topic-arrow-' + i);
  const isOpen = refs.style.display === 'block';
  refs.style.display = isOpen ? 'none' : 'block';
  arrow.textContent = isOpen ? '▼' : '▲';
  if (!isOpen) loadTopicVerses(TOPIC_INDEX[i]);
}

async function loadTopicVerses(t) {
  const panel = document.getElementById('searchResultsPanel');
  const resultsDiv = document.getElementById('searchResults');
  const countDiv = document.getElementById('searchCount');
  panel.style.display = 'flex';
  document.getElementById('verseArea').style.display = 'none';

  const keyword = t.topic;
  countDiv.textContent = `${t.refs.length} verses for "${t.topic}" — ${t.ti || ''} — ${t.am || ''} — ${t.ar || ''}`;
  resultsDiv.innerHTML = '<div style="padding:30px;text-align:center;color:#BBB;font-style:italic"><span class="spinner"></span> Loading verses...</div>';

  try {
    // Group refs by sura for efficient fetching
    const bySura = {};
    t.refs.forEach(r => {
      if (!bySura[r.s]) bySura[r.s] = [];
      bySura[r.s].push(r.a);
    });

    const promises = Object.entries(bySura).map(([suraNum, ayas]) =>
      sbFetch('ayas', {
        select: 'sura_id,aya_number,arabic,arabic_transliteration,english,aya_text,tigrinya,tigrinya2,amharic,oromo,somali',
        sura_id: `eq.${suraNum}`,
        aya_number: `in.(${ayas.join(',')})`,
        order: 'aya_number'
      })
    );

    const results = await Promise.all(promises);
    const all = results.flat().sort(function(a,b){var sa=window.controversyScore(a),sb=window.controversyScore(b);if(sb!==sa)return sb-sa;return(a.sura_id||0)-(b.sura_id||0)||(a.aya_number||0)-(b.aya_number||0);});

    // Highlight keywords in all languages
    const keywords = [t.topic, t.ti, t.am, t.ar].filter(Boolean);

    function hlAll(text) {
      if (!text) return '';
      let result = text;
      keywords.forEach(kw => {
        if (!kw) return;
        const escaped = kw.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        result = result.replace(new RegExp(`(${escaped})`, 'gi'),
          '<mark style="background:#FFE066;color:#1a1a1a;border-radius:3px;padding:0 2px;font-weight:700;">$1</mark>');
      });
      return result;
    }

    resultsDiv.innerHTML = all.map(v => {
      const suraInfo = allSuras.find(s => (s.sura_id||s.id) === v.sura_id);
      const translit = v.arabic_transliteration || transliterateArabic(v.arabic || '');
      return `
      <div style="background:#fff;border:1px solid #E8E4DC;border-radius:10px;margin-bottom:10px;overflow:hidden;cursor:pointer;" onclick="gotoResult(${v.sura_id},${v.aya_number},event)">
        <div style="background:#FDF8EE;border-bottom:1px solid #E8C97B;padding:8px 14px;display:flex;align-items:center;gap:8px;">
          <div style="width:24px;height:24px;border-radius:50%;background:#846e32;color:#fff;display:flex;align-items:center;justify-content:center;font-size:10px;font-weight:700;flex-shrink:0">${v.sura_id}</div>
          <div style="flex:1;min-width:0;">
            <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
              <span style="font-family:'Amiri',serif;font-size:15px;color:#1a1a1a;font-weight:700">${ARABIC_NAMES[v.sura_id]||''}</span>
              <span style="font-size:12px;color:#7d5f14;font-weight:700">${suraInfo?.sura_name_english || suraInfo?.sura_name_translated || ''}</span>
            </div>
            <div style="font-size:11px;color:#8B7355;margin-top:1px">Surah ${v.sura_id}, Verse ${v.aya_number}</div>
          </div>
          <div style="font-size:12px;font-weight:700;color:#fff;background:#7d5f14;border-radius:10px;padding:2px 8px;flex-shrink:0">${v.sura_id}:${v.aya_number}</div>
          <div style="font-size:10px;color:#595959;flex-shrink:0">↗</div>
        </div>
        <div style="padding:12px 14px;">
          ${v.arabic ? `<div class="lang-arabic" style="font-family:'Amiri',serif;font-size:20px;direction:rtl;text-align:right;line-height:1.8;margin-bottom:6px;${!langState.arabic?'display:none;':''}">${hlAll(v.arabic)}</div>` : ''}
          ${translit ? `<div class="lang-translit" style="font-size:13px;color:#555;line-height:1.6;font-style:italic;margin-bottom:4px;letter-spacing:0.3px;${!langState.translit?'display:none;':''}">${hlAll(translit)}</div>` : ''}
          ${v.english ? `<div class="lang-english" style="font-size:13px;color:#444;line-height:1.6;font-style:italic;margin-bottom:4px;${!langState.english?'display:none;':''}">${hlAll(v.english)}</div>` : ''}
          ${(v.tigrinya||v.aya_text) ? `<div class="lang-tigrinya" style="font-size:12px;color:#1A1A1A;line-height:1.5;margin-bottom:3px;font-family:'Noto Sans Ethiopic',sans-serif;${!langState.tigrinya?'display:none;':''}">${hlAll(v.tigrinya||v.aya_text)}</div>` : ''}
          ${v.amharic ? `<div class="lang-amharic" style="font-size:12px;color:#6B8E6B;line-height:1.5;margin-bottom:3px;${!langState.amharic?'display:none;':''}">${hlAll(v.amharic)}</div>` : ''}
          ${v.oromo ? `<div class="lang-oromo" style="font-size:12px;color:#5B7355;line-height:1.5;margin-bottom:3px;${!langState.oromo?'display:none;':''}">${hlAll(v.oromo)}</div>` : ''}
          ${v.somali ? `<div class="lang-somali" style="font-size:12px;color:#355573;line-height:1.5;${!langState.somali?'display:none;':''}">${hlAll(v.somali)}</div>` : ''}
        </div>
      </div>`;
    }).join('');

  } catch(e) {
    resultsDiv.innerHTML = `<div style="color:#C0392B;padding:20px">Error: ${e.message}</div>`;
  }
}

async function analyzeTopicVerses() {
  const query = window._lastTopicQuery || '';
  const verses = window._lastTopicVerses || [];
  if (!verses.length) return;

  const panel = document.getElementById('topicAnalysisPanel');
  const content = document.getElementById('topicAnalysisContent');
  panel.style.display = 'flex';
  content.innerHTML = '<div style="text-align:center;padding:20px;color:#BBB;"><span class="spinner"></span> Claude is analyzing ' + verses.length + ' verses about "' + escapeHtml(query) + '"...</div>';
  panel.scrollIntoView({ behavior: 'smooth', block: 'start' });
  // Also reset the inner scroll position when a new analysis loads.
  content.scrollTop = 0;

  const verseBlock = verses.slice(0, 30).map((v, i) =>
    `VERSE ${i+1} — ${v.sura_id}:${v.aya_number}\nEnglish: ${(v.english || '').substring(0, 300)}`
  ).join('\n\n');

  const prompt = `You are a scholarly textual analyst examining how the Quran itself treats the topic: "${query}".

Here are ${Math.min(verses.length, 30)} verses from the Quran (out of ${verses.length} found):

${verseBlock}

Your task is HONEST INTRA-QURANIC ANALYSIS. The user is studying the Quran's own text on its own terms.

ABSOLUTE RULES:
1. DO NOT mention, compare, or contrast with the Bible, Torah, Gospels, Hebrew Scriptures, Old Testament, New Testament, or any non-Quranic religious text. This is a Quran-internal analysis only.
2. DO NOT use apologetic framing. Do not say things like "the Quran beautifully reconciles," "properly understood," "in its perfect wisdom," "as scholars elegantly explain." Be plain and neutral.
3. When the Quran says different things in different places about the same topic or story, NAME THE TENSION DIRECTLY. Cite both verses. Do not hide it.
4. Where classical scholars have offered a reconciliation, mention it briefly so the user can evaluate it — but do not present the reconciliation as the answer. Frame it as "Classical reconciliation: ..." and let the user decide.
5. If the verses are consistent and there are no real tensions, say so honestly. Do not invent contradictions where none exist.
6. Be specific. Use verse references (Surah:Aya). Avoid vague phrases like "some verses suggest."

Respond ONLY with valid JSON, no markdown, no preamble:

{
  "overview": "A neutral 2-3 sentence summary of what these verses collectively say about '${query}'. Plain, not laudatory.",
  "key_themes": ["specific theme 1", "specific theme 2", "specific theme 3"],
  "contradictions": [
    {
      "verse_a": "Surah:Aya",
      "verse_b": "Surah:Aya",
      "tension": "Plainly state what verse A says vs what verse B says. Quote or closely paraphrase both sides.",
      "reconciliation": "Briefly note the most common classical reconciliation (e.g., abrogation/naskh, contextual reading, different referents). Empty string if there is no widely accepted one."
    }
  ],
  "variations": [
    {
      "topic": "What aspect of the story/theme is told differently",
      "accounts": "Describe each variant with verse refs (e.g., 'In 7:11–18 the angels prostrate before Adam and Iblis refuses; in 15:28–35 the same scene is recounted with different dialogue; in 38:71–85 a third version adds...'). Name what changes between accounts.",
      "doctrinal_consequence": "What theological/doctrinal position different Muslim schools have built on which version (e.g., 'The 18:50 description of Iblis as one of the jinn vs the prostration command implying angelic status produced the classical debate over whether Iblis was an angel or jinn — Ashʿarī, Muʿtazilī, and Shia positions differ.'). Empty if not applicable."
    }
  ],
  "ambiguities": [
    "Specific term, claim, or implication left textually unresolved (e.g., 'The verses do not specify whether Adam was created in Paradise or on earth then placed in Paradise — 2:35 and 7:19 are silent on this.'). One bullet per ambiguity."
  ],
  "doctrinal_divergence": "How the same set of verses has been read to support different doctrinal positions within Islam (Sunni vs Shia, classical vs Salafi, rationalist vs traditionalist). Name the schools and what they conclude from the same text. 2-4 sentences. Empty string if not applicable to this topic.",
  "what_text_says": "What the verses textually and explicitly state, distinguishing this from common assumptions or interpretive additions.",
  "what_text_does_not_say": "What is commonly believed about this topic but is NOT actually stated in these verses. Be specific about gaps between text and tradition.",
  "hr_assessment": "Plainly assess how the verses treat dignity, equality, freedom, justice, treatment of women, non-Muslims, slaves, dissenters. Name both passages that affirm these values and passages in tension with modern human rights, without rhetorical softening.",
  "related_topics": ["other Quranic topics that intersect with this one"]
}

Length rule: every string value must be a single line — no literal newlines inside JSON strings. Use semicolons or periods to separate sub-points.`;

  try {
    const resp = await fetch('/.netlify/functions/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt, max_tokens: 4000 })
    });
    const data = await resp.json();
    if (data.error) {
      content.innerHTML = '<div style="color:#C0392B;padding:10px">API error: ' + escapeHtml(data.error.message || data.error) + '</div>';
      return;
    }
    let raw = (data.content?.[0]?.text || '').trim();
    let text = raw;
    text = text.replace(/^```(?:json)?\s*/i, '').replace(/```\s*$/i, '').trim();
    const firstBrace = text.indexOf('{');
    const lastBrace = text.lastIndexOf('}');
    if (firstBrace !== -1 && lastBrace > firstBrace) {
      text = text.slice(firstBrace, lastBrace + 1);
    }

    let analysis;
    try { analysis = JSON.parse(text); } catch (e) {
      console.warn('JSON parse failed. Raw response:', raw);
      analysis = null;
    }

    if (!analysis) {
      const wasTruncated = data.stop_reason === 'max_tokens';
      const hint = wasTruncated ? ' (response was cut off — try a narrower query)' : ' (open browser console to inspect raw response)';
      content.innerHTML = '<div style="color:#C0392B;padding:10px">Could not parse Claude response.' + hint + '</div>';
      return;
    }

    const contradictionsHtml = (analysis.contradictions || []).length
      ? (analysis.contradictions || []).map(c => `
            <div style="background:#FFF8F0;border-left:3px solid #E8A84C;padding:10px 12px;border-radius:0 8px 8px 0;margin-bottom:10px;">
              <div style="font-size:11px;font-weight:700;color:#7d5f14;margin-bottom:6px;letter-spacing:0.4px">${escapeHtml(c.verse_a || '')} &nbsp;⟷&nbsp; ${escapeHtml(c.verse_b || '')}</div>
              <div style="margin-bottom:6px">${escapeHtml(c.tension || '')}</div>
              ${c.reconciliation ? `<div style="font-size:11.5px;color:#7a6a3a;font-style:italic;border-top:1px dashed #E8C97B;padding-top:6px;margin-top:6px"><b>Classical reconciliation:</b> ${escapeHtml(c.reconciliation)}</div>` : ''}
            </div>`).join('')
      : `<div style="color:#595959;font-style:italic;padding:10px">No significant intra-Quranic contradictions surfaced in this verse set.</div>`;

    const variationsHtml = (analysis.variations || []).length
      ? (analysis.variations || []).map(v => `
            <div style="background:#F7F4FB;border-left:3px solid #9A7BC0;padding:10px 12px;border-radius:0 8px 8px 0;margin-bottom:10px;">
              <div style="font-weight:700;color:#6B4FA0;margin-bottom:4px">${escapeHtml(v.topic || '')}</div>
              <div style="margin-bottom:6px">${escapeHtml(v.accounts || '')}</div>
              ${v.doctrinal_consequence ? `<div style="font-size:11.5px;color:#5a4078;font-style:italic;border-top:1px dashed #C4B0E0;padding-top:6px;margin-top:6px"><b>Doctrinal consequence:</b> ${escapeHtml(v.doctrinal_consequence)}</div>` : ''}
            </div>`).join('')
      : `<div style="color:#595959;font-style:italic;padding:10px">No notable narrative variations in this verse set.</div>`;

    const ambiguitiesHtml = (analysis.ambiguities || []).length
      ? `<ul style="margin:0;padding-left:20px;line-height:1.7">${(analysis.ambiguities||[]).map(a=>`<li style="margin-bottom:6px">${escapeHtml(a)}</li>`).join('')}</ul>`
      : `<div style="color:#595959;font-style:italic;padding:10px">No notable ambiguities identified.</div>`;

    const themesHtml = (analysis.key_themes || []).length
      ? `<div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:6px">${(analysis.key_themes||[]).map(t=>`<span style="background:#FDF8EE;border:1px solid #E8C97B;border-radius:12px;padding:3px 10px;font-size:12px;color:#7d5f14;font-weight:600">${escapeHtml(t)}</span>`).join('')}</div>` : '';

    const relatedHtml = (analysis.related_topics || []).length
      ? `<div style="display:flex;flex-wrap:wrap;gap:6px">${(analysis.related_topics||[]).map(t=>`<button onclick="document.getElementById('topicSearch').value='${escapeHtml(t).replace(/'/g,'&#39;')}';filterTopics()" style="background:#F0F4FF;border:1px solid #C0C8E8;border-radius:12px;padding:4px 12px;font-size:12px;color:#5566AA;font-weight:600;cursor:pointer">${escapeHtml(t)}</button>`).join('')}</div>`
      : `<div style="color:#595959;font-style:italic;padding:10px">No related topics suggested.</div>`;

    const textVsTraditionHtml = `
      <div style="background:#F7FBF7;border-left:3px solid #6B8E6B;padding:10px 12px;border-radius:0 8px 8px 0;margin-bottom:10px;">
        <div style="font-weight:700;color:#4a7050;margin-bottom:4px">✓ What the text says</div>
        <div>${escapeHtml(analysis.what_text_says || '—')}</div>
      </div>
      <div style="background:#FFF7F7;border-left:3px solid #C07070;padding:10px 12px;border-radius:0 8px 8px 0;">
        <div style="font-weight:700;color:#984040;margin-bottom:4px">✗ What the text does NOT say (but is often assumed)</div>
        <div>${escapeHtml(analysis.what_text_does_not_say || '—')}</div>
      </div>`;

    const doctrinalHtml = analysis.doctrinal_divergence
      ? `<div style="background:#F4F1FA;border-left:3px solid #8970B0;padding:10px 12px;border-radius:0 8px 8px 0;">${escapeHtml(analysis.doctrinal_divergence)}</div>`
      : `<div style="color:#595959;font-style:italic;padding:10px">No major doctrinal divergence identified for this topic.</div>`;

    const tabs = [
      { id: 'ta-overview',       label: '📖 OVERVIEW',         html: `<div style="background:#F7FBF7;border-left:3px solid #6B8E6B;padding:10px 12px;border-radius:0 8px 8px 0;">${escapeHtml(analysis.overview||'')}${themesHtml}</div>` },
      { id: 'ta-contradictions', label: '⚡ CONTRADICTIONS',    html: contradictionsHtml },
      { id: 'ta-variations',     label: '🔀 VARIATIONS',       html: variationsHtml },
      { id: 'ta-ambiguities',    label: '❔ AMBIGUITIES',       html: ambiguitiesHtml },
      { id: 'ta-textVsTradition',label: '📚 TEXT vs TRADITION', html: textVsTraditionHtml },
      { id: 'ta-doctrinal',      label: '🕌 DOCTRINAL',         html: doctrinalHtml },
      { id: 'ta-hr',             label: '⚖ RIGHTS',           html: `<div style="background:#FDF8EE;padding:10px;border-radius:8px">${escapeHtml(analysis.hr_assessment||'')}</div>` },
      { id: 'ta-related',        label: '🔗 RELATED',          html: relatedHtml },
    ];

    // Stash the analysis data so the share handler can read it without inline-onclick gymnastics.
    window._taShare = {
      query: query,
      overview: analysis.overview || '',
      contradictions: (analysis.contradictions || []).map(c => `${c.verse_a} vs ${c.verse_b}: ${c.tension}`).join('\n'),
      variations: (analysis.variations || []).map(v => `${v.topic}: ${v.accounts}`).join('\n'),
      doctrinal: analysis.doctrinal_divergence || '',
      whatSays: analysis.what_text_says || '',
      whatNot: analysis.what_text_does_not_say || '',
      hr: analysis.hr_assessment || ''
    };

    const shareBtn = `<button onclick="taShareAnalysis()" style="padding:6px 10px;border:1px solid #E0D8CC;border-radius:8px;background:#fff;font-size:10px;font-weight:700;color:#595959;cursor:pointer;letter-spacing:0.4px;display:inline-flex;align-items:center;gap:4px;white-space:nowrap;">📤 SHARE</button>`;

    window.taSwitch = function(id) {
      window._taActive = id;
      document.querySelectorAll('.ta-panel').forEach(p => p.style.display = 'none');
      const tgt = document.getElementById(id);
      if (tgt) { tgt.style.display = 'block'; tgt.scrollTop = 0; }
      document.querySelectorAll('.ta-btn').forEach(b => {
        b.style.background = '#fff';
        b.style.color = '#888';
        b.style.borderColor = '#E0D8CC';
      });
      const active = document.getElementById('btn-' + id);
      if (active) { active.style.background = '#FDF3D8'; active.style.color = '#886a1f'; active.style.borderColor = '#846e32'; }
      // Reset parent content scroll too so the user sees the top of the new tab.
      const content = document.getElementById('topicAnalysisContent');
      if (content) content.scrollTop = 0;
    };

    // Expose share handler globally so the inline onclick can call it.
    window.taShareAnalysis = function() {
      const d = window._taShare || {};
      const parts = [
        (d.query || '') + ' — Quran Topic Analysis',
        '',
        'OVERVIEW',
        d.overview || '',
      ];
      if (d.contradictions) { parts.push('', 'CONTRADICTIONS', d.contradictions); }
      if (d.variations)     { parts.push('', 'VARIATIONS',     d.variations); }
      if (d.whatSays)       { parts.push('', 'WHAT THE TEXT SAYS',          d.whatSays); }
      if (d.whatNot)        { parts.push('', 'WHAT THE TEXT DOES NOT SAY',  d.whatNot); }
      if (d.doctrinal)      { parts.push('', 'DOCTRINAL DIVERGENCE',         d.doctrinal); }
      if (d.hr)             { parts.push('', 'HUMAN RIGHTS ASSESSMENT',     d.hr); }
      parts.push('', 'Via: https://fascinating-sunburst-516df8.netlify.app');
      const txt = parts.join('\n');
      if (navigator.share) {
        navigator.share({ title: (d.query || '') + ' — Quran Analysis', text: txt }).catch(()=>{});
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(txt).then(()=>alert('Copied to clipboard!')).catch(()=>{
          prompt('Copy the text below:', txt);
        });
      } else {
        prompt('Copy the text below:', txt);
      }
    };

    const btnStyle = 'padding:6px 10px;border:1px solid #E0D8CC;border-radius:8px;background:#fff;font-size:10px;font-weight:700;color:#595959;cursor:pointer;letter-spacing:0.4px;display:flex;align-items:center;gap:4px;white-space:nowrap;';

    const buttons = tabs.map((t, i) =>
      `<button id="btn-${t.id}" class="ta-btn" onclick="taSwitch('${t.id}')"
        style="${btnStyle}${i===0?'background:#FDF3D8;color:#7d5f14;border-color:#846e32;':''}">${t.label}</button>`
    ).join('');

    const panels = tabs.map((t, i) =>
      `<div id="${t.id}" class="ta-panel" style="display:${i===0?'block':'none'};font-size:12px;color:#333;line-height:1.7;padding:12px;">${t.html}</div>`
    ).join('');

    content.innerHTML = `
      <div style="display:flex;flex-wrap:wrap;gap:6px;padding:10px 12px;border-bottom:1px solid #F0EDE5;">
        ${buttons}
        ${shareBtn}
      </div>
      ${panels}
      <div style="padding:6px 12px;font-size:11px;color:#BBB;text-align:right">Based on ${verses.length} verse${verses.length===1?'':'s'} · Claude Sonnet</div>`;

  } catch(e) {
    content.innerHTML = `<div style="color:#C0392B;padding:10px">Error: ${escapeHtml(e.message)}</div>`;
  }
}

async function jumpToRef(sura, aya) {
  switchSidebarTab('suras');
  window._pendingHistAya = aya;
  await loadSura(sura);
  setTimeout(() => {
    const card = document.getElementById('vc-' + aya);
    if (card) {
      card.scrollIntoView({ behavior: 'smooth', block: 'center' });
      highlightVerse(card);
    }
  }, 800);
}

// ─── Story Comparison ─────────────────────────────────────────────────────────
function openCompare(topicIndex) {
  const t = TOPIC_INDEX[topicIndex];
  if (!t) return;
  document.getElementById('compareTitle').textContent = t.topic;
  document.getElementById('compareSubtitle').textContent = (t.ar || '') + (t.ti ? '  •  ' + t.ti : '') + (t.am ? '  •  ' + t.am : '');
  document.getElementById('compareVerses').innerHTML = '<div style="text-align:center;padding:40px;color:#BBB;font-style:italic">Loading verses...</div>';
  document.getElementById('compareAI').innerHTML = '';
  document.getElementById('compareModal').style.display = 'flex';
  loadCompareVerses(t);
}

async function loadCompareVerses(t) {
  // Group refs by sura
  const bySura = {};
  t.refs.forEach(r => {
    if (!bySura[r.s]) bySura[r.s] = [];
    bySura[r.s].push(r.a);
  });

  const suraNums = Object.keys(bySura).map(Number);
  // Limit to first 8 suras for performance
  const limitedSuras = suraNums.slice(0, 8);

  let allVerseData = [];
  try {
    const promises = limitedSuras.map(suraNum =>
      sbFetch('ayas', {
        select: 'aya_number,arabic,english,aya_text,tigrinya,tigrinya2,amharic',
        sura_id: `eq.${suraNum}`,
        aya_number: `in.(${bySura[suraNum].join(',')})`,
        order: 'aya_number'
      }).then(ayas => ayas.map(a => ({ ...a, sura_id: suraNum })))
    );
    const results = await Promise.all(promises);
    allVerseData = results.flat();
  } catch(e) {
    document.getElementById('compareVerses').innerHTML = `<div style="color:#C0392B;padding:20px">Error loading verses: ${e.message}</div>`;
    return;
  }

  // Render side-by-side by sura
  const html = limitedSuras.map(suraNum => {
    const verses = allVerseData.filter(v => v.sura_id === suraNum);
    if (!verses.length) return '';
    const suraInfo = allSuras.find(s => (s.sura_id || s.id) === suraNum);
    return `
    <div style="background:#fff;border:1px solid #E8E4DC;border-radius:10px;overflow:hidden;min-width:300px;flex:1;">
      <div style="background:#FDF8EE;border-bottom:1px solid #E8C97B;padding:10px 14px;display:flex;align-items:center;gap:10px;">
        <div style="width:26px;height:26px;border-radius:50%;background:#846e32;color:#fff;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;flex-shrink:0;">${suraNum}</div>
        <div>
          <div style="font-family:'Amiri',serif;font-size:16px;color:#1a1a1a">${ARABIC_NAMES[suraNum] || ''}</div>
          <div style="font-size:11px;color:#8B7355">${suraInfo?.sura_name_translated || suraInfo?.sura_name || ''}</div>
        </div>
      </div>
      <div style="padding:14px;">
        ${verses.map(v => `
          <div style="margin-bottom:14px;padding-bottom:14px;border-bottom:1px solid #F5F3ED;">
            <div style="display:flex;align-items:center;gap:6px;margin-bottom:8px;">
              <div style="width:22px;height:22px;border-radius:50%;background:#FDF8EE;border:1px solid #E8C97B;display:flex;align-items:center;justify-content:center;font-size:10px;color:#846e32;font-weight:700;">${v.aya_number}</div>
              <div style="font-size:10px;color:#BBB">${suraNum}:${v.aya_number}</div>
            </div>
            <div style="font-family:'Amiri',serif;font-size:19px;direction:rtl;text-align:right;line-height:1.8;color:#1a1a1a;margin-bottom:6px">${v.arabic || ''}</div>
            <div style="font-size:13px;color:#444;line-height:1.6;font-style:italic;margin-bottom:4px">${v.english || ''}</div>
            ${v.aya_text ? `<div style="font-size:12px;color:#8B7355;line-height:1.5">${v.aya_text}</div>` : ''}
            ${v.amharic ? `<div style="font-size:12px;color:#6B8E6B;line-height:1.5;margin-top:3px">${v.amharic}</div>` : ''}
          </div>`).join('')}
      </div>
    </div>`;
  }).join('');

  document.getElementById('compareVerses').innerHTML = html || '<div style="color:#BBB;padding:20px;text-align:center;font-style:italic">No verses found.</div>';

  // AI analysis button
  document.getElementById('compareAI').innerHTML = `
    <div style="margin-top:20px;background:linear-gradient(135deg,#FDFAF2,#FBF6E8);border:1px solid #E8C97B;border-radius:10px;padding:16px;">
      <div style="font-size:13px;font-weight:700;color:#8B7355;margin-bottom:10px;">⚖ AI Story Comparison Analysis</div>
      <button onclick="runCompareAI('${t.topic.replace(/'/g,"\\'")}', ${JSON.stringify(allVerseData.slice(0,12)).replace(/</g,'\\u003c')})" 
        style="width:100%;padding:10px;background:#846e32;color:#fff;border:none;border-radius:8px;font-size:13px;font-weight:700;cursor:pointer;">
        Analyze Similarities &amp; Differences
      </button>
      <div id="compareAIResult" style="margin-top:14px;font-size:14px;color:#333;line-height:1.8;white-space:pre-wrap;"></div>
    </div>`;
}

async function runCompareAI(topic, verses) {
  const btn = event.target;
  const result = document.getElementById('compareAIResult');
  btn.disabled = true;
  btn.textContent = 'Analysis Ready';
  const summary = buildCompareSummary(topic, verses || []);
  const suraList = [...new Set((verses || []).map(v => v.sura_id))].join(', ');
  result.innerHTML = `<strong>${escapeHtml(topic)}</strong><br><br>${escapeHtml(summary)}<br><br><strong>Displayed suras:</strong> ${escapeHtml(suraList || 'n/a')}<br><br><strong>How to compare:</strong> Read the shared phrases first, then check what each occurrence adds by surrounding context.`;
}

function buildStudyAnswer(question, ctx) {
  const q = (question || '').toLowerCase();
  const lines = [];
  const ref = `Sura ${ctx.sura}:${ctx.verse}`;
  if (q.includes('root')) {
    lines.push(`Study note for ${ref}: identify the key Qur’anic words in the Arabic line, then compare how the English translation narrows or expands their sense.`);
    lines.push(`A practical method is to focus on repeated roots, names of God, commands, and contrast words such as belief/disbelief, mercy/punishment, guidance/error.`);
  } else if (q.includes('grammar') || q.includes('i\'rab') || q.includes('grammatical')) {
    lines.push(`Grammar note for ${ref}: start by splitting the verse into clauses, then identify where the sentence begins, where description is added, and where command or narration appears.`);
    lines.push(`In Qur’anic Arabic, emphasis often appears through word order, repetition, and attached pronouns more than through long explanatory wording.`);
  } else if (q.includes('rhetoric')) {
    lines.push(`Rhetorical note for ${ref}: look for repetition, contrast, oath-like emphasis, sound patterning, and movement from statement to warning, promise, or prayer.`);
    lines.push(`The Arabic usually carries tighter rhythm than the translation, so the Arabic line should be read first, then the English used to confirm the sense.`);
  } else if (q.includes('sunni') || q.includes('shia')) {
    lines.push(`Cross-tradition note for ${ref}: compare the plain lexical meaning first, then separate that from later theological interpretation.`);
    lines.push(`This standalone file gives a study aid, not a sectarian ruling, so the safest method is to anchor comparison in the verse wording itself and then in major tafsir sources.`);
  } else if (q.includes('origin')) {
    lines.push(`Origins note for ${ref}: check whether the important term is a common Arabic root, a proper name, or a known late antique religious term used in Qur’anic discourse.`);
    lines.push(`A useful next step is to compare where the same word appears elsewhere in the Qur’an before drawing conclusions from one verse alone.`);
  } else {
    lines.push(`Study note for ${ref}: ${question}`);
    lines.push(`Read the Arabic first, then compare the English and Tigrinya lines for what is explicit, what is implied, and what is added for readability.`);
  }
  if (ctx.arabic) lines.push(`Arabic: ${ctx.arabic}`);
  if (ctx.english) lines.push(`English: ${ctx.english}`);
  if (ctx.tigrinya) lines.push(`Tigrinya: ${ctx.tigrinya}`);
  return lines.join('\n\n');
}

function buildRiwayatWordSummary(word, hafs, warsh, qalun) {
  const forms = [hafs, warsh, qalun].filter(Boolean);
  const unique = [...new Set(forms)];
  return {
    root: unique.length === 1
      ? `This highlighted form appears identical across the displayed readings, so the key study point is its lexical meaning in context rather than a major variant.`
      : `The displayed readings preserve closely related wordings. In riwayat study, the first question is whether the variation changes pronunciation only, wording only, or both.`,
    difference: unique.length === 1
      ? `Here the difference is likely visual emphasis from the comparison view, not a substantial wording shift.`
      : `Hafs, Warsh, and Qalun can differ by voweling, consonantal reading, or a nearby lexical substitution. These differences usually stay within an accepted interpretive range rather than creating unrelated meanings.`,
    significance: `Use the verse context to decide what the variant emphasizes: recitation flow, grammatical nuance, or a slightly different shade of meaning around ${word}.`
  };
}

// ============ Mobile sidebar toggle ============
function toggleSidebar() {
  const sb = document.querySelector('.sidebar');
  const ov = document.getElementById('sidebarOverlay');
  if (!sb) return;
  const willOpen = !sb.classList.contains('open');
  sb.classList.toggle('open', willOpen);
  if (ov) ov.classList.toggle('open', willOpen);
}
function closeSidebar() {
  const sb = document.querySelector('.sidebar');
  const ov = document.getElementById('sidebarOverlay');
  if (sb) sb.classList.remove('open');
  if (ov) ov.classList.remove('open');
}
// Auto-close sidebar on phone when user picks a sura, chrono, topic ref,
// taps the Go button, or activates a saved/bookmark item.
document.addEventListener('click', function(e) {
  if (window.innerWidth > 768) return;
  // Only act if sidebar is currently open
  const sb = document.querySelector('.sidebar');
  if (!sb || !sb.classList.contains('open')) return;
  // Did the click happen inside the sidebar?
  const insideSidebar = e.target.closest('.sidebar');
  if (!insideSidebar) return;
  // Triggers that should navigate AND close the sidebar
  const trigger = e.target.closest(
    '.sura-item, .chrono-item, ' +
    '#panel-saved [onclick*="navToVerse"], ' +
    '#panel-topics [onclick*="jumpToRef"], ' +
    'button[onclick*="gotoVerse"], ' +
    'button[onclick*="navToVerse"]'
  );
  if (trigger) setTimeout(closeSidebar, 150);
});
// Also close on Enter inside the goto inputs
document.addEventListener('keydown', function(e) {
  if (window.innerWidth > 768) return;
  if (e.key !== 'Enter') return;
  const id = e.target && e.target.id;
  if (id === 'gotoSura' || id === 'gotoAya') {
    setTimeout(closeSidebar, 150);
  }
});



// ── VERSE TTS ────────────────────────────────────────────────────
const LANG_TTS_MAP = {
  arabic:'ar-SA', english:'en-US', tigrinya:'ti-ER', amharic:'am-ET',
  oromo:'om-ET', somali:'so-SO', german:'de-DE', urdu:'ur-PK', translit:'en-US', swedish:'sv-SE', norwegian:'nb-NO'
};

let _verseTtsSpeaking = false;
let _verseTtsBtn = null;


function selectTtsLang(ayaNum, lang, btn) {
  var inp = document.getElementById('tts-lang-' + ayaNum);
  if (inp) inp.value = lang;
  var row = btn.parentElement;
  Array.prototype.forEach.call(row.querySelectorAll('.tts-chip'), function(c){
    c.classList.remove('active');
    c.setAttribute('aria-pressed', 'false');
    c.style.background = '#FDF8EE';
    c.style.color = '#886a1f';
  });
  btn.classList.add('active');
  btn.setAttribute('aria-pressed', 'true');
  btn.style.background = '#886a1f';
  btn.style.color = '#fff';
}

// Plain, prerecorded audio pilot. Add verse keys here as more approved audio files are added.
const SIMPLE_RECITATION_CHAPTERS = new Map([[1,7],[2,286],[3,200],[4,176],[5,120],[6,165],[7,206],[8,75],[9,129],[10,109],[11,123],[12,111],[13,43],[14,52],[15,99],[16,128],[17,111],[18,110],[19,98],[20,135],[21,112],[22,78],[23,118],[24,64],[25,77],[26,227],[27,93],[28,88],[29,69],[30,60],[31,34],[32,30],[33,73],[34,54],[35,45],[36,83],[37,182],[38,88],[39,75],[40,85],[41,54],[42,53],[43,89],[44,59],[45,37],[46,35],[47,38],[48,29],[49,18],[50,45],[51,60],[52,49],[53,62],[54,55],[55,78],[56,96],[57,29],[58,22],[59,24],[60,13],[61,14],[62,11],[63,11],[64,18],[65,12],[66,12],[67,30],[68,52],[69,52],[70,44],[71,28],[72,28],[73,20],[74,56],[75,40],[76,31],[77,50],[78,40],[79,46],[80,42],[81,29],[82,19],[83,36],[84,25],[85,22],[86,17],[87,19],[88,26],[89,30],[90,20],[91,15],[92,21],[93,11],[94,8],[95,8],[96,19],[97,5],[98,8],[99,8],[100,11],[101,11],[102,8],[103,3],[104,9],[105,5],[106,4],[107,7],[108,3],[109,6],[110,3],[111,5],[112,4],[113,5],[114,6]]);
const SIMPLE_RECITATION_VERSES = new Set(Array.from(SIMPLE_RECITATION_CHAPTERS.entries()).flatMap(function(entry) {
  const suraId = entry[0], total = entry[1];
  return Array.from({length: total}, function(_, i) { return suraId + ':' + (i + 1); });
}));
const SIMPLE_RECITATION_PARTIAL_VERSES = [];
SIMPLE_RECITATION_PARTIAL_VERSES.forEach(function(key) { SIMPLE_RECITATION_VERSES.add(key); });
let _simpleRecitationAudio = null;
let _simpleRecitationCurrentButton = null;
let _simpleRecitationPlaylist = null;
let _simpleRecitationPlaylistButton = null;

function _simpleRecitationChapterName(suraId) {
  const names = {1:'Al-Fātiḥah',112:'Al-Ikhlāṣ',113:'Al-Falaq',114:'An-Nās'};
  return names[suraId] || ('Surah ' + suraId);
}

function _simpleRecitationUrl(suraId, ayaNum) {
  const pad = function(value) { return String(value).padStart(3, '0'); };
  return '/audio/simple-recitation/' + pad(suraId) + '_' + pad(ayaNum) + '.mp3';
}

function _simpleRecitationSetButton(btn, playing) {
  if (!btn) return;
  btn.textContent = playing ? '⏸' : '▶';
  btn.title = playing ? 'Pause plain recitation audio' : 'Play plain recitation audio';
  btn.setAttribute('aria-pressed', playing ? 'true' : 'false');
}

function _simpleRecitationSetChapterButton(mode) {
  const btn = _simpleRecitationPlaylistButton;
  if (!btn) return;
  const suraId = Number(btn.dataset.suraId || 1);
  const name = _simpleRecitationChapterName(suraId);
  const total = SIMPLE_RECITATION_CHAPTERS.get(suraId) || 0;
  if (mode === 'playing') {
    btn.textContent = '⏸ Pause ' + name;
    btn.title = 'Pause continuous ' + name + ' playback';
    btn.setAttribute('aria-pressed', 'true');
  } else if (mode === 'paused') {
    btn.textContent = '▶ Resume ' + name;
    btn.title = 'Resume continuous ' + name + ' playback';
    btn.setAttribute('aria-pressed', 'false');
  } else {
    btn.textContent = '▶ Play ' + name;
    btn.title = 'Play all ' + total + ' ' + name + ' verses continuously';
    btn.setAttribute('aria-pressed', 'false');
  }
}

function _simpleRecitationResetPlaylist() {
  _simpleRecitationSetButton(_simpleRecitationCurrentButton, false);
  _simpleRecitationCurrentButton = null;
  _simpleRecitationPlaylist = null;
  _simpleRecitationSetChapterButton('stopped');
  _simpleRecitationPlaylistButton = null;
}

function _simpleRecitationGetAudio() {
  if (_simpleRecitationAudio) return _simpleRecitationAudio;
  _simpleRecitationAudio = new Audio();
  _simpleRecitationAudio.preload = 'auto';
  _simpleRecitationAudio.addEventListener('ended', function() {
    if (_simpleRecitationPlaylist) {
      _simpleRecitationSetButton(_simpleRecitationCurrentButton, false);
      _simpleRecitationCurrentButton = null;
      _simpleRecitationPlaylist.index++;
      if (_simpleRecitationPlaylist.index < _simpleRecitationPlaylist.verses.length) {
        _simpleRecitationPlayPlaylistItem();
      } else {
        _simpleRecitationResetPlaylist();
      }
      return;
    }
    _simpleRecitationSetButton(_simpleRecitationCurrentButton, false);
    _simpleRecitationCurrentButton = null;
  });
  _simpleRecitationAudio.addEventListener('error', function() {
    const failedButton = _simpleRecitationCurrentButton;
    _simpleRecitationSetButton(failedButton, false);
    if (failedButton) failedButton.title = 'Could not load audio. Please try again.';
    if (_simpleRecitationPlaylist) _simpleRecitationResetPlaylist();
    else _simpleRecitationCurrentButton = null;
  });
  return _simpleRecitationAudio;
}

function _simpleRecitationPlayPlaylistItem() {
  if (!_simpleRecitationPlaylist) return;
  const item = _simpleRecitationPlaylist.verses[_simpleRecitationPlaylist.index];
  const audio = _simpleRecitationGetAudio();
  _simpleRecitationCurrentButton = document.querySelector('#vc-' + item.aya + ' .simple-recitation-btn');
  _simpleRecitationSetButton(_simpleRecitationCurrentButton, true);
  const currentCard = document.getElementById('vc-' + item.aya);
  if (currentCard) currentCard.scrollIntoView({ behavior: 'smooth', block: 'center' });
  audio.src = _simpleRecitationUrl(item.sura, item.aya);
  audio.load();
  audio.play().then(function() {
    _simpleRecitationSetChapterButton('playing');
  }).catch(function() {
    const failedButton = _simpleRecitationCurrentButton;
    _simpleRecitationSetButton(failedButton, false);
    if (failedButton) failedButton.title = 'Could not play audio. Tap to try again.';
    if (_simpleRecitationPlaylist) _simpleRecitationResetPlaylist();
  });
}

function playSimpleRecitationChapter(suraId, btn) {
  const total = SIMPLE_RECITATION_CHAPTERS.get(suraId);
  if (!total || !btn) return;
  const audio = _simpleRecitationGetAudio();

  if (_simpleRecitationPlaylist && _simpleRecitationPlaylistButton === btn) {
    if (!audio.paused) {
      audio.pause();
      _simpleRecitationSetButton(_simpleRecitationCurrentButton, false);
      _simpleRecitationCurrentButton = null;
      _simpleRecitationSetChapterButton('paused');
    } else {
      const item = _simpleRecitationPlaylist.verses[_simpleRecitationPlaylist.index];
      _simpleRecitationCurrentButton = document.querySelector('#vc-' + item.aya + ' .simple-recitation-btn');
      _simpleRecitationSetButton(_simpleRecitationCurrentButton, true);
      audio.play().then(function() {
        _simpleRecitationSetChapterButton('playing');
      }).catch(function() {
        _simpleRecitationResetPlaylist();
      });
    }
    return;
  }

  if (_simpleRecitationPlaylist) _simpleRecitationResetPlaylist();
  if (_simpleRecitationCurrentButton) _simpleRecitationSetButton(_simpleRecitationCurrentButton, false);
  audio.pause();

  const verses = [];
  for (let aya = 1; aya <= total; aya++) {
    const key = String(suraId) + ':' + String(aya);
    if (!SIMPLE_RECITATION_VERSES.has(key)) return;
    verses.push({sura: suraId, aya: aya});
  }

  _simpleRecitationPlaylist = {suraId: suraId, verses: verses, index: 0};
  _simpleRecitationPlaylistButton = btn;
  _simpleRecitationSetChapterButton('playing');
  _simpleRecitationPlayPlaylistItem();
}

function playSimpleRecitation(suraId, ayaNum, btn) {
  const key = String(suraId) + ':' + String(ayaNum);
  if (!SIMPLE_RECITATION_VERSES.has(key) || !btn) return;

  const audio = _simpleRecitationGetAudio();
  const url = _simpleRecitationUrl(suraId, ayaNum);
  const absoluteUrl = new URL(url, window.location.href).href;

  if (audio.src === absoluteUrl && _simpleRecitationCurrentButton === btn && !audio.paused) {
    audio.pause();
    _simpleRecitationSetButton(btn, false);
    _simpleRecitationCurrentButton = null;
    if (_simpleRecitationPlaylist) _simpleRecitationResetPlaylist();
    return;
  }

  if (_simpleRecitationPlaylist) _simpleRecitationResetPlaylist();
  if (_simpleRecitationCurrentButton && _simpleRecitationCurrentButton !== btn) {
    _simpleRecitationSetButton(_simpleRecitationCurrentButton, false);
  }
  audio.pause();
  _simpleRecitationCurrentButton = btn;
  _simpleRecitationSetButton(btn, true);
  audio.src = url;
  audio.load();
  audio.play().catch(function() {
    _simpleRecitationSetButton(btn, false);
    btn.title = 'Could not play audio. Tap to try again.';
    _simpleRecitationCurrentButton = null;
  });
}

function speakVerseSelected(ayaNum, suraId, btn) {
  const sel = document.getElementById('tts-lang-' + ayaNum);
  const lang = sel ? sel.value : 'english';
  speakVerse(ayaNum, suraId, lang, btn);
}

function speakScholarEntry(btn) {
  const text = btn.getAttribute('data-text') || btn.closest('.scholar-entry')?.querySelector('.scholar-body')?.innerText || '';
  speakText(text.trim(), 'en', btn);
}

function speakVerse(ayaNum, suraId, lang, btn) {
  if (!('speechSynthesis' in window)) {
    alert('Read-aloud is not supported in this browser.');
    return;
  }
  if (_verseTtsSpeaking) {
    window.speechSynthesis.cancel();
    if (_verseTtsBtn) { _verseTtsBtn.classList.remove('playing'); _verseTtsBtn.textContent = '🔊'; }
    _verseTtsSpeaking = false;
    if (_verseTtsBtn === btn) return;
  }
  const card = document.getElementById('vc-' + ayaNum);
  if (!card) return;
  const langEl = card.querySelector('.lang-' + lang);
  if (!langEl) return;
  const text = langEl.innerText.trim();
  if (!text) return;
  const ttsCode = LANG_TTS_MAP[lang];
  const languageName = lang.charAt(0).toUpperCase() + lang.slice(1);
  if (!ttsCode) {
    alert('Read-aloud is not configured for ' + languageName + '.');
    return;
  }
  const voices = window.speechSynthesis.getVoices();
  const languagePrefix = ttsCode.split('-')[0].toLowerCase();
  const matchingVoice = voices.find(function(voice) {
    return (voice.lang || '').toLowerCase().split('-')[0] === languagePrefix;
  });
  if (voices.length && !matchingVoice) {
    alert('No ' + languageName + ' speech voice is available in this browser or device. Choose another language or install a matching speech voice.');
    return;
  }
  const utt = new SpeechSynthesisUtterance(text);
  utt.lang = ttsCode;
  if (matchingVoice) utt.voice = matchingVoice;
  utt.rate = 0.85;
  utt.onstart = () => { _verseTtsSpeaking = true; _verseTtsBtn = btn; btn.classList.add('playing'); btn.textContent = '⏹'; };
  utt.onend = () => { _verseTtsSpeaking = false; btn.classList.remove('playing'); btn.textContent = '🔊'; };
  utt.onerror = () => { _verseTtsSpeaking = false; btn.classList.remove('playing'); btn.textContent = '🔊'; };
  window.speechSynthesis.speak(utt);
}


// ── VOICE INPUT FOR VERSE CHAT ───────────────────────────────────
let _verseRecognition = null;

function startVerseVoice(num) {
  const btn = document.getElementById('verse-mic-' + num);
  const input = document.getElementById('ai-input-' + num);

  if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
    alert('Voice input not supported. Please use Chrome on Android.');
    return;
  }

  if (_verseRecognition) {
    _verseRecognition.stop();
    _verseRecognition = null;
    if (btn) { btn.textContent = '🎤'; btn.style.background = '#FDF8EE'; }
    return;
  }

  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  _verseRecognition = new SR();
  _verseRecognition.lang = 'en-US';
  _verseRecognition.continuous = false;
  _verseRecognition.interimResults = false;

  if (btn) { btn.textContent = '🔴'; btn.style.background = '#FFE0E0'; }

  _verseRecognition.onresult = (e) => {
    const transcript = e.results[0][0].transcript;
    if (input) input.value = transcript;
    if (btn) { btn.textContent = '🎤'; btn.style.background = '#FDF8EE'; }
    _verseRecognition = null;
    setTimeout(() => sendChat(num), 300);
  };

  _verseRecognition.onerror = (e) => {
    if (btn) { btn.textContent = '🎤'; btn.style.background = '#FDF8EE'; }
    _verseRecognition = null;
    if (e.error !== 'aborted') alert('Voice error: ' + e.error);
  };

  _verseRecognition.onend = () => {
    if (btn) { btn.textContent = '🎤'; btn.style.background = '#FDF8EE'; }
    _verseRecognition = null;
  };

  _verseRecognition.start();
}

// ── LANGUAGE PICKER ─────────────────────────────────────────────
// Full catalog: key -> {label, badge, aliases}. "aliases" lets a person type
// a country name (e.g. "Kenya") and find the right language (Swahili).
const ALL_LANGS = {
  arabic:    { label:'Arabic',         badge:'🔤', aliases:['saudi arabia','quran','fusha'] },
  translit:  { label:'Transliteration',badge:'Aa', aliases:['romanization','latin'] },
  english:   { label:'English',        badge:'A',  aliases:['usa','uk','united states','united kingdom'] },
  tigrinya:  { label:'Tigrinya',       badge:'ት',  aliases:['eritrea','tigray'] },
  tigrinya2: { label:'ትግርኛ ተፍሲር',      badge:'ት²', aliases:['tigrinya tafsir','tigrinya commentary','eritrea','tigray'] },
  amharic:   { label:'Amharic',        badge:'አ',  aliases:['ethiopia'] },
  oromo:     { label:'Oromo',          badge:'O',  aliases:['ethiopia','afaan oromoo'] },
  somali:    { label:'Somali',         badge:'S',  aliases:['somalia','soomaali'] },
  german:    { label:'German',         badge:'DE', aliases:['germany','deutsch','austria'] },
  urdu:      { label:'Urdu',           badge:'اردو', aliases:['pakistan'] },
  bengali:   { label:'Bengali',        badge:'ব',  aliases:['bangladesh','bangla','india'] },
  malay:     { label:'Malay',          badge:'M',  aliases:['malaysia','brunei','singapore','bahasa melayu'] },
  spanish:   { label:'Spanish',        badge:'E',  aliases:['spain','mexico','latin america','español'] },
  chinese:   { label:'Chinese',        badge:'中', aliases:['china','mandarin','中文'] },
  swahili:   { label:'Swahili',        badge:'K',  aliases:['kenya','tanzania','uganda','kiswahili'] },
  hausa:     { label:'Hausa',          badge:'H',  aliases:['nigeria','niger','west africa'] },
  swedish:   { label:'Swedish',         badge:'🇸🇪', aliases:['sweden','sverige','svenska'] },
  norwegian: { label:'Norwegian',       badge:'🇳🇴', aliases:['norway','norge','norsk'] },
};
// Kept for backward compatibility with any old code paths that read LANG_LABELS.
const LANG_LABELS = Object.fromEntries(Object.entries(ALL_LANGS).map(([k,v]) => [k, v.label]));

function toggleLangPicker() {
  try {
    const panel = document.getElementById('langPickerPanel');
    const overlay = document.getElementById('langPickerOverlay');
    if (!panel || !overlay) {
      alert('Language picker elements missing from page (panel:' + !!panel + ' overlay:' + !!overlay + '). Please report this.');
      return;
    }
    const isOpen = panel.style.display !== 'none';
    panel.style.display = isOpen ? 'none' : 'flex';
    overlay.style.display = isOpen ? 'none' : 'block';
    if (!isOpen) {
      const input = document.getElementById('langSearchInput');
      if (input) input.value = '';
      renderLangChips('');
    }
  } catch (e) {
    alert('Language picker error: ' + e.message);
    console.error('toggleLangPicker failed:', e);
  }
}

function closeLangPicker() {
  document.getElementById('langPickerPanel').style.display = 'none';
  document.getElementById('langPickerOverlay').style.display = 'none';
}

// Renders the chip list inside the picker. With no search text, shows only
// the languages currently turned on (defaulting to English + Arabic for a
// fresh user). Typing filters the FULL catalog by language name, native
// name, or country alias, so a person can find e.g. Swahili by typing
// "Kenya" and tap it straight on.
function renderLangChips(query) {
  const container = document.getElementById('langChipsContainer');
  const sectionLabel = document.getElementById('langChipsSectionLabel');
  if (!container) return;
  const q = (query || '').trim().toLowerCase();
  let keys;
  if (!q) {
    // Show every language, selected ones first, so there's always something
    // to browse and tap — never a blank panel.
    keys = Object.keys(ALL_LANGS).sort((a, b) => (langState[b] ? 1 : 0) - (langState[a] ? 1 : 0));
    const activeCount = keys.filter(k => langState[k]).length;
    if (sectionLabel) sectionLabel.textContent = activeCount ? 'All Languages (selected first)' : 'All Languages — tap to add';
  } else {
    keys = Object.keys(ALL_LANGS).filter(k => {
      const meta = ALL_LANGS[k];
      if (meta.label.toLowerCase().includes(q)) return true;
      return (meta.aliases || []).some(a => a.toLowerCase().includes(q));
    });
    if (sectionLabel) sectionLabel.textContent = keys.length ? 'Matching Languages' : 'No matches — try another spelling';
  }
  container.innerHTML = keys.map(k => `
    <div class="lang-chip${langState[k] ? ' active' : ''}" id="chip-${k}" onclick="toggleLangChip('${k}')">${ALL_LANGS[k].badge} ${ALL_LANGS[k].label}</div>
  `).join('');
}

function syncChips() {
  const input = document.getElementById('langSearchInput');
  renderLangChips(input ? input.value : '');
}

function toggleLangChip(lang) {
  // Debug logging
  const prevState = langState[lang];
  langState[lang] = !langState[lang];
  console.log(`[LangChip] Toggled ${lang}: ${prevState} → ${langState[lang]}`);

  try {
    syncChips();
    try { localStorage.setItem('langState', JSON.stringify(langState)); } catch {}
    applyLangState();
    updateLangBar();

    // Verify the change took effect
    setTimeout(() => {
      const divsCount = document.querySelectorAll('.lang-' + lang).length;
      const visibleDivs = Array.from(document.querySelectorAll('.lang-' + lang)).filter(d => d.style.display !== 'none').length;
      console.log(`[LangChip] After ${lang}: ${divsCount} total divs, ${visibleDivs} visible (expected: ${langState[lang] ? 'all' : 'none'})`);
    }, 100);
  } catch (e) {
    console.error(`[LangChip] Error toggling ${lang}:`, e);
  }
}

function setAllLangs(on) {
  Object.keys(ALL_LANGS).forEach(k => { langState[k] = on; });
  try { localStorage.setItem('langState', JSON.stringify(langState)); } catch {}
  syncChips();
  applyLangState();
  updateLangBar();
}

function updateLangBar() {
  const active = Object.keys(LANG_LABELS).filter(k => langState[k]);
  const count = document.getElementById('langCount');
  if (count) count.textContent = active.length;
  const pills = document.getElementById('activeLangPills');
  if (pills) {
    pills.innerHTML = active.map(l =>
      `<span class="lang-pill" onclick="toggleLangChip('${l}')">${LANG_LABELS[l]} ✕</span>`
    ).join('');
  }
}

init();

// ── VERSE HIGHLIGHT SYSTEM ──────────────────────────────────────
let _hlVerseNum = null;
let _hlSuraId = null;

// Unified highlight dispatcher — called by all color picker dots
function applyHlColor(colorClass) {
  // If opened from verse popup (vpHighlight), use applyVpColor
  if (window._hlFromPopup) {
    window._hlFromPopup = false;
    applyVpColor(colorClass);
  } else {
    // Opened from card's 🖊 button, use applyVerseHighlight
    applyVerseHighlight(colorClass);
  }
}

function showVerseHlPicker(ayaNum, suraId, btn) {
  _hlVerseNum = ayaNum;
  _hlSuraId = suraId;
  const picker = document.getElementById('verseHlPicker');
  const rect = btn.getBoundingClientRect();
  picker.style.top = (rect.bottom + window.scrollY + 6) + 'px';
  picker.style.left = Math.min(rect.left, window.innerWidth - 180) + 'px';
  picker.classList.add('open');
  setTimeout(() => document.addEventListener('click', _closeHlPicker, { once: true }), 10);
}

function _closeHlPicker(e) {
  const picker = document.getElementById('verseHlPicker');
  if (picker && !picker.contains(e.target)) picker.classList.remove('open');
}

function applyVerseHighlight(cls) {
  document.getElementById('verseHlPicker').classList.remove('open');
  const card = document.getElementById('vc-' + _hlVerseNum);
  if (!card) return;

  const ALL_HL_CLASSES = ['vhl-yellow','vhl-pink','vhl-green','vhl-blue','vhl-orange','vhl-purple','vhl-teal','vhl-red','vhl-coral','vhl-lime','vhl-gold','vhl-lavender'];

  if (cls === 'remove') {
    // Remove card-level highlight
    card.classList.remove(...ALL_HL_CLASSES);
    // Also remove any inline mark highlights
    card.querySelectorAll('mark[class^="hl-"]').forEach(m => m.replaceWith(...m.childNodes));
    // Remove from storage
    const stored = JSON.parse(localStorage.getItem('verse_highlights') || '{}');
    delete stored[_hlSuraId + ':' + _hlVerseNum];
    localStorage.setItem('verse_highlights', JSON.stringify(stored));
    return;
  }

  // Remove any previous card highlight class
  card.classList.remove(...ALL_HL_CLASSES);

  const sel = window.getSelection();
  const hasSelection = sel && !sel.isCollapsed && card.contains(sel.anchorNode);

  if (hasSelection) {
    // Highlight selected text inline
    try {
      const range = sel.getRangeAt(0);
      const mark = document.createElement('mark');
      mark.className = cls;
      try { range.surroundContents(mark); }
      catch(e) {
        const frag = range.extractContents();
        mark.appendChild(frag);
        range.insertNode(mark);
      }
      sel.removeAllRanges();
    } catch(e) {}
  } else {
    // Apply background color to the whole verse card
    const vhlClass = 'v' + cls; // e.g. hl-yellow → vhl-yellow
    card.classList.add(vhlClass);
  }

  // Save to localStorage
  saveVerseHighlight(_hlSuraId, _hlVerseNum, card);
}

function saveVerseHighlight(suraId, ayaNum, card) {
  const stored = JSON.parse(localStorage.getItem('verse_highlights') || '{}');
  const key = suraId + ':' + ayaNum;
  const ALL_HL_CLASSES = ['vhl-yellow','vhl-pink','vhl-green','vhl-blue','vhl-orange','vhl-purple','vhl-teal','vhl-red','vhl-coral','vhl-lime','vhl-gold','vhl-lavender'];
  const activeClass = ALL_HL_CLASSES.find(c => card.classList.contains(c)) || null;
  const body = card.querySelector('.verse-body');
  stored[key] = { cls: activeClass, html: body ? body.innerHTML : null };
  localStorage.setItem('verse_highlights', JSON.stringify(stored));
}

function restoreVerseHighlights() {
  const stored = JSON.parse(localStorage.getItem('verse_highlights') || '{}');
  Object.entries(stored).forEach(([key, val]) => {
    const [sura, aya] = key.split(':');
    const card = document.getElementById('vc-' + aya);
    if (!card) return;
    // Support old format (plain string html) and new format ({cls, html})
    if (typeof val === 'string') {
      const body = card.querySelector('.verse-body');
      if (body) body.innerHTML = val;
    } else {
      if (val.cls) card.classList.add(val.cls);
      if (val.html) {
        const body = card.querySelector('.verse-body');
        if (body) body.innerHTML = val.html;
      }
    }
  });
}


async function loadFiqhByKeyword(panel, num, suraId) {
  try {
    var kwMap = {
      'kill':'Jihad and Warfare','fight':'Jihad and Warfare','slay':'Jihad and Warfare',
      'slave':'Slavery','captive':'Slavery',
      'wife':'Marriage and Family Law','marry':'Marriage and Family Law',
      'divorce':'Divorce and Separation',
      'wom':'Women: Legal Status and Personhood',
      'inherit':'Inheritance and Wills',
      'pray':'Prayer and Worship',
      'punish':'Criminal Law and Hudud','lash':'Criminal Law and Hudud',
      'thief':'Criminal Law and Hudud','adulter':'Criminal Law and Hudud',
      'apostat':'Apostasy',
      'disbeliev':'Christians and Jews (Ahl al-Kitab)',
      'usury':'Finance and Economics','interest':'Finance and Economics',
      'witness':'Women: Legal Status and Personhood',
      'veil':'Women: Dress and Modesty',
      'food':'Food and Drink','wine':'Food and Drink',
      'homosex':'LGBTQ: Male Homosexuality'
    };
    var controversialSuras = {
      2:'Finance and Economics',4:'Women: Legal Status and Personhood',
      5:'Criminal Law and Hudud',8:'Jihad and Warfare',
      9:'Jihad and Warfare',24:'Women: Dress and Modesty',
      33:'Women: Legal Status and Personhood',47:'Jihad and Warfare',
      60:'Non-Muslim Rights and Dhimma'
    };
    var vr = await fetch(SUPABASE_URL+'/rest/v1/ayas?sura_id=eq.'+suraId+'&aya_number=eq.'+num+'&select=english', {headers:HEADERS});
    var vd = vr.ok ? await vr.json() : [];
    var txt = (vd[0] && vd[0].english) ? vd[0].english.toLowerCase() : '';
    var category = null;
    var kws = Object.keys(kwMap);
    for (var i=0; i<kws.length; i++) {
      if (txt.indexOf(kws[i]) !== -1) { category = kwMap[kws[i]]; break; }
    }
    if (!category) category = controversialSuras[suraId] || 'Prayer and Worship';
    var enc = encodeURIComponent(category);
    var tr = await fetch(SUPABASE_URL+'/rest/v1/madhhab_topics?select=id,topic,category,controversy_level&category=ilike.*'+enc+'*&order=controversy_level.desc.nullslast&limit=5', {headers:HEADERS});
    var topics = tr.ok ? await tr.json() : [];
    if (!topics || !topics.length) {
      panel.innerHTML = '<div style="color:#595959;font-style:italic;font-size:13px;padding:20px;text-align:center;">No fiqh rulings found. <a href="madhhab.html" style="color:#7d5f14;">Browse all →</a></div>';
      return;
    }
    var lvlLabels = {1:'Acceptable',2:'Concerning',3:'Disturbing',4:'Shocking',5:'Extreme'};
    var lvlColors = {1:'#2E7D32',2:'#F57F17',3:'#E65100',4:'#B71C1C',5:'#6A1B9A'};
    var html = '<div style="padding:10px 14px 4px;font-family:Inconsolata,monospace;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#595959;">Related Fiqh</div>';
    for (var j=0; j<topics.length; j++) {
      var t = topics[j];
      var lvl = t.controversy_level || 3;
      var col = lvlColors[lvl] || '#888';
      html += '<div onclick="window.open(\'madhhab.html?topic='+encodeURIComponent(t.id)+'&from=index\',\'_blank\')" style="margin:5px 12px;padding:11px 13px;background:#FDFAF2;border:1px solid #E0D4B0;border-left:3px solid '+col+';border-radius:6px;cursor:pointer;">';
      html += '<div style="font-family:\'EB Garamond\',serif;font-size:15px;font-weight:700;color:#1A1610;">'+t.topic+'</div>';
      html += '<div style="font-family:Inconsolata,monospace;font-size:10px;color:#595959;margin-top:3px;"><span style="color:'+col+';font-weight:700;">'+( lvlLabels[lvl]||'' )+'</span> \u00b7 Tap to read full ruling \u2192</div>';
      html += '</div>';
    }
    html += '<div style="padding:6px 14px 12px;font-family:Inconsolata,monospace;font-size:10px;color:#BBB;"><a href="madhhab.html" style="color:#7d5f14;">Browse all fiqh rulings \u2192</a></div>';
    panel.innerHTML = html;
  } catch(e) {
    panel.innerHTML = '<div style="color:#595959;font-style:italic;font-size:13px;padding:20px;text-align:center;">Could not load fiqh rulings.</div>';
  }
}

