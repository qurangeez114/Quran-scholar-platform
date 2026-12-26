"""Offline REST 108 entries and analysis. No writes."""
import json, hashlib, sys, itertools
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'data/tafsir/staging'
d,c,u=[json.loads((root/f).read_text()) for f in ["108-i02-umar-comparative-2026-12-25.json","108-i02-umar-camels-2026-12-22.json","108-i02-umar-naima-2026-12-22.json"]]
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
for k,r in d['readings'].items():
    assert r in rows[int(k)].split('كَأَعْنَاقِ الْجُزُر')[1][:350]
en=rows[11079]
assert d['proposal']['before'] in en.split(d['readings']['11079'])[1][:110]
results=set()
for order in itertools.permutations([d['proposal'],c['proposal'],u['proposal']]):
    t=en
    for p in order:
        assert t.count(p['before'])==1
        t=t.replace(p['before'],p['after'])
    results.add(t)
    for p in reversed(order):
        t=t.replace(p['after'],p['before'])
    assert t==en
assert len(results)==1
print('PASS')
