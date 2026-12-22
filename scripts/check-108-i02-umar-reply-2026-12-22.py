"""REST entries and analysis for 108, then Dorar Nasai 11703 and Ahmad 13330 excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-umar-reply-2026-12-22.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
for k,r in d['readings'].items():
    assert r in rows[int(k)].split('كَأَعْنَاقِ الْجُزُر')[1][:350]
assert 'عبد الله بن مسلم بن شهاب، عن أنس' in re.sub('[ً-ْ]','',rows[48457]).split('أبو سلمة الخزاعي')[1][:160]
assert 'The one who eats them' in rows[11079].split(d['readings']['11079'])[1][:55]
n,a=Path(sys.argv[3]).read_text().split('13330-')
assert '11703-' in n and 'يا عمر' not in n
for t,src in zip((a,n),d['sources']):
    assert src['anchor'] in t and 'عبد الله بن مسلم، عن ابن شهاب، عن أنس' in t
print('PASS')
