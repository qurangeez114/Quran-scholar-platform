"""REST entries, analysis, Jarh vol 3 PDF, Khzanah 89 HTML, Tarikh vol 3 PDF. Digest checks scan identity, not transcription."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-tarikh-352-n3-2026-12-31.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
a=d['tarikh']
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()==d['jarh']['sha256']
for key,opening in [(48457,'أخبرني حرام بن عثمان'),(5261,'أخبرنا حزام بن عثمان')]:
    chain=clean(r[key]).split('ابن البرقي',1)[1].split('أن رسول الله',1)[0]
    assert opening+' عن عبد الرحمن الأعرج عن أسامة بن زيد' in chain
    assert a['sources'] not in chain and a['assessment'] not in chain
assert a['name'].startswith(d['spelling440']['body'].split(' ',1)[1])
assert not a['attests_araj_here'] and not d['status']['published'] and d['controls']['holds']==48
import html
j=d['jarh']
s=clean(html.unescape(re.sub('<[^>]*>', ' ',Path(sys.argv[4]).read_text())))
notice=s.split(j['anchors'][0],1)[1].split('حدثنا عبد الرحمن',1)[0]
father,addition=notice.split(j['father_end'])
assert a['sources'] in father and 'الأعرج' not in father
assert addition.strip('. ') == j['anchors'][1]+' '+j['students']
assert not j['direct_hearing_established']
assert hashlib.sha256(Path(sys.argv[5]).read_bytes()).hexdigest()==a['sha256']
n=d['naming']
exchange=s.split(j['anchors'][0],1)[1].split('سمعت يحيى بن سعيد قال قلت لحرام بن عثمان:',1)[1].split('حدثنا عبد الرحمن',1)[0]
pos=0
for anchor in ['عبد الرحمن بن جابر','محمد بن جابر',n['jarh_name'],'هم واحد',n['reply'],n['followup']]:
    pos=exchange.index(anchor,pos)+len(anchor)
assert n['tarikh_name'] not in exchange
for key in (48457,5261):
    line=clean(r[key]).split('ابن البرقي',1)[1].split('عن أسامة بن زيد',1)[0]
    assert 'عبد الرحمن بن جابر' not in line
f=d['followup352']
tail=exchange.split(n['reply'],1)[1]
assert tail.strip('. ') == 'قلت '+f['jarh_question']+'؟ قال: '+n['followup']
assert f['gloss'] not in tail and f['note_question'] not in tail
frame=s.split('سمعت يحيى بن سعيد قال قلت لحرام بن عثمان:',1)[0].rsplit('حدثنا عبد الرحمن',1)[1]
assert frame.index('صالح بن أحمد') < frame.index('نا علي') < frame.index('المديني')
assert not f['independent'] and not f['explicit_in_jarh_followup']
print('PASS')
