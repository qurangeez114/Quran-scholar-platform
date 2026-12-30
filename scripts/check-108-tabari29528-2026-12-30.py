"""REST entries, analysis, Tabari 29528 Arabic and Ibn Kathir note 3."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-tabari29528-2026-12-30.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
s=d['basinScan']
u=d['tabari29528']
def clean(q):
    return norm(re.sub('[:".]',' ',q))
def report(q):
    return clean(q).split('حدثنا ابن المثنى قال ثنا ابن فضيل قال ثنا عطاء')[1].split(u['comparison'])[0]
source=Path(sys.argv[3]).read_text().split('29528 -')[1]
assert u['chain'] in clean(source) and u['comparison'] in source
assert report(source)==report(t) and u['comparison'] in clean(t).split(u['chain'])[1].split('حدثنا يعقوب')[0]
assert 'قال قال رسول الله' in report(t) and 'الياقوت والدر' in report(t)
assert u['citation'] in norm(Path(sys.argv[4]).read_text())
assert 'من طريق محمد بن فضيل عن عطاء بن السائب' in norm(k)
en=r[11079].split('Imam Ahmad recorded from Ibn `Umar')[1]
assert 'whiter than milk and sweeter than honey' in en and 'in this manner by At-Tirmidhi' in en
for q in (norm(k).split('موقوفا. وقد روي مرفوعا')[1].split('وهكذا')[0],norm(en).split('(Al-Kawthar')[0]):
    assert 'على اللؤلؤ وماؤه أشد بياضا من اللبن' in q
for row in (k,t):
    assert d['variant9']['main']+' عن حفص بن حميد عن شمر بن عطية' in norm(row)
    assert 'يعقوب '+d['variant9']['reading'] not in norm(row)
assert d['collision']['cited_edition'] is None
h=d['hannad']
body=h['chain']+' قالت: '+h['opening']+' خرير الكوثر '+h['ending']
assert 'عن مجاهد عن رجل عن عائشة' in norm(t)
assert all(body in norm(row) for row in (k,t))
assert 'وهذا منقطع بين ابن أبي نجيح وعائشة' in norm(k)
assert 'قال السهيلي: ورواه الدارقطني مرفوعا '+d['raw']['chain']+' عن النبي' in norm(k)
assert not re.search('suhayl|suhail|daraqu|daraqut',r[11079],re.I)
assert 'عن ابن أبي نجيح عن عائشة قالت: من أحب أن يسمع خرير الكوثر' in norm(t)
assert not re.search('fingers? in|rushing sound',r[11079],re.I)
assert 'عن قتادة عن أنس بن مالك' in norm(k)
assert 'عن أبي إسحاق عن أبي عبيدة عن عائشة' in norm(k)
assert 'قالت: نهر [عظيم] أعطيه نبيكم' in norm(k)
assert 'O Jibril! What is this" He replied: "This is Al-Kawthar.' in r[11079]
assert not re.search('a.?[iy]sha',r[11079],re.I)
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
