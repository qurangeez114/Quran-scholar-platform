"""REST entries and analysis, Arabic 326 alone, then Ahmad 5913 with note 2."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-nuaym326-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b=[' '.join(re.sub('[ً-ْ،:]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
w=d['nuaym']
assert w['printed'] in a and w['risala_emendation'] not in a
assert w['end'] in a and 'صدق ابن عباس' not in a and w['closing_speaker'] is None
assert 'وأشد بياضا من الثلج' in a and 'وأبرد من الثلج' in b
assert 'صدق ابن عباس' in b and w['risala_emendation'] in b and w['printed'] in b
assert 'ورقاء قال ... وقال عطاء' in k and 'runs over pearls. Its water is whiter than milk' in r[11079]
print('PASS')
