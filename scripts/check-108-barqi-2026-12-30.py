"""REST entries, analysis, Tabari opening and Ibn Kathir report through assessment."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-barqi-2026-12-30.json').read_text())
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
u=d['barqi']
def clean(q):
    return norm(re.sub('[:".؟ـ]',' ',q))
for i,row in enumerate((t,k)):
    for text in (row,Path(sys.argv[i+3]).read_text()):
        q=clean(text).split('ابن البرقي')[1]
        segment=q.split('محمد بن جعفر بن أبي كثير')[1].split('عن عبد الرحمن الأعرج')[0]
        assert u['readings'][i] in segment and u['readings'][1-i] not in segment
        if i:
            assert q.index('وزبرجد ولؤلؤ') < q.index(u['assessment']) < q.index(u['qualification'])
assert u['assessment'] not in norm(t)
assert 'Hasan Sahih." Then Allah says,' in r[11079]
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
