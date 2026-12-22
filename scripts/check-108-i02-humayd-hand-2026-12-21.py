"""Pass JSON REST exports for sura 108 entries (id,content) and analysis (id)."""
import json, hashlib, sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-humayd-hand-2026-12-21.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
a=d['alignment']
prefix,tail=rows[a['arabic']].split(a['anchor'])
assert 'عَنْ حُمَيْدٍ، عَنْ أَنَسٍ' in prefix[-250:]
_,tail=rows[a['bilingual']].split(a['anchor'])
assert tail.startswith(' إِلَى مَا يَجْرِي') and a['english'] in tail.split('»',1)[1][:160]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
print('PASS')
