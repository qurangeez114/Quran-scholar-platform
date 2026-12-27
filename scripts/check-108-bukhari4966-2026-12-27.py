"""REST entries, analysis, Bukhari Arabic 4966 and 6578, Ibn Kathir p500 with notes."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-bukhari4966-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:‏]','',re.sub('【[0-9]+†|】','',s)).split())
a,b,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
for src,s in zip(d['sources'],[a,b,k]):
    assert src['anchor'] in s
assert 'فإن الناس' in a and 'الخير الكثير' not in a
assert b.index('الخير الكثير') < b.index('قال أبو بشر قلت')
for s in [k,norm(rows[48457])]:
    x=s.split('حدثنا يعقوب بن إبراهيم حدثنا هشيم أخبرنا أبو بشر')[1]
    assert x.index('هو الخير الذي') < x.index('قال أبو بشر قلت لسعيد بن جبير فإن ناسا') < x.index('فقال سعيد النهر') < x.index('وعطاء بن السائب') < x.index('الخير الكثير') < x.index('[وقال الثوري') < x.index('وهذا التفسير')
assert '٤٩٦٦' in k and '٦٥٧٨' in k
e=rows[11079].split('It is the good which Allah gave')[1].split('This explanation includes')[0]
assert e.index('Abu Bishr said') < e.index('Sa`id replied') < e.index('part of the goodness') < e.index('Al-Bukhari also') < e.index('abundant goodness')
assert 'Thawri' not in e
print('PASS')
