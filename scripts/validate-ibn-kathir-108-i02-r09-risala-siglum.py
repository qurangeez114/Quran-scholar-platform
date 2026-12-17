import hashlib, json, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-risala-siglum-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-maknoon-plates-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan'):
    assert a[key] == prior[key], key
assert prior['ending'].split()[-2] == a['variant'] != a['lemma']
assert len({prior['locator'],a['legacy'],a['margin407']})==3 and a['margin409'] is None
if len(sys.argv)>1:
    assert len(sys.argv)==4
    assert [hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in sys.argv[1:]]==a['sha256']
print('PASS: reading and pagination boundaries')
