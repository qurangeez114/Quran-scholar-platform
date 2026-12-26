"""Inputs: S108 REST entries, analysis, Risala 21:136 and 139 as one transcription."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-13480-number-2026-12-25.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
for k,s in d['readings'].items():
    assert s in rows[int(k)]
assert 'The one who eats them' in rows[11079]
s=Path(sys.argv[3]).read_text().replace('】','')
a=s.split('١٣٤٨٠ -')[1].split('الحواشي')[0]
b=s.split('١٣٤٨٤ -')[1].split('الحواشي')[0]
assert d['sources'][-1]['reply'] in a and 'آكِلُهَا' in b
assert 'يَا عُمَر' not in a+b and 'عُمَرُ بْنُ الْخَطَّابِ' in a
assert 'أن أباه' in s and 'أن أخاه' in s
print('PASS')
