"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Quranpedia, Tabari and Bukhari 7517 texts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-sulayman-2026-12-20.json','ibn-kathir-108-tayba-locator-2026-12-20.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[3]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub(r'【[0-9]+†|[】ً-ْـ،,:."«»*\u200f-]','',s).split())
q,t,y=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
assert 'تفسير الطبري (٣٠/٢٠٧)' in q
for src,txt in zip(a['sources'],[q,t]):
    for s in [txt,clean(rows[src['row']])]:
        tail=s.split('ابن وهب عن '+src['name']+' عن شريك بن أبي نمر قال سمعت أنس بن مالك')[1][:450]
        assert all(x in tail for x in a['ar'])
assert 'حدثني سليمان عن شريك بن عبد الله' in y and a['ar'][0] in y
assert a['en'][0] in rows[11079]
print('PASS counts hashes chain variants and omission')
