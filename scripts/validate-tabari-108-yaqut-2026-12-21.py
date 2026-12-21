"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Tabari, 4748 and Awn excerpt."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-yaqut-2026-12-21.json','tabari-108-ibn-awf-2026-12-21.json']]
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
    return ' '.join(re.sub(r'【[0-9]+†|[】ً-ْـ،,:."«»*\u200f-]','',s).split())
q,h,z=[clean(pathlib.Path(x).read_text()) for x in sys.argv[4:]]
t,u,w=a['sources']
for s,src in [(q,t),(clean(rows[5261]),t),(h,u)]:
    if src==t:
        assert t['contrast'] in s
    segment=s.split(src['anchors'][0])[1][:180]
    assert src['anchors'][1] in segment.split('فضرب الملك')[0] and 'فضرب الملك' in segment
assert u['english'] in h and w['anchor'] in z
print('PASS counts hashes language material and variants')
