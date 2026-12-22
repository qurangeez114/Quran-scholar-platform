"""REST 108 entries and analysis JSON. In-memory preview only."""
import json, hashlib, sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-umar-camels-2026-12-22.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
p=d['proposal']
ar,en=rows[p['control']],rows[p['id']]
assert 'قَالَ عُمَرُ' in ar.split(p['anchor'])[1][:45]
left,right=en.split(p['before'])
assert p['anchor'] in left[-170:] and right.startswith(") `Umar said")
preview=left+p['after']+right
assert 'carrots' not in preview and 'like those of camels' in preview
assert preview.replace(p['after'],p['before'])==en
print('PASS')
