"""Arguments: REST 108:1 JSON, Hamidullah p.253 text with Western item numbers."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-yunus-415-2026-12-20.json','ibn-kathir-108-takmil-11-2026-12-20.json']]
for k in ('controls','live','status','claim','pairs','page680_verified'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,:]','',s).split())
s=clean(open(sys.argv[2]).read()).split('415 نا ',1)[1]
s,after=s.split('416 نا ',1)
assert not any(x in s for x in ['ابن إسحاق','عن مجاهد','عن رجل','عن عائشة'])
for anchor in a['sources'][-2]['anchors']:
    s=s.split(anchor,1)[1]
for i,(route,end) in enumerate(a['pairs']):
    for row in ([5261] if not i else [5261,48457]):
        assert end in clean(rows[row]).split(route)[1][:120]
print('PASS')
