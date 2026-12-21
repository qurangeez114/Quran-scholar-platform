"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Quranpedia and Bukhari 4946,4964 texts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-tayba-locator-2026-12-20.json','ibn-kathir-108-ascent-index-2026-12-20.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[3]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub(r'【[0-9]+†|[】ً-ْـ،,:."«»*\u200f-]','',s).split())
q,x,y=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
page=q.split('— 498 —')[1].split('— 499 —')[0]
note=a['sources'][-2]
assert 'المجوف (٤)' in page and 'وهذا لفظ البخاري (٥)' in page
assert '(٤) في م أ '+note['variant'] in page
assert '(٥) صحيح البخاري برقم ('+note['note5']+')' in page
assert a['sources'][-1]['anchor'] in x and 'هذا الكوثر' not in x
assert all(t in y for t in a['bukhari']) and 'هذا الكوثر' in y
assert a['ar'][1] in clean(rows[48457]) and a['en'][1] in clean(rows[11079])
print('PASS counts hashes variants and locator contrast')
