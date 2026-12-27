"""Supply entries, analysis and Hannad #141 text."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-hannad141-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.«»]','',s).split())
a=d['sources'][0]['anchor']
assert a in norm(Path(sys.argv[3]).read_text())
assert 'أبو كريب '+a in norm(rows[48457])
t=norm(rows[5261])
assert t.index('عن مجاهد عن رجل عن عائشة') < t.index('قال ثنا '+a[6:])
assert not re.search(r'finger|\bears?\b',rows[11079],re.I)
print('PASS')
