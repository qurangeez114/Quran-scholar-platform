import json
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-fath-2026-12-18.json','ibn-kathir-108-i02-r09-nasai-boundary-2026-12-17.json']]
for key in ('live','controls','status','route','index','terminal_gap','per_copy_725','positive_witness','following','folio'):
    assert a[key] == prior[key], key
quoted, gloss = a['fath']['excerpt'].split('انتهى')
assert prior['answer'] in quoted and prior['commentary'] not in quoted
assert prior['commentary'] in gloss and 'أو المراد أعدلها' in gloss
assert a['fath']['recension'] is None and not a['fath']['cited_8_732_verified']
print('PASS: quotation boundary and inherited holds')
