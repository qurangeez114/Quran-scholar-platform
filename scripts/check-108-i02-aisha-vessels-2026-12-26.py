"""Inputs: S108 REST entries, analysis, Bayhaqi 123–124 and Bukhari 4965."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-aisha-vessels-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.】]|【[0-9]+†','',s).split())
b,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
x,y=d['sources']
p,q=b.split('124 - ',1)
assert x['anas'] in p.split('123 - ')[1]
assert x['aisha'] in q.split('رواه البخاري')[0] and 'سألت عائشة' in q[:350]
for s in (k,norm(rows[48457])):
    assert y['anchor'] in s.split('خالد بن يزيد الكاهلي')[1][:350]
assert 'عليه من الآنية عدد نجوم السماء' in norm(rows[5261]).split('وكيع عن إسرائيل')[1][:200]
assert rows[11079].count('stars')==1 and 'Day of Judgement. Its containers are as numerous as the stars' in rows[11079]
print('PASS')
