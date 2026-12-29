"""REST entries, analysis, Ibn Kathir p500 and Dorar 4966 Arabic excerpts."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-formula-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
def norm(s):
    return ' '.join(re.sub('[ً-ْ،]','',s).split())
i,b=[norm(Path(p).read_text()) for p in sys.argv[3:]]
u=d['formula']
for s in (i,norm(k)):
    assert s.index(u['tafsir']) < s.index('فإن ناسا يزعمون') < s.index('عن أبي بشر وعطاء بن السائب')
assert i.index('إياه. (٤)') < i.index('الخير الكثير. (٥)') < i.index('(٤) صحيح البخاري برقم (٤٩٦٦)') < i.index('(٥) صحيح البخاري برقم (٦٥٧٨)')
assert '4966 - '+u['bukhari'] in b and 'فإن الناس يزعمون' in b
assert 'Abu Bishr said' in r[11079] and 'Hushaym' not in r[11079]
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
