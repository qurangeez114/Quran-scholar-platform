"""REST entries, analysis, Ithaf vol 10 PDF, Islamweb and Najaf Musnad excerpts, Risala 4947 and notes. Hash pins scan, not transcription."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ithaf-2026-12-30.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
g=d['gap']
h=d['hakim']
i=d['ithaf']
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()==i['sha256']
a,b,c=[clean(Path(f).read_text()) for f in sys.argv[4:7]]
for source,name in [(a,i['variant']),(b,i['print'])]:
    assert source.index(name)<source.index('عبد العزيز بن محمد الدراوردي')<source.index('عن المسور')
assert c.index(i['risalaBody']) < c.index(i['note1']) < c.index(i['note3'])
assert i['print']==i['note1']!=i['variant']
plain='عن عبد الرحمن الأعرج عن أسامة بن زيد'
for i,key in enumerate([5261,48457]):
    segment=clean(r[key]).split('ابن البرقي')[1]
    assert d['barqi']['readings'][i]+' '+plain in segment and g['link'] not in segment
assert not re.search('hamza|barqi|usama',r[11079],re.I)
assert d['controls']['holds']==48 and not d['status']['published']
print('PASS')
