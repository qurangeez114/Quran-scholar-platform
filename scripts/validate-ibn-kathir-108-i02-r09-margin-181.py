"""Optional argument: directory containing numbered Maknoon PNGs."""
import hashlib, json, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-margin-181-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-risala-siglum-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan','margin407','margin409','report'):
    assert a[key] == prior[key], key
m=a['margin_context']
assert (m['end280']+' '+m['start281']).startswith(m['line'])
assert not (m['end280']+' '+m['firstLineExcerpt181']).startswith(m['line'])
assert m['report'] != a['report'] and m['verse'] != a['verse']
assert a['png_sha256']['407']==prior['sha256'][2]
if len(sys.argv)==2:
    for page,digest in a['png_sha256'].items():
        assert hashlib.sha256((Path(sys.argv[1])/(page+'.png')).read_bytes()).hexdigest()==digest
print('PASS: cross-page alignment, negative control and report separation')
