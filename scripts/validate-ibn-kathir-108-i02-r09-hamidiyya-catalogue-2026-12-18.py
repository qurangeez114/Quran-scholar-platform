"""Pass Hum&Lala.pdf. Render for manual collation; no OCR or manuscript authentication."""
import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-hamidiyya-catalogue-2026-12-18.json','ibn-kathir-108-i02-r09-hamidiyya-specimen-2026-12-18.json']]
for key in ('live','controls','status','route','azim','key','lead','specimen'):
    assert a[key] == prior[key], key
c = a['catalogue']
assert not a['lead']['same_copy_verified'] and a['key']['shelfmark'] is None
assert [(v['number'], v['volume']) for v in c['volumes']] == [(41,1),(42,2)]
assert c['other_copy']['number'] == 43 and c['page'] == 4
pdf = Path(sys.argv[1]).resolve()
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == c['sha256']
for page in [1,c['page']]:
    subprocess.run(['pdftoppm','-singlefile','-f',str(page),'-scale-to','1600','-png',str(pdf),'catalogue-'+str(page)],check=True)
print('PASS: PDF and unresolved identification')
