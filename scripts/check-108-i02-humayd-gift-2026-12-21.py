"""REST 108 entries (id,content), analysis IDs, single reports HadithWeb 12190 and Wikisource 11570."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-humayd-gift-2026-12-21.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
a=d['alignment']
def norm(t):
    return ' '.join(re.sub('[ً-ْ،؟.:]','',t).split())
for k,end in [(48457,'"'),(11079,'»')]:
    tail=rows[k].split(a['anchor'])[1]
    ar,en=tail.split(end,1)
    assert norm(ar).endswith('يا جبريل قال '+a['short']+' عز وجل')
assert a['english'] in en[:370]
x,y=sys.argv[3:]
for f,num in [(x,'12190'),(y,'11570')]:
    t=norm(Path(f).read_text())
    assert num in t and 'ابن أبي عدي عن حميد عن أنس' in t and norm(a['anchor']) in t
    assert t.endswith('يا جبريل قال '+a['short'])
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
print('PASS')
