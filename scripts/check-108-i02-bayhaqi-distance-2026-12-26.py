"""Inputs: REST S108 entries, analysis, Bayhaqi 121–124, Turki 24:687."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-bayhaqi-distance-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.]','',s).split())
b,t=[norm(Path(f).read_text()) for f in sys.argv[3:]]
p,q,r=[b.split(str(i)+' - ')[1].split(str(i+1)+' - ')[0] for i in range(121,124)]
assert 'قدر حوضي كما بين أيلة وصنعاء' in p
assert q.index('فقال أبو بكر') < q.index('الدراوردي') < q.index(d['sources'][1]['variant']) < q.index('عن جعفر بن عمرو')
assert 'حدثني جعفر بن عمرو' in r and 'سمعت أنس' in r
assert r.index(d['sources'][1]['distance']) < r.index('فقال عمر بن الخطاب')
for s in [norm(rows[5261]),norm(rows[48457]),t]:
    assert 'مثل أعناق الجزر' in s and 'أبو بكر' in s.split('مثل أعناق الجزر')[1][:35]
for i in (5261,48457):
    assert not re.search('صنعاء|أيلة',norm(rows[i]))
assert 'Abu Bakr' not in rows[11079]
print('PASS')
