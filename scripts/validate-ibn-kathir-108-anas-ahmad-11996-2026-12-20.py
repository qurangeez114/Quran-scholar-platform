"""Arguments: REST 108:1 JSON, Bayan 11996, Wikisource 11558."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-anas-ahmad-11996-2026-12-20.json','ibn-kathir-108-anas-muslim-400-2026-12-20.json']]
for k in ('controls','live','status','claim','sources'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,:."«»]','',s).split())
t=a['ahmad']
for i,w in enumerate(t['witnesses']):
    s=clean(open(sys.argv[i+2]).read())
    for x in [*t['route'][:2],t['hearing'],w['verb']+' عليه أمتي','عدد الكواكب',t['reply']]:
        s=s.split(x,1)[1]
first,second=clean(rows[48457]).split('ولفظ مسلم')
assert ' عن '.join(t['route']) in first and t['tafsir_reply'] in first
assert a['sources'][0]['variant'] in second
en=rows[11079].split('This is the wording of Muslim')
assert a['sources'][3]['english'] in en[0]
assert en[1].index('Muhammad bin Fudayl')<en[1].index('Al-Mukhtar bin Fulful')<en[1].index('Anas bin Malik')
print('PASS')
