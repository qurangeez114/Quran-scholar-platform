"""Pass the source PDF to reproduce the visual check in note5.png."""
import hashlib, json, subprocess, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-note5-digits-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-pearl-variant-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy','page'):
    assert a[key] == prior[key], key
s = a['scan']
assert ':'.join(str(int(n)) for n in s['note5_musnad']) == a['legacy']
assert (int(s['note4_bukhari']), int(s['note5_kubra'])) == (4965,11705)
assert not a['legacy_page_verified']
if len(sys.argv) == 2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == s['sha256']
    subprocess.run('pdftoppm -f 670 -l 670 -singlefile -scale-to 3200 -x 200 -y 2720 -W 1800 -H 150 -png'.split() + [sys.argv[1], 'note5'], check=True)
print('PASS: reference separation and holds')
