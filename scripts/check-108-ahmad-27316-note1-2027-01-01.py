"""REST entries, analysis, Kabir PDF, Dhad HTML, Islamweb HTML 26771, 26770, 26772, Arnaut HTML 0015, msnda45.pdf (PyMuPDF)."""
import sys,json,hashlib,re,html
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ahmad-27316-note1-2027-01-01.json').read_text())
entries,analysis,pdf,dhad,iw=map(Path,sys.argv[1:6])
rows=json.loads(entries.read_text())
r={x['id']:x['content'] for x in rows}
v=d['live']
assert len(rows)==len(r)==27 and json.loads(analysis.read_text())==[]
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==d['kabir']['sha256']
s=' '.join(html.unescape(re.sub('<[^>]*>',' ',dhad.read_text())).split())
a=d['ahmad']
segment=s.split(a['dhad_route'],1)[1].split('فقدمت إليه برمة',1)[0]
name,question,reply=[segment.index(a[key].replace('أن ','ان ')) for key in ('name','question','reply')]
assert name<question<reply
assert not any(x in segment for x in ['الكوثر','صنعاء','محمد بن يحيى بن حبان','يرده قومك'])
assert 'يحنس' not in r[48457]
w=' '.join(html.unescape(re.sub('<[^>]*>',' ',iw.read_text())).split())
k=d['islamweb']
head,report=w.split('26771 حدثنا',1)
assert k['heading'] in head and 'صفحة 410' in head
report=report.split('فاحترقت أصابعه',1)[0]
assert report.index('عن يحنس') < report.index(k['body']) < report.index(k['reading']) < report.index(k['shared'])
assert 'بنت حكيم' not in report and k['dhad'] in segment
assert k['shared'] in s.split(a['dhad_route'],1)[1][:600]
def neighbor(path,num):
    raw=html.unescape(re.sub('<[^>]*>',' ',Path(path).read_text()))
    s=' '.join(re.sub(r'nindex[^ ]+', ' ',raw).split())
    title,body=s.split(str(num)+' حدثنا',1)
    assert k['heading'] in title
    return body.split(str(num),1)[0]
before,after=neighbor(sys.argv[6],26770),neighbor(sys.argv[7],26772)
n=d['neighbors']
assert n['short'] in before and n['reply'] in before and 'يحنس' not in before
assert n['following'] in after and n['following_topic'] in after and 'حوضا' not in after
assert n['reply'] not in report and 'عبيد سنوطا' not in report
def page(num):
    raw=Path(sys.argv[8]).read_text().split('data-page="'+str(num)+'"',1)[1].split('</section>',1)[0]
    return ' '.join(re.sub('[ً-ْ،«»]','',html.unescape(re.sub('<[^>]*>',' ',raw))).split())
a=d['arnaut']
body,notes=page(294).split('٢٧٣١٥ -')[1].split('(١)',1)
assert a['label']+' '+a['hearing'] in body and a['label'] not in before
assert a['hearing'] in before and n['reply'] in body
assert a['body'] in body and a['note'] in notes and 'محمد بن يحيى' not in body
assert 'خولة بنت قيس بن فهد' in page(295) and 'خولة بنت قيس بن قهد' in page(295)
# Pin the manually inspected images; hashes do not validate readings.
import fitz
p=d['print27315']
pdf=Path(sys.argv[9]).read_bytes()
assert hashlib.sha256(pdf).hexdigest()==p['sha256']
with fitz.open(stream=pdf,filetype='pdf') as doc:
    for num,digest in p['images'].items():
        img=doc.extract_image(doc[int(num)-1].get_images()[0][0])
        assert hashlib.sha256(img['image']).hexdigest()==digest
assert p['body294'] in body and p['note294'] in notes
for route,marker in [('hammad','ورواه حماد'),('jarir','وسيرد بالحديث')]:
    name=page(295).split(marker,1)[1].split('خولة بنت قيس بن ',1)[1][:3]
    assert name==p['digital295'][route]
    assert (name!=p['print295'][route])==(route=='hammad')
q=d['print27316']
with fitz.open(stream=pdf,filetype='pdf') as doc:
    img=doc.extract_image(doc[295].get_images()[0][0])
    assert hashlib.sha256(img['image']).hexdigest()==q['image_sha256']
body,notes=page(296).split('٢٧٣١٦-',1)[1].split('(١) قوله',1)
assert q['body'] in body and q['body'] in segment and k['reading'] not in body
assert q['food'] in ' '.join(body.replace('-',' ').split())
assert q['heading']+' من ('+q['heading_source']+')' in notes
assert q['placement_other_copies'] in notes
alt=q['note2']['ظ٢ ق م']
assert alt in notes and alt not in body and alt in report and alt in s
z=d['note27316']
with fitz.open(stream=pdf,filetype='pdf') as doc:
    for num,digest in z['images'].items():
        assert hashlib.sha256(doc.extract_image(doc[int(num)-1].get_images()[0][0])['image']).hexdigest()==digest
end,following=page(297).split('٢٧٣١٧ -',1)
assert 'حس (١)' in end
note=following.split('(١) '+z['assessment'],1)[1].split('(٢) في',1)[0]
pos=0
for item in ['(٥٨٨)','معاذ بن رفاعة',z['parallel'],'وأورده الهيثمي','قال السندي','قلنا: '+z['digital'],'والخبرة: الإدام','والخزيرة: لحم','ابن الأثير']:
    pos=note.index(item,pos)+len(item)
assert z['print'] not in note and z['print'][1:] in body
assert 'حديث صحيح' not in note and '(٣) '+z['next_assessment'] in page(298)
print('PASS')
