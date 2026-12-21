"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Quranpedia 108 and KSU 17 text."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-sharik-isra-2026-12-20.json','ibn-kathir-108-ibn-tahir-2026-12-20.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[3]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub(r'[ً-ْـ،,:."«»*\u200f-]','',s).split())
q,f=[clean(pathlib.Path(x).read_text()) for x in sys.argv[4:]]
assert 'انظر تفسير أول سورة الإسراء' in q
for s in [q,clean(rows[48457])]:
    for t in ['سليمان بن هلال','يشم ترابه',a['ar'][1],a['xref']['anchor'],'مخرج في الصحيحين']:
        s=s.split(t,1)[1]
for t in a['sources'][-1]['anchors']:
    f=f.split(t,1)[1]
assert a['en'][0] in rows[11079]
print('PASS counts hashes ordered cross-reference and assessment')
