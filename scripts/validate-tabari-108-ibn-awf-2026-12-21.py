"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Tabari, 6581, 4748 and 4964 Arabic texts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-ibn-awf-2026-12-21.json','ibn-kathir-108-said-hammam-2026-12-21.json']]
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
for i,src in enumerate(a['sources']):
    for raw in [pathlib.Path(sys.argv[i+4]).read_text()]+([rows[5261]] if not i else []):
        s=clean(raw)
        if not i:
            s=s.split('حدثني ابن عوف',1)
            s='حدثني ابن عوف'+s[1].split('حدثنا ابن بشار')[0]
        if i in (1,3):
            assert 'فاستخرج' not in s
        for key in src['anchors']:
            assert key in s,key
            s=s.split(key,1)[1]
print('PASS counts hashes language and event order')
