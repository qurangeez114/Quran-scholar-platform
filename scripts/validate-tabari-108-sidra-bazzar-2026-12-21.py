"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Tabari, Bazzar 7017, Islamweb excerpt, Abu Dawud Arabic."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-sidra-bazzar-2026-12-21.json','tabari-108-mutamir-ending-2026-12-21.json']]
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
    return ' '.join(re.sub(r'\[ ص: 366 \]|[ً-ْـ؛;،,:."«»*\u200f-]','',s).split())
q,h,i,u=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
assert '٧٠١٧' in h and '7016' in i and 'أحمد بن المقدام' in h
for s in [q,clean(rows[5261]),h,i]:
    tab=s in (q,clean(rows[5261]))
    keys=a['endings'] if tab else a['sources'][-2]['anchors']
    tail=s.split(keys[0],1)[1][:130]
    assert tail.strip().startswith(('قال ' if tab else '')+keys[1]),tail
    assert keys[2] in tail and keys[3] in tail.split(keys[2])[1]
assert 'سدرة' not in u and 'الكوثر الذي أعطاك الله' in u
print('PASS counts hashes variant endings and attribution cues')
