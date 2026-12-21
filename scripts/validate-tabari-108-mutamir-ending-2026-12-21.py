"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Tabari, Sunnah and Diwan Arabic excerpts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-mutamir-ending-2026-12-21.json','tabari-108-nihaya-2026-12-21.json']]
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
q,h,c=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
for raw in [q,clean(rows[5261])]:
    s=raw.split(a['sources'][0]['anchors'][1])[1][:280]
    for key in a['endings']:
        assert key in s,key
        s=s.split(key,1)[1]
for raw,start in [(h,'قال هذا'),(c,'قال^{2}')]:
    s=raw.split(a['sources'][1]['anchors'][1])[1]
    assert s.endswith(start+' الكوثر الذي أعطاك الله عز وجل'),s[-90:]
print('PASS counts hashes bounded endings')
