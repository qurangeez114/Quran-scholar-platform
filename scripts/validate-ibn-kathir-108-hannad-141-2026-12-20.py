"""Arguments: 108:1 REST JSON, Turki 24:681 text, Hannad 141 text."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-hannad-141-2026-12-20.json','ibn-kathir-108-tabari-sound-pair-2026-12-19.json']]
for k in ('controls','live','status','claim','pairs'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,:«»]','',s).split())
note=clean(open(sys.argv[2]).read()).split('(٢) ذكره ابن كثير')[1].split('(٣)')[0]
assert 'هناد في الزهد (١٤١) عن وكيع' in note
phrase=a['pairs'][1][0]+' قالت '+a['sources'][-1]['anchor']
assert '١٤١ - حدثنا '+phrase in clean(open(sys.argv[3]).read())
for i in [5261,48457]:
    assert clean(rows[i]).count(phrase)==1
print('PASS')
