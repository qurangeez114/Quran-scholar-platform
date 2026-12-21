"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Bazzar p366, Bukhari Arabic, Tayalisi p267 and two 2104 texts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-tayalisi-hand-2026-12-21.json','tabari-108-bazzar-note2-2026-12-21.json']]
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
    return ' '.join(re.sub(r'<[^>]+>|L\d+:|[ً-ْـ؛;،؟,:."«»*\u200f-]','',s.replace('ی','ي')).split())
q,h,p,x,y=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
assert 'والطيالسي (١٩٩٢)' in q and a['first'][1] in q
assert 'شك هدبة' in h and 'فأدخلت يدي' not in h
t,u=a['sources'][-2:]
for s in [p,x,y]:
    segment=s.split(t['action'])[0][-180:]
    assert t['action'] in s and t['chain'] in segment
    assert (u['reading'] if s==p else 'يا جبريل ما هذا قال هذا الكوثر') in segment
for key in (5261,48457):
    assert a['third'][1] in clean(rows[key])
print('PASS counts hashes person and dialogue variants')
