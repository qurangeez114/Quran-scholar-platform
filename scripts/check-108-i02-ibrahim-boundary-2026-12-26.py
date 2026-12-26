"""Inputs: REST S108 entries, analysis, KSU, Turki and Musnad excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-ibrahim-boundary-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.]','',s.replace('ى','ي')).split())
k,t,m=[norm(Path(f).read_text()) for f in sys.argv[3:]]
x,y,z=d['sources']
for s in (k,norm(rows[5261])):
    p=s.split('حدثنا بشر قال ثنا أحمد بن أبي سريج')[-1][:430]
    assert 'أبو أيوب العباس قال ثنا '+x['anchor']+' قال ثنا محمد' in p and 'أبو بكر' in p
assert 'أبو أيوب العباس قال ثنا '+y['anchor'] in t.split(y['boundary'])[1][:190]
assert 'أبو أيوب العباسي حدثنا '+y['anchor'] in norm(rows[48457])
assert z['anchor']+' أخبرنا '+y['anchor'] in m and 'أبي أيوب العباسي' in m
assert 'Abu Bakr' not in rows[11079]
print('PASS')
