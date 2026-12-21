"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Bazzar p366, Numeric 13015, HadithWeb 13629 and Tabari extract."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-said-pebbles-2026-12-21.json','tabari-108-ahmad-191-2026-12-21.json']]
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
    return ' '.join(re.sub(r'L\d+:|[ً-ْـ؛;،؟,:."«»*\u200f-]','',s.replace('ی','ي')).split())
q,x,y,t=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
excerpt=q.split('٧٠١٧')[1].split('ثم ذكر نحوه')[0]
assert a['first'][1] in excerpt and 'اللؤلؤ' not in excerpt
for src,s in zip(a['sources'][-2:],[x,y]):
    assert src['verb']+' سعيد' in s and src['gift'] in s
    for k in a['common']:
        s=s.replace('أ','ا').replace('إ','ا').split(k.replace('أ','ا').replace('إ','ا'),1)[1]
for s in [t,clean(rows[5261])]:
    part=s.split(a['sources'][0]['chain'])[1].split(a['third'][1])[0]
    assert 'قباب اللؤلؤ' in part and 'رضراضه' not in part and a['third'][1] in s
print('PASS counts hashes route wording and pearl scope')
