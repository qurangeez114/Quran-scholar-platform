"""Pass Sura 108 REST GET exports for entries and accuracy analysis, respectively, then Ibn Majah 4334 and Tirmidhi 3361 Arabic plain text."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-fudayl-2026-12-27.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
m,h=[re.sub('[ً-ْ]','',Path(p).read_text()) for p in sys.argv[3:]]
for s,c in zip([m,h,k],d['comparison']):
    assert all(a in s for a in c['anchors'])
for s in [m,h]:
    assert all(x in s for x in ['محمد بن فضيل','عطاء بن السائب','محارب بن دثار','رسول الله','المسك','العسل'])
    assert 'اللبن' not in s
assert 'حسن صحيح' in h
assert 'whiter than milk and sweeter than honey.) This Hadith was recorded in this manner by At-Tirmidhi, Ibn Majah' in r[11079]
print('PASS')
