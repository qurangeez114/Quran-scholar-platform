"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Bazzar p366, Bukhari Arabic, Abu Yala extract, Tabari."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-bazzar-note2-2026-12-21.json','tabari-108-said-person-2026-12-21.json']]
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
q,h,y,t=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
for key in ['٧٠١٧',a['first'][1],'ثم ذكر نحوه (٢)','٧٠١٨','شجرة','(١) أخرجه الطبري','٦٥٨١','٢٨٧٦',*a['note'],'(٣) أخرجه البخاري','٣٢٥١']:
    assert key in q,key
    q=q.split(key,1)[1]
for s,src in zip([h,y],a['sources'][-2:]):
    assert src['anchor'] in s and 'فضربت بيدي' not in s
for s in [clean(rows[5261]),t]:
    assert a['third'][1] in s.split(a['sources'][0]['chain'])[1][:260]
print('PASS counts hashes note boundaries and agent variants')
