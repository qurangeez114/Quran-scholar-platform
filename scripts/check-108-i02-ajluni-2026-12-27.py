"""Supply REST entries, analysis and two Ajluni excerpts in source order."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-ajluni-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:]','',s).split())
assert len(sys.argv)==5
for f in sys.argv[3:]:
    s=norm(Path(f).read_text())
    pos=0
    for phrase in ['ونحوه ما عزاه السهيلي','للدارقطني عن عائشة','ابن جرير','عن عائشة من قولها','خرير نهر الكوثر',d['sources'][0]['anchor'],'الرفع ما رواه الدارقطني','سمعت خرير الكوثر','قال ابن كثير']:
        pos=s.index(phrase,pos)+len(phrase)
a=norm(rows[48457])
assert a.index('وهذا منقطع بين ابن أبي نجيح وعائشة') < a.index('يسمع نظير ذلك') < a.index('قال السهيلي')
assert 'من أحب أن يسمع خرير الكوثر فليجعل' in norm(rows[5261])
assert not re.search('Mighwal|Suhayli|Suhaili',rows[11079],re.I)
print('PASS')
