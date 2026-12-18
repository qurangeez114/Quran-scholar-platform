import hashlib, json, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-mizzi-neighbors-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-mizzi-key-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan','report','index','index_note','positive_witness'):
    assert a[key] == prior[key], key
target, marriage, other = a['entries']
assert [e['id'] for e in a['entries'] if e['note']] == [a['index']] == [17795]
assert target['heading'] == marriage['heading'] == 171 and other['heading'] == 172
assert 'أسباط' in target['via'] and 'قتيبة' not in target['via'] and 'عبثر' not in target['via']
assert 'قتيبة' in marriage['via'] and a['transmission_name'] is None
assert set(a['sha256']) == {'375','376','377'}
if len(sys.argv)==2:
    for page,digest in a['sha256'].items():
        assert hashlib.sha256((Path(sys.argv[1])/(page+'.png')).read_bytes()).hexdigest()==digest
print('PASS: report boundaries and inherited controls')
