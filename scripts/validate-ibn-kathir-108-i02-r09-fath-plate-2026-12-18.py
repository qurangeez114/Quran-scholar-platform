"""Pass the downloaded fbssb08.pdf. Identity and extraction only; reading is visual."""
import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-fath-plate-2026-12-18.json','ibn-kathir-108-i02-r09-ma-2026-12-18.json']]
for key in ('live','controls','status','route','readings','fath','per_copy_725','positive_witness','folio'):
    assert a[key] == prior[key], key
p = a['plate']
pdf = Path(sys.argv[1]).resolve()
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == p['sha256']
assert prior['readings']['fath4965'] in p['anchor']
assert prior['readings']['nasai725'].rstrip('؟') not in p['anchor']
assert p['url'].endswith('#page='+str(p['page']))
subprocess.run(['pdftoppm','-singlefile','-f',str(p['page']),'-scale-to','2100','-x','360','-y','1690','-W','980','-H','240','-png',str(pdf),'fath-616-review'],check=True)
print('PASS: PDF identity, inherited controls; inspect fath-616-review.png')
