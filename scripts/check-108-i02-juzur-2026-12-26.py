"""Inputs: REST S108 entries, analysis, Tuhfa p212 and Tirmidhi 2542 text."""
import json, hashlib, sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-juzur-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
p=d['proposal']
s=rows[p['id']]
assert p['arabic'] in rows[48457] and p['arabic'] in s
assert s.count(p['before'])==1 and s.index(p['arabic'])<s.index(p['before'])<s.index(chr(96)+'Umar said',s.index(p['before']))
candidate=s.replace(p['before'],p['after'])
assert candidate.count(p['after'])==1 and 'carrots' not in candidate
assert candidate.replace(p['after'],p['before'])==s
for source,path in zip(d['sources'],sys.argv[3:],strict=True):
    assert source['anchor'] in Path(path).read_text()
assert d['sources'][1]['anchor'] in p['after']
print('PASS')
