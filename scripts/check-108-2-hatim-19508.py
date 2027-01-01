"""Inputs: entries and accuracy REST JSON, Dar al-Shab VIII PDF, Salama VIII PDF, Quranpedia book 149 chapter HTML. Scan interpretation is manual."""
import hashlib,json,re,sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-2-hatim-19508-2027-01-01.json').read_text())
entries,analysis,pdf,salama,page=map(Path,sys.argv[1:])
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
print('PASS')

