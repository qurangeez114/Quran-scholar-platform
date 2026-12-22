"""REST entries and analysis arrays, then JSON URL -> Arabic report opening."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-muslim-routes-2026-12-21.json').read_text())
data,analysis,reports=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
def norm(t):
    return ' '.join(re.sub('[ً-ْ،؟.:ـ]','',t).split())
a=d['alignment']
ar=norm(rows[48457]).split('خيام اللؤلؤ',1)[1].split('وقال ابن جرير',1)[0]
assert 'ومسلم من حديث '+a['chain'] in ar
assert a['english'] in rows[11079].split('In their version Anas said,')[1].split('Ahmad recorded')[0]
matches=[]
for r in d['routes']:
    s=norm(reports[r['url']])
    assert r['anchor'] in s,r['url']
    if 'شيبان حدثنا قتادة عن أنس' in s:
        matches.append(r['url'])
assert matches==['https://sunnah.com/bukhari:4964']
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
print('PASS')
