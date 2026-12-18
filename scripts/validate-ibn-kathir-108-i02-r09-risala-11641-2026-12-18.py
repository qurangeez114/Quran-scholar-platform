"""Pass waq51186/snk10.pdf. Manual anchor comparison and scan extraction."""
import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-risala-11641-2026-12-18.json','ibn-kathir-108-i02-r09-kubra-11705-2026-12-18.json']]
for key in ('live','controls','status','route','readings','nasai_plate','plate','kubra','scan','folio'):
    assert a[key] == prior[key], key
r, k = a['risala'], prior['kubra']
pdf = Path(sys.argv[1]).resolve()
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == r['sha256']
assert r['number'] == 11641 and r['number'] != r['collision']['number'] == k['number']
assert r['chain'].replace('أخبرنا ', 'أنا ').replace('حدثنا ', 'نا ') == k['chain']
assert (r['opening'], r['answer']) == (k['opening'], k['answer'])
assert r['tuhfa'] == prior['index'] and r['note4']['ahmad'] == prior['report']
assert r['note4']['bukhari'] == int(prior['scan']['note4_bukhari'])
for page in [346, *r['collision']['pages']]:
    subprocess.run(['pdftoppm','-singlefile','-f',str(page),'-scale-to','1500','-png',str(pdf),f'risala-{page}'],check=True)
print('PASS: PDF, numbering collision, anchors, references and holds')
