"""Inputs: entries and accuracy REST JSON, Dar al-Shab VIII PDF, Salama VIII PDF. Scan interpretation is manual."""
import hashlib,json,re,sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-2-ata-lists-2027-01-01.json').read_text())
entries,analysis,pdf,salama=map(Path,sys.argv[1:])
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
ar=' '.join(re.sub('[ً-ْ،]','',r[v['target_ar']]).split()).split('وهذا بخلاف')[0]
for anchor in d['anchors']:
    ar=ar.split(anchor,1)[1]
en=r[v['target_en']].split('(6:162-163)',1)[1].split('This is the opposite',1)[0]
for token in ["`Ata,' Mujahid",'Budn should be sacrificed."', 'Qatadah', "`Ata' Al-Khurasani, Al-Hakam", 'have all said the same.']:
    en=en.split(token,1)[1]
print('PASS')
