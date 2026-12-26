"""Inputs: S108 REST entries, analysis, Risala and Tirmidhi Arabic excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-13475-13485-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.】]|【[0-9]+†','',s).split())
a,t=[norm(Path(f).read_text()) for f in sys.argv[3:]]
for item,num in zip(d['sources'][0]['reports'],['١٣٤٧٥','١٣٤٨٥']):
    p=a.split(num+' - ')[1].split('الحواشي')[0].split('####')[0]
    assert item['anchor'] in p and 'عن أبيه عن أنس بن مالك' in p
    if item['speaker']:
        assert 'قال '+item['speaker'] in p and 'إبراهيم بن سعد' in p
    else:
        assert 'أبو بكر' not in p and 'عمر' not in p
assert 'عبد الله بن مسلمة' in t and 'قال عمر' in t
for k,name in [(48457,'سعد'),(5261,'مسعدة')]:
    s=norm(rows[k])
    assert 'إبراهيم بن '+name in s[:s.index('أبو بكر')][-350:]
assert 'Abu Bakr' not in rows[11079]
print('PASS')
