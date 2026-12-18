"""Arguments: tqa8.pdf and 07_113021.pdf. Visual readings are manually transcribed."""
import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-azim-2026-12-18.json','ibn-kathir-108-i02-r09-bukhari-scope-2026-12-18.json']]
for key in ('live','controls','status','route','risala','bukhari','scan','folio'):
    assert a[key] == prior[key], key
t = a['azim']
assert t['normalized'] == prior['live']['normalized']
assert t['normalized'].replace('[عظيم] ', '') == t['jawzi_normalized'] == prior['bukhari']['answer']
assert t['notes']['6'] == 'زيادة من ' + t['siglum']
assert t['notes']['7'] == int(a['scan']['note4_bukhari'])
assert t['notes']['8'] == int(a['scan']['note5_kubra'])
assert not t['live_edition_confirmed'] and t['witness_identity'] is None
_, taybah, jawzi = sys.argv
for source, filename in [(t,taybah),(a['scan'],jawzi)]:
    pdf = Path(filename).resolve()
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == source['sha256']
    page = source['url'].split('#page=')[1]
    subprocess.run(['pdftoppm','-singlefile','-f',page,'-scale-to','1600','-png',str(pdf),'azim-'+page],check=True)
print('PASS: both PDFs, bracket alignment, note references and holds')
