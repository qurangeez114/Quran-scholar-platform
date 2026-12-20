"""Arguments: 108:1 REST JSON, ABLibrary p.253 and Zakkar text including signed introduction."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-yunus-415-editors-2026-12-20.json','ibn-kathir-108-yunus-415-2026-12-20.json']]
for k in ('controls','live','status','claim','pairs','page680_verified'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,:]','',s).split())
for i,w in enumerate(a['edition_check']):
    s=clean(open(sys.argv[2+i]).read())
    assert w['metadata'] in s
    if not i:
        s=s.split('415 نا يونس')[1].split('416 نا يونس')[0]
    segment=s.split('قال ابن أبي نجيح وقالت عائشة ')[1].split('خرير ذلك النهر')[0]
    assert segment.split(' ليس أحد')[0]==w['reading']
assert a['edition_check'][1]['reading'].replace(' في ',' ',1)==a['edition_check'][0]['reading']
print('PASS')
