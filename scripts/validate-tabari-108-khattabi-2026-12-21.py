"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Tabari, 4748, Maalim and commentary excerpts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-khattabi-2026-12-21.json','tabari-108-yaqut-2026-12-21.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
data=json.load(open(sys.argv[3]))
assert [r['id'] for r in data if r['scholar_key']=='tabari']==[5261]
rows={r['id']:r['content'] for r in data}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub(r'[ً-ْـ،,:."«»*\u200f-]','',s).split())
q,h,m,c=[clean(pathlib.Path(x).read_text()) for x in sys.argv[4:]]
t,u,k,i=a['sources']
assert all(t['anchors'][1] in s for s in (q,clean(rows[5261])))
quote,gloss=m.split('1679 قال أبو داود')[1].split(k['end'],1)
assert u['anchors'][1] in quote and u['anchors'][1] in h and u['english'] in h
assert 'فضرب الملك' not in quote and k['gloss'] in gloss
assert i['reading'] in c.split('وقال بن الأثير')[1]
print('PASS counts hashes variants gloss and citation scope')
