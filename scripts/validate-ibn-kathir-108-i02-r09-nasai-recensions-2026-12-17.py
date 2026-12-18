import json
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-nasai-recensions-2026-12-17.json','ibn-kathir-108-i02-r09-mizzi-neighbors-2026-12-17.json']]
for key in ('live','controls','status','route','index','index_note','positive_witness','following'):
    assert a[key] == prior[key], key
assert a['per_copy_725'] == {'الأصل':None,'ح':None}
assert a['transmission_name'] is None
assert not any(name in a['printed_start'] for name in a['witnesses'].values())
assert 'أسباط' in a['printed_start'] and 'مطرف' in a['printed_start'].replace('ّ','')
assert str(prior['entries'][0]['id']) in a['locator']
print('PASS: recension boundaries and prior controls')
