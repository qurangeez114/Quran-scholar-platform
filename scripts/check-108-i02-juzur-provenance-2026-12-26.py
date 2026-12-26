"""Inputs: REST S108 entries, analysis and three English excerpts in source order."""
import json, hashlib, sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-juzur-provenance-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
p=d['proposal']
assert p['arabic'] in rows[48457] and p['arabic'] in rows[11079]
assert rows[11079].count(p['before'])==1 and '3:220' not in rows[11079]
for src,path in zip(d['sources'][-3:],sys.argv[3:],strict=True):
    s=Path(path).read_text()
    tail=s.split(p['before'],1)[1]
    assert 'Umar' in tail[:60]
    if 'note' in src:
        mark=src['note'].split()[0]
        assert 'Ahmad recorded from Anas' in s.split(p['before'])[0]
        assert tail.index('The one who eats them') < tail.index(mark) < tail.index(src['note'])
print('PASS')
