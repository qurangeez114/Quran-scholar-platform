"""REST entries, analysis, Turki 24:689 and 682 reports then Ibn Kathir p501 n4 text."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ulayya-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.ـ]','',s.replace('ى','ي')).split())
long,short,quote=[norm(Path(p).read_text()) for p in sys.argv[3:]]
w=d['dialogue']
for s in (long,quote,norm(t),norm(k)):
    part=s.split('ابن علية')[-1].split('الدر والياقوت')[0]
    assert part.index('قال لي محارب بن دثار') < part.index('قلت حدثنا عن ابن عباس') < part.index(w['reply']) < part.index(w['pivot']) < part.index('قال رسول الله') < part.index('الكوثر نهر في الجنة')
assert short.endswith('فقال صدق والله') and w['pivot'] not in short
assert 'At-Tirmidhi said, "Hasan Sahih." Then Allah says,' in r[11079]
print('PASS')
