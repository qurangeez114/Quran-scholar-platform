"""Pass a directory containing 1.png, 281.png and 381.png from base."""
import hashlib, json, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-maknoon-plates-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-dawat-397-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan'):
    assert a[key] == prior[key], key
assert prior['ending'].endswith(a['ending'])
assert a['locator']=='6:281' and a['legacy']=='6:381' and not a['legacy_page_verified']
assert set(a['png_sha256'])=={'1','281','381'}
if len(sys.argv)==2:
    for page,digest in a['png_sha256'].items():
        assert hashlib.sha256((Path(sys.argv[1])/(page+'.png')).read_bytes()).hexdigest()==digest
    print('PASS: three plate digests')
print('PASS: locator separation, wording and holds')
