"""REST entries, analysis, Maymana pp288-289 and Khusht entry 70."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-sakhawi-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،:]','',s).split())
m,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a,b=d['sources']
for s in (m,k):
    assert s.index('عن عائشة مرفوعا') < s.index('وهو عند ابن جرير') < s.index('عن عائشة من قولها') < s.index(a['anchor']) < s.index('عن رجل') < s.index('ولا يثبت')
assert a['editor'] in m and b['anchor'] in k
s=norm(rows[48457])
assert s.index('وهذا منقطع بين ابن أبي نجيح وعائشة') < s.index('قال السهيلي') < s.index('ورواه الدارقطني مرفوعا')
assert 'عن عائشة قالت من أحب أن يسمع خرير الكوثر' in norm(rows[5261])
assert not re.search('Mighwal|Suhayli|Suhaili',rows[11079],re.I)
print('PASS')
