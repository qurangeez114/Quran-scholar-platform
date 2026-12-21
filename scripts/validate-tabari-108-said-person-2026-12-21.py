"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Tabari, Ibn Kathir, Bazzar XIII:366 and Hadeeth 7018 extracts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-said-person-2026-12-21.json','tabari-108-bazzar-sequence-2026-12-21.json']]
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
    return ' '.join(re.sub(r'L\d+:|[ً-ْـ؛;،,:."«»*\u200f-]','',s.replace('ی','ي')).split())
q,i,x,y=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
for src,ext in zip(a['sources'],[q,i]):
    for s in [ext,clean(rows[src['row']])]:
        segment=s.split(src['chain'],1)[1][:260]
        for key in a['third']:
            segment=segment.split(key,1)[1]
for s in [x,y]:
    for key in a['first']:
        assert key in s,key
        s=s.split(key,1)[1]
print('PASS counts hashes chain-specific person and quotation boundaries')
