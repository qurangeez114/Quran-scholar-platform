"""REST entries, analysis, Hannad 140-141 and Turki 24:683 with n3."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-hannad140-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.﴿﴾()«»]','',s).split())
h,t=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a,b=d['sources']
via=' عن عطاء بن السائب عن سعيد بن جبير عن ابن عباس'
short=via+' قال الكوثر الخير الكثير'
report,following=h.split('١٤١ -')
assert '١٤٠ - '+a['anchor']+short in report and 'حدثنا وكيع' in following
assert 'أخرجه هناد في الزهد ١٤٠ '+b['anchor'] in t
for s in [t,norm(rows[5261])]:
    assert 'ابن حميد قال ثنا مهران عن سفيان'+via+' إنا أعطيناك الكوثر قال الخير الكثير' in s
assert '[وقال الثوري'+short+']' in norm(rows[48457])
assert 'abundant goodness." This explanation includes' in rows[11079]
print('PASS')
