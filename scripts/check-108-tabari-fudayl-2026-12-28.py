"""Pass Sura 108 REST GET exports for entries and accuracy analysis, respectively, then KSU Ibn al-Muthanna report and Turki 24:688 report with n5 Arabic plain text."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-tabari-fudayl-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
def norm(s):
    return ' '.join(re.sub('[ً-ْ,،:.()"ـ]','',s.replace('صلى الله عليه وسلم','ﷺ')).split())
ks,ed=[norm(Path(p).read_text()) for p in sys.argv[3:]]
start=norm(d['tabari'][0]['anchor'])
live=norm(t).split(start)[1].split('حدثنا يعقوب')[0].strip()
assert ks==start+' '+live
assert ks.replace('المسك ماؤه','المسك وماؤه') in ed
assert 'وابن أبي حاتم - كما في تفسير ابن كثير' in ed
assert 'عن ابن عمر قال قال رسول الله ﷺ' in live and 'الياقوت والدر' in live and live.endswith('الثلج')
assert 'وابن جرير، من طريق محمد بن فضيل' in k
assert 'Ibn Abi Hatim and Ibn Jarir' in r[11079]
print('PASS')
