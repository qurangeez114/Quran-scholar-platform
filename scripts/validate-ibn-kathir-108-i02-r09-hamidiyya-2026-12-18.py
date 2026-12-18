"""Supply FP43005 tqa1p.pdf and tqa8.pdf. Manual collation; no OCR."""
import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-hamidiyya-2026-12-18.json','ibn-kathir-108-i02-r09-azim-2026-12-18.json']]
for key in ('live','controls','status','route','bukhari','scan','folio'):
    assert a[key] == prior[key], key
t, k = a['azim'], a['key']
assert dict(t, witness_identity=None) == prior['azim']
assert k['anchor'] == t['witness_identity']+' ('+t['siglum']+')'
c = k['coverage']
assert t['siglum'] in c['sigla'] and t['notes']['6'] == 'زيادة من '+t['siglum']
assert c['range'][0] <= int(a['verse'].split(':')[0]) <= c['range'][1]
assert not k['manuscript_inspected'] and not t['live_edition_confirmed']
_, intro, volume = sys.argv
for source, filename, pages in [(k,intro,[36,41,42]),(t,volume,[500])]:
    pdf = Path(filename).resolve()
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == source['sha256']
    for page in pages:
        subprocess.run(['pdftoppm','-singlefile','-f',str(page),'-scale-to','1400','-png',str(pdf),'hamidiyya-'+str(page)],check=True)
print('PASS: both PDFs, witness key, surah range, prior controls')
