"""REST 108 entries and analysis; no writes."""
import json, hashlib, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'data/tafsir/staging'
d,prior=[json.loads((root/f).read_text()) for f in ['108-i02-umar-naima-2026-12-22.json','108-i02-umar-camels-2026-12-22.json']]
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
p,q=d['proposal'],prior['proposal']
ar,en=rows[p['control']],rows[p['id']]
assert p['anchor'] in ar.split(q['anchor'])[1][:110]
assert 'أَكْلُهَا' in ar.split(p['anchor'])[1][:40]
left,right=en.split(p['before'])
assert left.endswith('`Umar said, "O Messenger of Allah! ')
assert 'آكِلُهَا' in right[:60]
def swap(s,item):
    assert s.count(item['before'])==1
    return s.replace(item['before'],item['after'])
preview=swap(en,p)
assert preview.endswith(right) and preview.replace(p['after'],p['before'])==en
assert swap(preview,q)==swap(swap(en,q),p)
print('PASS')
