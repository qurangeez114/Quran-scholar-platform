"""Pass Sura 108 REST GET exports for entries and accuracy analysis, respectively, then Quranpedia book 136 p501 plain text."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-jarir-notes-2026-12-27.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
j=t.split('حدثنا ابن حميد, قال: ثنا جرير, عن عطاء, عن محارب بن دثار الباهلي, عن ابن عمر',1)[1].split('حدثنا أبو كريب',1)[0]
assert all(x in j for x in ['حافتاه الذهب','الدر والياقوت','الثلج',d['sources'][0]['anchor']])
assert not any(x in j for x in ['اللبن','فضة','رسول الله'])
q=k.split(d['sources'][1]['anchor'],1)[1].split('وقد روي مرفوعا',1)[0]
assert 'عن جرير، عن عطاء بن السائب' in q and 'موقوفا' in q and 'الثلج' not in q
assert 'river (in Paradise). Imam Ahmad recorded from Ibn `Umar' in r[11079]
page=re.sub('[ً-ْ]','',Path(sys.argv[3]).read_text())
one,three=d['apparatus']['notes']
assert 'به مثله (١) موقوفا' in page and 'من طريق محمد بن فضيل، عن عطاء بن السائب، به مرفوعا (٣)' in page
n1=page.split('(١) تفسير الطبري (٣٠/٢٠٧)',1)[1].split('(٢) زيادة',1)[0]
n3=page.split('(٣) المسند (٢/١٥٨)',1)[1].split('(٤)',1)[0]
assert one['anchor'] in n1 and 'تحفة الأشراف' in n1 and '٣٣٦١' not in n1
assert three['anchor'] in n3 and one['anchor'] not in k and 'موقوفا' in q
print('PASS')
