import json
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-nasai-lacuna-2026-12-17.json','ibn-kathir-108-i02-r09-nasai-recensions-2026-12-17.json']]
for key in ('live','controls','status','route','index','index_note','positive_witness','following','witnesses'):
    assert a[key] == prior[key], key
gap = a['terminal_gap']
assert gap['start'] == int(a['anchor'].split(')')[0].split()[-1]) == 621
assert gap['start'] <= a['target'] == 725 <= gap['end'] == 735
assert gap['copy'] == 'ح' and a['per_copy_725'][gap['copy']] == 'lost section per editors'
assert a['per_copy_725']['الأصل'] is None and a['transmission_name'] is None
print('PASS: lacuna coverage and inherited holds')
