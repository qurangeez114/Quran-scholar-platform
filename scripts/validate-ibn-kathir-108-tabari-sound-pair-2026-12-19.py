"""Arguments: REST 108:1 JSON, digital p.14522 text."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-tabari-sound-pair-2026-12-19.json','ibn-kathir-108-ajluni-292-2026-12-19.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,"]','',s).split())
for s in (clean(rows[5261]),clean(open(sys.argv[2]).read())):
    pos=0
    for route,end in a['pairs']:
        i=s.index(route,pos)
        pos=s.index(end,i,i+150)+len(end)
        assert 'حدثنا' not in s[i:pos]
t=clean(rows[48457]).split(a['pairs'][1][0])[1].split('قال السهيلي')[0]
assert 'وهذا منقطع' in t and 'عن رجل عنها' in t and 'مجاهد' not in t
assert not a['variant_identity_verified']
print('PASS')
