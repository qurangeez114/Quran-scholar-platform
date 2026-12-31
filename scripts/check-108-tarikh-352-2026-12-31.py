"""REST entries, analysis, al-Tarikh vol 3 PDF. Digest checks scan identity, not transcription."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-tarikh-352-2026-12-31.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
a=d['tarikh']
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()==a['sha256']
for key,opening in [(48457,'أخبرني حرام بن عثمان'),(5261,'أخبرنا حزام بن عثمان')]:
    chain=clean(r[key]).split('ابن البرقي',1)[1].split('أن رسول الله',1)[0]
    assert opening+' عن عبد الرحمن الأعرج عن أسامة بن زيد' in chain
    assert a['sources'] not in chain and a['assessment'] not in chain
assert a['name'].startswith(d['spelling440']['body'].split(' ',1)[1])
assert not a['attests_araj_here'] and not d['status']['published'] and d['controls']['holds']==48
print('PASS')
