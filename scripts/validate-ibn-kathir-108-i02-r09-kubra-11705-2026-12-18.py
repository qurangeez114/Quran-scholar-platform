"""Pass fp4047_202503/06_4052.pdf. Transcriptions are manual."""
import hashlib, json, re, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-kubra-11705-2026-12-18.json','ibn-kathir-108-i02-r09-nasai-plate-2026-12-18.json']]
for key in ('live','controls','status','route','readings','nasai_plate','plate','scan','folio'):
    assert a[key] == prior[key], key
k = a['kubra']
pdf = Path(sys.argv[1]).resolve()
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == k['sha256']
assert int(prior['scan']['note5_kubra']) == k['number'] == 11705
def clean(s):
    return re.sub(r'[\s،:؟]', '', s)
for field in ('chain','opening'):
    assert clean(k[field]) == clean(prior['nasai_plate'][field+'_normalized'])
assert clean(k['answer']).startswith(clean(prior['answer']))
assert prior['readings']['fath4965'] not in k['opening'] and not k['independent_route']
subprocess.run(['pdftoppm','-singlefile','-f','523','-scale-to','1600','-png',str(pdf),'kubra-523'],check=True)
print('PASS: PDF identity, locator, normalized anchors and inherited holds')
