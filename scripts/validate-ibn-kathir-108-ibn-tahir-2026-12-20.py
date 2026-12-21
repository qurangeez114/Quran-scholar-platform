"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Fath 7517 and Muslim 162 texts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-ibn-tahir-2026-12-20.json','ibn-kathir-108-sulayman-2026-12-20.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[3]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub(r'【[0-9]+†|[】ً-ْـ،,:."«»*\u200f-]','',s).split())
f,m=[clean(pathlib.Path(x).read_text()) for x in sys.argv[4:]]
for src in a['sources'][:2]:
    assert 'ابن وهب عن '+src['name']+' عن شريك بن أبي نمر' in clean(rows[src['row']])
i,j=a['sources'][-2:]
assert i['anchor'] in f.split('7517')[1] and i['distinct'] in f
assert j['anchor'] in m and j['ending'] in m and 'الكوثر' not in m
print('PASS counts hashes patronymics and attribution')
