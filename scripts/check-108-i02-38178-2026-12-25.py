"""Inputs: S108 REST entries, analysis and Mu'jam text."""
import json, hashlib, sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-38178-2026-12-25.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
s=Path(sys.argv[3]).read_text()
a=d['sources'][-1]['anchor']
assert a in s.split('3140 - [38178]')[1].split('3272 - [38178]')[0]
assert 'الصواب - عبد الله، أخو ابن شهاب' in s
assert a not in rows[5261] and 'عمر بن عثمان بن عبد الرحمن' in rows[5261]
print('PASS')
