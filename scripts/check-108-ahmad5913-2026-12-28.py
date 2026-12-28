"""Pass REST entries, analysis, then Arabic 5355 and 5913 report bodies without notes or markup."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ahmad5913-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b=[' '.join(re.sub('[ً-ْ،:]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
assert all(x in b for x in d['parallel']['anchors'])
assert b.index('قال ابن عباس') < b.index('سمعت ابن عمر') < b.index('قال رسول الله') < b.index('صدق ابن عباس')
assert 'وأشد بياضا من اللبن وأبرد من الثلج' in b
assert 'وقال عطاء عن محارب' in a and 'اللؤلؤ' in a and 'أبرد' not in a
assert 'ورقاء قال ... وقال عطاء' in k and 'أبرد من الثلج' not in k
assert 'runs over pearls. Its water is whiter than milk' in r[11079]
print('PASS')
