"""Arguments: 108:1 REST JSON, Usul 130–131, Hadi editorial note."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-bayhaqi-locators-2026-12-20.json','ibn-kathir-108-yunus-bayhaqi-130-2026-12-20.json']]
for k in ('controls','live','status','claim','parallel'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def read(i):
    return ' '.join(re.sub('[ً-ْ،,:«»]','',open(sys.argv[i]).read()).split())
s=read(2).split('١٣٠ -')[1].split('١٣١ -')[0]
assert '⦗١١٧⦘' in s and a['locator_review'][0]['anchor'] in s
for x in a['parallel']['anchors']:
    s=s.split(x,1)[1]
note=read(3).split('ورواه عيسى بن عبد الله عن ابن أبي نجيح')[1]
assert note.startswith(' '+a['locator_review'][1]['anchor'])
assert 'البيهقي في البعث رقم (143)' in note and not a['alias_verified']
print('PASS')
