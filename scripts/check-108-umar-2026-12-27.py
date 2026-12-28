"""Pass Sura 108 REST GET exports for entries and accuracy analysis, respectively."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-umar-2026-12-27.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b=k.split(d['sources'][1]['anchor'],1)
a=a.rsplit('وروى العوفي',1)[1]
b=b.split('وهكذا رواه',1)[0]
assert d['sources'][0]['anchor'] in a and 'حافتاه من ذهب وفضة' in t.split('هشيم',1)[1].split('حدثنا ابن حميد',1)[0]
assert 'عن ابن عمر أنه قال' in a and 'الدر والياقوت' in a and 'موقوفا' in a
assert 'عن ابن عمر قال: قال رسول الله' in b and 'اللؤلؤ' in b and 'فضة' not in b
assert 'river (in Paradise). Imam Ahmad recorded from Ibn `Umar' in r[11079]
assert 'banks are of gold and it runs over pearls' in r[11079]
print('PASS')
