"""Pass the HTML from the checkpoint URL to verify the exact passage."""
import hashlib, json, re, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-musnad-281-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-preface-citations-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan'):
    assert a[key] == prior[key], key
assert a['locator'] == '6:281' and a['legacy'] == '6:381' and not a['legacy_page_verified']
if len(sys.argv)==2:
    html = Path(sys.argv[1]).read_text()
    assert 'ج 6 — صفحة 281' in re.search('<title>(.*?)</title>',html)[1]
    s = re.sub('<[^>]+>', ' ',html)
    start = s.index(a['opening'])
    end = s.index(' * '+a['boundary'],start)
    passage = s[start:end]
    assert passage.endswith(a['ending']) and 'قلت لعائشة ما الكوثر' in passage
    assert 'حدثنا عامر بن صالح' in s[end:end+160]
    assert hashlib.sha256(passage.encode()).hexdigest()==a['passage_sha256']
    print('PASS: title, chain, passage hash, reading and section break')
print('PASS: locator separation and holds')
