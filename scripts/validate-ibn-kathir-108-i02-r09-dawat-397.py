import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-dawat-397-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-musnad-281-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','scan','ending','boundary'):
    assert a[key] == prior[key], key
assert prior['opening'].endswith(a['opening'].replace('حدثنا','ثنا'))
assert a['comparison']==prior['source'] and not a['legacy_page_verified']
if len(sys.argv)==2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()==a['sha256']
    subprocess.run('pdftoppm -f 398 -l 398 -singlefile -scale-to 2000 -png'.split()+[sys.argv[1],'dawat397'],check=True)
print('PASS: parallel wording, section and holds')
