import hashlib, json, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-asbat-boundary-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-margin-181-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan','report'):
    assert a[key] == prior[key], key
def matches(chain):
    return chain[1] in a['following'] and chain[2:4] == ['أبو إسحاق السبيعي','أبو عبيدة بن عبد الله']
t, p = a['target']['chain'], a['adjacent']['chain']
assert t[::4] == p[::4] and a['target']['id']==a['report']
assert matches(t) and not matches(p)
for i in (1,2,3):
    assert not matches(t[:i]+[p[i]]+t[i+1:])
assert a['plates'][0]['sha256']==prior['png_sha256']['281']
if len(sys.argv)==2:
    for plate in a['plates']:
        path = Path(sys.argv[1])/Path(plate['url']).name
        assert hashlib.sha256(path.read_bytes()).hexdigest()==plate['sha256']
print('PASS: report selection, three mixed chains rejected, holds preserved')
