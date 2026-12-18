import hashlib, json, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-mizzi-key-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-mizzi-17795-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan','report','index','index_note'):
    assert a[key] == prior[key], key
note = a['index_note'].split()
assert [t for t in note if t in a['key']] == ['ك','س']
assert 'أبي القاسم ابن عساكر' in a['anchor'] and 'أبو القاسم' in a['index_note']
assert a['transmission_name'] is None and 'ليس في الرواية' in a['index_note']
if len(sys.argv)==2:
    for page,digest in a['sha256'].items():
        assert hashlib.sha256((Path(sys.argv[1])/(page+'.png')).read_bytes()).hexdigest()==digest
print('PASS: sigla, unresolved recension and holds')
