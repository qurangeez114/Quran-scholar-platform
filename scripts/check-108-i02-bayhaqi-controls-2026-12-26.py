"""Inputs: REST S108 entries, analysis, Turki and Bayhaqi excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-bayhaqi-controls-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.]','',s).split())
t,b=[norm(Path(f).read_text()) for f in sys.argv[3:]]
def report(n):
    return b.split(str(n)+' - ',1)[1].split(str(n+1)+' - ',1)[0]
for ref,num,name in d['route_controls']:
    ar=str(ref).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
    assert name in t.split('البعث ('+ar+')')[1][:45]
    assert name in report(num) and ref-num==9
assert 'البعث (١٣٢) من طريق أبى أيوب' in t
anchor=d['sources'][1]['anchor']
assert anchor in report(122) and 'فقال أبو بكر' in report(122)
p=report(132-9)
assert anchor not in p and 'يونس بن بكير' in p and 'فقال عمر بن الخطاب' in p
print('PASS')
