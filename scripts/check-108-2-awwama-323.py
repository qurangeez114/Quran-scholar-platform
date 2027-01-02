"""Pass REST entries, accuracy JSON and Awwama III PDF. Scan readings are manual."""
import fitz
import sys,json,re,hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-2-awwama-323-2027-01-02.json').read_text())
e,a,p=map(Path,sys.argv[1:])
r={x['id']:x['content'] for x in json.loads(e.read_text())}
assert len(r)==27 and json.loads(a.read_text())==[]
for i,v in d['live']['qurtubi_control_hashes'].items():
    assert hashlib.md5(r[int(i)].encode()).hexdigest()==v
assert 'ولا يصح' in re.sub('[\u064b-\u065fـ]','',r[48458]) and 11080 in r
scan=d['scan']
assert hashlib.sha256(p.read_bytes()).hexdigest()==scan['sha256']
with fitz.open(stream=p.read_bytes(),filetype='pdf') as doc:
    page=doc[int(scan['url'].split('#page=')[1])-1]
    assert hashlib.sha256(doc.extract_image(page.get_images()[0][0])['image']).hexdigest()==scan['image']
ar=re.sub('[\u064b-\u065fـ]','',r[48458])
assert 'تحت النحر. يروى هذا عن علي، ولا يصح' in ar
assert 'أسفل من السرة' not in ar
print('PASS')
