"""REST entries, analysis, Albani 6985 p1086 and Tadhkira OCR."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-abbreviation-2026-12-27.json').read_text())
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
assert m.index('رجاله كلهم ثقات') < m.index('لا يصح إلى مالك') < m.index('لم يسق لفظه') < m.index('إذا جعلت') < m.index(a['anchor']) < m.index('تقوية الضعيف بنفسه')
assert k.index('لا أصل له') < k.index(b['anchor']) < k.index('أي سمع مثل')
s=norm(rows[48457]).split('قال السهيلي')[1].split('ثم قال البخاري')[0]
assert 'مالك بن مغول عن الشعبي عن مسروق عن عائشة عن النبي' in s
assert 'إذا جعلت' not in s and 'إن الله أعطاني' not in s
assert not re.search('Mighwal|Suhayli|Suhaili',rows[11079],re.I)
print('PASS')
