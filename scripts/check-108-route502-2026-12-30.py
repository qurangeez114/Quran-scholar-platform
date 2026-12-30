"""REST entries, analysis, vol 8 PDF, Quranpedia 502, plain Arabic Tirmidhi 3361."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-route502-2026-12-30.json').read_text())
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
import fitz
p=d['print501']
pdf=Path(sys.argv[3])
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==p['sha256']
with fitz.open(pdf) as doc:
    assert hashlib.sha256(doc.xref_stream_raw(doc[500].get_images()[0][0])).hexdigest()==p['image_sha256']
    assert hashlib.sha256(doc.xref_stream_raw(doc[499].get_images()[0][0])).hexdigest()==d['variant9']['image_sha256']
    assert hashlib.sha256(doc.xref_stream_raw(doc[501].get_images()[0][0])).hexdigest()==d['route502']['image_sha256']
u=d['route502']
a,b=[norm(Path(f).read_text()) for f in sys.argv[4:6]]
for q in (a,norm(k)):
    assert q.index(u['unlocated']) < q.index('موقوفا',q.index(u['unlocated'])) < q.index('من طريق محمد بن فضيل',q.index(u['unlocated']))
assert 'ولم يقع لي في سنن الترمذي من هذا الطريق' in a and 'وسنن الترمذي برقم (٣٣٦١)' in a
assert u['attested']+' قال قال رسول الله' in b and 'حسن صحيح' in b
assert 'Imam Ahmad recorded from Ibn `Umar' in r[11079]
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
