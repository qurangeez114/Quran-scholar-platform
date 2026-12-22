"""Inputs: REST 108 entries (id,content), analysis IDs, HadithWeb 12190 Arabic text."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-humayd-water-2026-12-21.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
a=d['alignment']
src=d['sources'][-1]
s=Path(sys.argv[3]).read_text()
def norm(t):
    return ' '.join(re.sub('[ً-ْ،]','',t).split())
assert '12190' in s and src['chain'] in norm(s)
span=a['anchor']+' '+src['phrase']
assert norm(span) in norm(s)
for k in (48457,11079):
    before,after=rows[k].split(span)
    assert 'مِسْكٌ أَذْفَرُ' in after[:40]
assert a['english'] in after.split('»',1)[1][:170]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
print('PASS')
