import json
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-nasai-11705-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-parallel-list-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route'):
    assert a[key] == prior[key], key
assert a['chain'].split(' عن ')[1:] == ['مطرف','أبي إسحاق','أبي عبيدة']
assert 'من طريق مطرف' in a['following']
assert a['question'].startswith('قلت لعائشة')
assert all(x not in a['following'] for x in a['location'])
print('PASS: route, witness separation and hold invariants')
