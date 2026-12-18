import json, re
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-nasai-725-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-asbat-boundary-2026-12-17.json').read_text())
k = json.loads((stage / 'ibn-kathir-108-i02-r09-nasai-11705-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan','report'):
    assert a[key] == prior[key], key
def norm(s):
    return ' '.join(re.sub('[ً-ٟ،]', '', s).split())
def match(chain,question,location,end):
    return (norm(chain)==k['chain'] and norm(question)==k['question']
            and list(map(norm,location))==k['location'] and norm(end)=='حافتاه در مجوف')
parts=[a[x] for x in ('chain558','question559','location559','ending559')]
assert match(*parts) and a['comparison']==k['source']
for extra in [*a['notes558'],'[٧٢٦] أنا هناد بن السري','دخلت الجنة']:
    assert not match(*parts[:3],parts[3]+' '+extra)
assert not match(*parts[:3], 'حافتاه درة مجوف')
print('PASS: Kubra alignment; editorial, adjacent and singular readings excluded')
