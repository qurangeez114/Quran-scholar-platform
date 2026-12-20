"""Arguments: REST 108:1 JSON and Takmil p.11 Arabic text."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-takmil-11-2026-12-20.json','ibn-kathir-108-hannad-141-2026-12-20.json']]
for k in ('controls','live','status','claim','pairs','page680_verified'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
t=clean(rows[5261])
joint=' و'.join(a['joint'])+' قالا ثنا أبو جعفر الرازي عن '+a['pairs'][0][0]
assert t.count(joint)==1 and t.index(joint)<t.index(a['pairs'][1][0])
s=clean(open(sys.argv[2]).read())
for anchor in a['sources'][-1]['anchors']:
    s=s.split(anchor,1)[1]
print('PASS')
