"""REST entries, analysis, Arabic Bayhaqi 129, Tayalisi 2045 and indexed 1933 respectively."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-tayalisi-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b,c=[' '.join(re.sub('[ً-ْ،:]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
assert '١٢٩' in a and '٢٠٤٥' in b and '[1933]' in c
for s in (a,b,c):
    assert s.index('أبو عوانة') < s.index('هو الخير الكثير') < s.index('أين يقع رأي ابن عباس') < s.index('حدثنا عبد الله بن عمر') < s.index('قال لنا رسول الله') < s.index('من الثلج')
    assert 'صدق ابن عباس' not in s
assert 'الكوثر فصل قال لنا' in a and 'الدرر والياقوت' in a
assert 'فصل' not in b and 'الدر والياقوت' in b
assert 'ورقاء قال ... وقال عطاء' in k and 'runs over pearls. Its water is whiter than milk' in r[11079]
print('PASS')
