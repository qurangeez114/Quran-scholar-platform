"""Pass saved Islamic Urdu Books 36808 HTML."""
import json,pathlib,re,sys,unicodedata
root = pathlib.Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a,b=[json.loads((root / f).read_text()) for f in ['ibn-kathir-108-i02-r09-awwama-index-2026-12-18.json','ibn-kathir-108-i02-r09-musannaf-print-2026-12-18.json']]
for k in ('controls','status','live','azim','musannaf','printWitness'):
    assert a[k]==b[k], k
s=' '.join(re.sub('<[^>]+>',' ',pathlib.Path(sys.argv[1]).read_text()).split())
s=''.join(str(unicodedata.decimal(c)) if c.isdecimal() else c for c in s)
i=a['index']
assert i['anchor'] in s and f"ترقیم عوامۃ: {i['awwama']}" in s
assert f"-- {i['site']} {i['tab']}" in s
assert s.index(str(i['ahmad'][0])) < s.index(str(i['ahmad'][1])) < s.index(i['anchor'])
assert 'عن ابي عبيدة ، عن عائشة قالت' in s and 'الاباريق والآنية' in s
print('PASS')
