import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-preface-citations-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-note5-digits-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan'):
    assert a[key] == prior[key], key
assert list(map(int,a['preface']['digits'])) == [39,36,23814]
assert a['selected_imprint'] is None and not a['legacy_page_verified']
if len(sys.argv)==2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()==a['preface']['sha256']
    subprocess.run('pdftoppm -f 18 -l 18 -singlefile -scale-to 2300 -x 100 -y 1970 -W 1300 -H 235 -png'.split()+[sys.argv[1],'example4'],check=True)
print('PASS: citation separation and holds')
