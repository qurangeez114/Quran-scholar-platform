"""Pass 108:1 REST JSON and plain text of the cited abridgment."""
import json,pathlib,re,sys,unicodedata
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-i02-r11-english-pearls-2026-12-19.json','ibn-kathir-108-i02-r11-bulaq-holding-2026-12-19.json']]
for k in ('controls','live','status','route','holding'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
ar=' '.join(''.join(c if c.isalpha() else ' ' for c in rows[48457] if not unicodedata.combining(c)).split())
for en in (rows[11079],pathlib.Path(sys.argv[2]).read_text()):
    hits=list(re.finditer(r'\bpearls?\b',en,re.I))
    assert len(hits)==3
    last=0
    for hit,(who,arabic,english) in zip(hits,a['englishComparison']['matches']):
        i=en.index(english,last)
        assert who in en[last:i] and i<=hit.start()<i+len(english)
        j=ar.index(arabic)
        assert ('ابن عمر' if who.startswith('Ibn') else 'أنس') in ar[j-110:j]
        last=hit.end()
    assert not re.search(r'\b(?:palaces|rubies|masr[uūo]+q|shaq[iīe]+q)\b',en,re.I)
assert 'شقيق أو مسروق' in ar and 'قصور اللؤلؤ والياقوت' in ar
print('PASS')
