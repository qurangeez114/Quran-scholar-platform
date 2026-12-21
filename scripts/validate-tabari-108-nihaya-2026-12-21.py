"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, two Nihaya p323 texts, Maalim and commentary."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-nihaya-2026-12-21.json','tabari-108-khattabi-2026-12-21.json']]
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
    return ' '.join(re.sub(r'[ً-ْـ،,:."«»()*\u200f١1-]','',s).split())
x,y,m,c=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
t,u,k,i,n=a['sources']
assert t['anchors'][1] in clean(rows[5261])
assert u['anchors'][1] in m.split(k['end'])[0] and k['gloss'] in m
for s in (x,y,c.split('وقال بن الأثير')[1]):
    for anchor in n['anchors']:
        assert anchor in s,anchor
        s=s.split(anchor,1)[1]
print('PASS counts hashes three pairings and citation scope')
