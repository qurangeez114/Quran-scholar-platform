"""Arguments: 108:1 REST JSON and UTF-8 paragraph beginning ونحوه ما عزاه السهيلي through end of 292."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-ajluni-292-2026-12-19.json','ibn-kathir-108-sound-2111-2026-12-19.json']]
for k in ('controls','live','status','route','direct_daraqutni_verified','upper_chain'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،]','',s).split())
s=clean(open(sys.argv[2]).read())
pos=0
for anchor in a['sources'][-1]['ordered']:
    pos=s.index(anchor,pos)+len(anchor)
short=s.split('يقوي الرفع')[1].split('قال ابن كثير')[0]
assert short.startswith(' ما رواه الدارقطني عن عائشة بلفظ')
assert not any(x in short for x in a['route'][:-1])
assert ' عن '.join(a['route']) in clean(rows[48457])
assert not a['independent_chain_demonstrated']
print('PASS')
