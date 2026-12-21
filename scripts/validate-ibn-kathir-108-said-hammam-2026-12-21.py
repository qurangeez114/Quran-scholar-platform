"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Quranpedia, Tabari, 6581 and abridgment texts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-said-hammam-2026-12-21.json','ibn-kathir-108-thabit-scope-2026-12-21.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[3]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub(r'[ً-ْـ،,:."«»*\u200f-]','',s).split())
q,t,h,e=[pathlib.Path(x).read_text() for x in sys.argv[4:]]
assert '٣٠/٢٠٨' in q
for src,txt in zip(a['sources'],[q,t]):
    for s in [txt,rows[src['row']]]:
        segment=clean(s).split(src['chain'],1)[1][:260]
        for key in [a['ar'][0],src['gift'],a['ar'][1]]:
            assert key in segment,key
            segment=segment.split(key,1)[1]
for key in a['sources'][2]['anchors']:
    assert key in clean(h),key
assert a['en'][0] in e and a['en'][0] in rows[11079]
print('PASS counts hashes speaker variants and abridgment')
