"""Inputs: entries and accuracy REST JSON, Dar al-Shab VIII PDF, Salama VIII PDF, Quranpedia book 149 chapter HTML, then HTML in durr.urls order, then al-Turki XV PDF (PyMuPDF), then HTML in bayhaqi.urls order, then ali.urls order, then tarikh.urls order, Hyderabad VI PDF, jarh.url HTML, jarh_print PDF, sahban.url HTML, Bayhaqi II PDF. Scan interpretation is manual."""
import hashlib,json,re,sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-2-bayhaqi-note-2027-01-02.json').read_text())
entries,analysis,pdf,salama,page,old,chapter,current,volume,b1,b2,a1,a2,a3,t1,t2,hyderabad,jarh,printed,sad,baypdf=map(Path,sys.argv[1:])
rows=json.loads(entries.read_text())
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and json.loads(analysis.read_text())==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(k)].encode()).hexdigest()==h
for path,scan in zip((pdf,salama),d['scans']):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==scan['sha256']
for key,base in [(v['target_ar'],48457),(v['target_en'],11079)]:
    row=next(x for x in rows if x['id']==key)
    assert (row['sura'],row['aya'])==(108,2) and r[key]==r[base]
ar=' '.join(re.sub('[ً-ْ،]','',r[v['target_ar']]).split())
for anchor in d['anchors']:
    ar=ar.split(anchor,1)[1]
en=' '.join(r[v['target_en']].split())
assert en.count('Al-Khurasani')==1
assert en.index('Budn should be sacrificed')<en.index('Al-Khurasani')<en.index('(6:121) The Enemy of the Prophet is Cut Off')
assert d['chain'] is None and not d['primary_collection_verified']
import html
s=' '.join(re.sub('[ً-ْ]','',html.unescape(re.sub('<[^>]+>',' ',page.read_text()))).split())
span=s.split('١٩٥٠٨ -',1)[1].split('— 3470 —',1)[0]
assert 'صلبك' not in span and 'الخراساني' not in span
for term in ['عن علي بن أبي طالب','رفع اليدين','١٩٥١١','مجاهد وعطاء وعكرمة','ونحر البدن بمنى','١٩٥١٢','صلاه العيد','١٩٥١٣','قال البدن','١٩٥١٤','(٤) الدر ٨/ ٦٤٣','(٥) الدر ٨/ ٦٤٣','(٦) الدر ٨/ ٦٤٣']:
    span=span.split(term,1)[1]
def clean(path):
    return ' '.join(re.sub('[ً-ْ]','',html.unescape(re.sub('<[^>]+>',' ',path.read_text()))).split())
assert 'الماعون' in clean(old)[:220]
for s in [clean(chapter).split('— 650 —')[1].split('— 651 —')[0],clean(current).split('←')[0]]:
    clause=s.split('وأخرج ابن أبي حاتم عن عطاء',1)[1].split('وأخرج',1)[0]
    assert clause.strip().startswith('﴿') and d['durr']['anchor'] in clause
    assert 'الخراساني' not in clause and 'نحرك' not in clause
    assert s.index('فاستو قائما')<s.index('بجمع')<s.index('صلاة العيد')<s.index('وأخرج ابن أبي حاتم عن سعيد بن جبير')<s.index('قال: البدن',s.index('صلاة العيد'))
import fitz
e=d['expanded']
assert hashlib.sha256(volume.read_bytes()).hexdigest()==e['sha256']
with fitz.open(stream=volume.read_bytes(),filetype='pdf') as doc:
    for n,h in e['images'].items():
        assert hashlib.sha256(doc.extract_image(doc[int(n)-1].get_images()[0][0])['image']).hexdigest()==h
assert e['reading']==d['durr']['anchor']
assert e['attribution'] in clean(current).split(e['reading'])[0]
b=d['bayhaqi']
for path in (b1,b2):
    part=clean(path)
    for token in b['route']+['فصل لربك وانحر',b['reading']]:
        part=part.split(token,1)[1]
assert 'عند التحرم في الصلاة' in clean(current).split('فاستو قائما')[0]
assert 'تحت النحر. يروى هذا عن علي ولا يصح' in re.sub('[ً-ْ،]','',r[48458])
first,quoted,other=d['ali']['variants']
direct,parallel=clean(a1).split('ورواه البخاري في التاريخ',1)
assert first['tail'] in direct and first['text'] in direct
for part in (parallel,clean(a2)):
    unit=part.replace('،','').split('أخبرناه')[0]
    assert unit.index(quoted['tail']) < unit.index(quoted['text'])
assert 'يديه اليمنى' in parallel and 'يده اليمنى' in clean(a2)
third=clean(a3).replace('،','')
assert third.index(other['tail']) < third.index(other['text'])
for path,start,end in [(t1,'[٨٨٦٨]','[٨٨٦٩]'),(t2,'رقم 2911','رقم 2912')]:
    section=clean(path).replace('،','').split('الكرسوع',1)[0].rsplit(start,1)
    assert len(section)==2 and 'منقطع' not in section[1]
    entry=clean(path).replace('،','').rsplit(start,1)[1].split(end,1)[0]
    first,wrist=entry.split('وقال قتيبة')
    assert 'عن أبيه عن عقبة بن ظبيان' in first and 'وسط ساعده على صدره' in first
    assert 'عن أبيه' not in wrist and 'عن عقبة من أصحاب علي' in wrist
    assert 'يزيد بن أبي الجعد' in wrist and 'وضعها على الكرسوع' in wrist
quote=clean(a2).replace('،','').split('وقال لنا قتيبة')[1]
assert 'يزيد بن زياد بن أبي الجعد' in quote and 'وضعهما على الكرسوع' in quote
h=d['hyderabad']
assert hashlib.sha256(hyderabad.read_bytes()).hexdigest()==h['sha256']
with fitz.open(stream=hyderabad.read_bytes(),filetype='pdf') as doc:
    page=int(h['url'].split('#page=')[1])
    assert hashlib.sha256(doc.extract_image(doc[page-1].get_images()[0][0])['image']).hexdigest()==h['image']
bio=clean(t2).split('رقم 2911')[1].split('رقم 2912')[0]
assert h['heading']+' 3' in bio and 'على صدره 4' in bio
assert 'عقبة بن ظهير' not in bio and 'عقبة بن ظهير' in h['note3']
entry=clean(jarh).split('رقم 1739 · ج6 ص313')[1].split('المصدر')[0]
notice,comparison=entry.split('قال أبو محمد اختلف')
assert 'عقبة بن ظبيان ويقال عقبة بن ظهير' in notice and 'سمعت أبي يقول ذلك' in notice
hammad,yazid=comparison.split('فقال حماد')[1].split('وروى يزيد بن زياد بن أبي الجعد')
assert 'عن ابيه عن عقبة بن ظبيان عن على' in hammad
assert 'فصل لربك وانحر' in hammad and 'وضع اليمين على الشمال في الصلاة' in hammad
assert yazid.strip().startswith('عن عاصم الجحدرى عن عقبة بن ظهير عن على')
assert not any(t in entry for t in ['صدره','ساعده','الكرسوع'])
scan=d['jarh_print']
assert hashlib.sha256(printed.read_bytes()).hexdigest()==scan['sha256']
with fitz.open(stream=printed.read_bytes(),filetype='pdf') as doc:
    for n,digest in scan['images'].items():
        assert hashlib.sha256(doc.extract_image(doc[int(n)-1].get_images()[0][0])['image']).hexdigest()==digest
assert scan['names'][0] in hammad and scan['names'][1] in yazid
assert 'ضعيف الحديث' not in entry
s=d['sahban']
with fitz.open(stream=printed.read_bytes(),filetype='pdf') as doc:
    p=doc[int(s['scan'].split('#page=')[1])-1]
    assert hashlib.sha256(doc.extract_image(p.get_images()[0][0])['image']).hexdigest()==s['image']
notice=clean(sad).split('رقم 1736')[1].split('رقم 1737')[0]
parallel=clean(t2).split('رقم 2889')[1].split('رقم 2890')[0]
for bio in (notice,parallel):
    assert s['reading'] in bio and 'قتادة' in bio and 'مغفل' in bio
    assert 'وانحر' not in bio and 'الجحدري' not in bio
assert 'ثقة' not in notice and 'عن علي' not in notice
assert 'عقبة بن صهبان كذا قال' in third and not s['identity_verified']
note=d['sahban_note']
assert hashlib.sha256(baypdf.read_bytes()).hexdigest()==note['sha256']
with fitz.open(stream=baypdf.read_bytes(),filetype='pdf') as doc:
    assert hashlib.sha256(doc.extract_image(doc[28].get_images()[0][0])['image']).hexdigest()==note['image']
direct,cited=clean(a1).split('ورواه البخاري في التاريخ',1)
assert note['body'] in direct
assert 'عن أبيه عن عقبة بن ظبيان' in cited
assert 'عن أبيه عن عقبة بن صهبان' in third
print('PASS')


