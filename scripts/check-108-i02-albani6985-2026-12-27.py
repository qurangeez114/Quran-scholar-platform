"""REST entries, analysis, Albani 6985 opening and Nihaya خرر excerpt."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-albani6985-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:]','',s).split())
m,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a,b=d['sources']
assert m.index('6985') < m.index('منكر') < m.index('موقوفا عليها') < m.index('عن مجاهد عن رجل عنها') < m.index(a['anchor'])
assert k.index('حديث ابن عباس') < k.index('سمع خرير الكوثر') < k.index(b['anchor'])
t=norm(rows[5261])
assert t.index('عن مجاهد عن رجل عن عائشة') < t.index('عن عائشة قالت من أحب أن يسمع خرير الكوثر')
s=norm(rows[48457])
assert s.index('وهذا منقطع بين ابن أبي نجيح وعائشة') < s.index('يسمع نظير ذلك') < s.index('قال السهيلي')
assert not re.search('Mighwal|Suhayli|Suhaili',rows[11079],re.I)
print('PASS')
