"""REST entries, analysis, Bughya 0033 HTML, Kashf 0009 HTML, kazb4.pdf."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-kashf-3486-print-2026-12-31.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
import html
def page(arg,num):
    raw=Path(sys.argv[arg]).read_text().split('data-page="'+str(num)+'"',1)[1].split('</section>',1)[0]
    return clean(html.unescape(re.sub('<[^>]*>', ' ',raw)))
assert 'البزار رقم (٣٤٨٦) مختصرا' in page(3,658)
k=d['kashf']
start=page(4,178).split('٣٤٨٦ - ',1)[1].split('(١)',1)[0].strip()
end,following=page(4,179).split('أسامة بن زيد',1)[1].split('٣٤٨٧ -',1)
body=start+' أسامة بن زيد'+end
pos=0
for phrase in [k['opening'],k['link'],k['named'],'أو قال',k['reply'],'قومك',k['comment'],'لين الحديث']:
    pos=body.index(phrase,pos)+len(phrase)
assert 'أباريق عدد نجوم السماء' in following
assert not any(x in body for x in ['أباريق','الكوثر','ياقوت','صنعاء','يا بنت'])
for key in (48457,5261):
    segment=clean(r[key]).split('ابن البرقي',1)[1].split(d['dialogue']['live_reply'],1)[0]
    assert 'عن عبد الرحمن الأعرج عن أسامة بن زيد' in segment
    assert 'خولة' not in segment and 'المسور' not in segment and d['dialogue']['live_wife'] in segment
assert d['controls']['holds']==48 and not d['status']['published']
# File identity only; printed readings were checked visually.
assert hashlib.sha256(Path(sys.argv[5]).read_bytes()).hexdigest()==k['sha256']
assert ' '.join(k['lines178']) in start and 'عن حرام' not in start
assert k['body179'] in end.split('قال البزار')[0]
assert k['note179'] in following.split('٣٤٨٨ -')[1]
assert not d['status']['reviewed'] and d['status']['holds_cleared']==0
print('PASS')
