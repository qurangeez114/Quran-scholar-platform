"""REST entries, analysis, tqa8.pdf, Quranpedia and Mihrab HTML in source order, taftabry24.pdf, taftabry25_26.pdf, tqa1p.pdf (PyMuPDF)."""
import sys,json,hashlib,re,html
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-editions-2027-01-01.json').read_text())
entries,analysis,pdf,ik,tab,scan=map(Path,sys.argv[1:7])
rows=json.loads(entries.read_text())
r={x['id']:x['content'] for x in rows}
v=d['live']
assert len(rows)==len(r)==27 and json.loads(analysis.read_text())==[]
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
a=d['source']
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==a['sha256']
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s.replace('-',' - ')).split())
phrase=' - '.join(a[k] for k in ('reply','aside','continuation'))
for key,path in [(48457,ik),(5261,tab)]:
    digital=html.unescape(re.sub('<[^>]*>',' ',path.read_text()))
    for witness in (r[key],digital):
        part=norm(witness).split('أخبرني أبو عمارة',1)[1]
        assert part.index('يدعى الكوثر')<part.index('فقال')<part.index(phrase)<140
assert 'وَعَرْضُهُ' in r[5261]
assert norm(r[48457]).split(phrase)[1].lstrip(' ".').startswith(a['after'])
assert a['after'] not in norm(r[5261]) and 'هنأك الله' in norm(r[5261])
assert not re.search(r'\b(Hamza|Khawla|coral|emeralds?)\b',r[11079],re.I)
import fitz
t=d['turki']
assert hashlib.sha256(scan.read_bytes()).hexdigest()==t['sha256']
with fitz.open(stream=scan.read_bytes(),filetype='pdf') as doc:
    for page,digest in t['images'].items():
        image=doc.extract_image(doc[int(page)-1].get_images()[0][0])
        assert hashlib.sha256(image['image']).hexdigest()==digest
assert t['base_letters'].replace('يعنى','يعني')==phrase
assert 'يعنى' not in phrase and a['gloss_speaker'] is None
for key in (5261,48457):
    span=norm(r[key]).split('ابن البرقي',1)[1]
    assert span.index('أسامة بن زيد')<span.index('فسأل امرأته')<span.index('أخبرني أبو عمارة')<span.index(phrase)
for path,item in zip([Path(sys.argv[7]),Path(sys.argv[8]),pdf],d['bibliography'],strict=True):
    with fitz.open(stream=path.read_bytes(),filetype='pdf') as doc:
        page=doc[item['page']-1]
        assert hashlib.sha256(doc.extract_image(page.get_images()[0][0])['image']).hexdigest()==item['image']
print('PASS')
