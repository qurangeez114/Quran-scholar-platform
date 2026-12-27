"""REST entries, analysis, Uqayli 1663 through next heading and Dorar 4:104 excerpt."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-uqayli-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:]','',s).split())
m,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a,b=d['sources']
entry=m.split('١٦٦٣ -')[1].split('١٦٦٤ -')[0]
assert '١٦٦٤ -' in m and entry.rstrip().endswith('ذكرني» '+a['verdict'])
for s in [entry,k]:
    assert s.index(b['anchor']) < s.index(a['anchor']) < s.index(a['verdict'])
    assert 'عائشة' not in s and 'الكوثر' not in s
for key in [48457,5261]:
    s=norm(rows[key])
    assert 'خرير الكوثر' in s and a['anchor'] not in s
assert not re.search('ringing|Abu Rafi',rows[11079],re.I)
print('PASS')
