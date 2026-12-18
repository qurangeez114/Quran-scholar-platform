"""Pass FP3992 volume II. Extracts review images; no automated OCR claim."""
import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-nasai-plate-2026-12-18.json','ibn-kathir-108-i02-r09-fath-plate-2026-12-18.json']]
for key in ('live','controls','status','route','readings','fath','per_copy_725','positive_witness','folio','plate'):
    assert a[key] == prior[key], key
p = a['nasai_plate']
pdf = Path(sys.argv[1]).resolve()
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == p['sha256']
opening = p['opening_normalized'].replace(' ؟','؟')
assert prior['readings']['nasai725'] in opening and prior['readings']['fath4965'] not in opening
assert p['chain_normalized'].endswith('أبي عبيدة قال') and opening.startswith('قلت لعائشة')
assert str(a['index']) in p['apparatus'] and a['pages']==[558,559]
for page in a['pages']:
    subprocess.run(['pdftoppm','-singlefile','-f',str(page),'-scale-to','1600','-png',str(pdf),f'nasai-{page}'],check=True)
print('PASS: PDF identity, report boundary, divergent readings and holds')
