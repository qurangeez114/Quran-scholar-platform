"""Inputs: entries and accuracy REST JSON, Dar al-Shab VIII PDF, Salama VIII PDF. Scan interpretation is manual."""
import hashlib,json,re,sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-river-basin-2027-01-01.json').read_text())
entries,analysis,pdf,salama=map(Path,sys.argv[1:])
rows=json.loads(entries.read_text())
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and json.loads(analysis.read_text())==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(k)].encode()).hexdigest()==h
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==d['shab']['sha256']
s=re.sub('[ً-ْ،,]','',r[48457])
for token in ['ابن البرقي','عن أسامة بن زيد','فسأل امرأته','أخبرني أبو عمارة','أجل وعرضه','يعني أرضه','ولؤلؤ','حرام بن عثمان ضعيف','ولكن هذا سياق حسن','وقد صح أصل هذا','وهكذا']:
    s=s.split(token,1)[1]
assert not re.search('Hamza|coral|emerald',r[11079],re.I)
assert hashlib.sha256(salama.read_bytes()).hexdigest()==d['source']['sha256']
body=' '.join(re.sub('[ً-ْ،,]','',r[48457]).split())
assert body.count('وكذلك أحاديث الحوض [ولنذكرها هاهنا] . وهكذا روي عن أنس')==1
assert 'ولنذكرها هنا' not in body
assert 'It is a pond where my Ummah' in r[11079]
assert not re.search(r'(let us|we (shall|will)) mention',r[11079],re.I)
c=d['closing']
assert body.count(c['river']+' '+c['basin'])==1
before,after=r[11079].split('At-Tirmidhi said, "Hasan Sahih." Then Allah says,')
assert after.strip().startswith('فَصَلِّ لِرَبِّكَ وَانْحَرْ')
assert not re.search(r'\b(Ata|Mujahid|Aliyah)\b',before,re.I)
assert 'Ata' in after and 'Mujahid' in after
assert 'هُوَ حَوْضٌ تَرِدُ عَلَيْهِ أُمَّتِي' in before and before.count('pond')==1
print('PASS')
