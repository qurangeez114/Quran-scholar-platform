"""Pass Sura 108 REST GET exports for entries and accuracy analysis, respectively, then Risala 5355 with note 3 and vol 7 5355 text."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-warqa-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b=[re.sub('[ً-ْ]','',Path(p).read_text()) for p in sys.argv[3:]]
for s,x in zip([a,b],d['ahmad']):
    assert x['anchor'] in s and 'أخبرنا ورقاء' in s and 'قال لنا رسول الله' in s
    assert 'اللؤلؤ' in s and 'اللبن' in s
assert 'وهذا إسناد فيه ضعف' in a and 'وهو ابن السائب' in a
assert 'حدثنا ورقاء قال ... وقال عطاء [بن السائب] عن محارب' in ' '.join(k.split())
assert 'runs over pearls. Its water is whiter than milk' in r[11079]
print('PASS')
