"""Pass tqa1p.pdf. Extract comparison pages, not a 108:1 facsimile."""
import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-hamidiyya-specimen-2026-12-18.json','ibn-kathir-108-i02-r09-hamidiyya-2026-12-18.json']]
for key in ('live','controls','status','route','azim','key'):
    assert a[key] == prior[key], key
s = a['specimen']
assert a['azim']['siglum'] in s['caption'] and s['following_siglum'] != a['azim']['siglum']
assert not a['lead']['same_copy_verified'] and a['key']['shelfmark'] is None
assert s['target_folio'] is None and not a['key']['manuscript_inspected']
pdf = Path(sys.argv[1]).resolve()
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == a['key']['sha256']
for page in [36,s['page'],s['page']+1]:
    subprocess.run(['pdftoppm','-singlefile','-f',str(page),'-scale-to','1400','-png',str(pdf),'specimen-'+str(page)],check=True)
print('PASS: PDF, specimen boundary and unresolved identification')
