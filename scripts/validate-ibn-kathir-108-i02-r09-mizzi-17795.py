import hashlib, json, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-mizzi-17795-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-nasai-725-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan','report'):
    assert a[key] == prior[key], key
assert 'Mizzi '+str(a['index']) in prior['notes558']
b=a['bukhari']
assert len(set([b['primary']]+b['suspended']))==4
assert a['nasai_prefix'][-1] in b['suspended']
assert 'أنا '+a['nasai_prefix'][0] in prior['chain558']
assert 'نا أسباط ، عن مطرف' in prior['chain558'].replace('ّ','')
assert 'ليس في الرواية' in a['index_note']
if len(sys.argv)==2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()==a['sha256']
print('PASS: cross-reference, route separation and qualification')
