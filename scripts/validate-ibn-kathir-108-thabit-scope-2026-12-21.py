"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, KSU 157–168 and Muslim 162a Arabic report."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-thabit-scope-2026-12-21.json','ibn-kathir-108-sharik-isra-2026-12-20.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[3]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub(r'【[0-9]+†|[】ً-ْـ،,:."«»*\u200f-]','',s).split())
q,m=[clean(pathlib.Path(x).read_text()) for x in sys.argv[4:]]
for s,src in zip([q,m],a['sources'][-2:]):
    assert not re.search('نهر|أنهار|كوثر',s)
    for t in [src['chain'],src['opening'],'السماء السابعة','سدرة المنتهى','حتى استحييت']:
        s=s.split(t,1)[1]
assert 'شيبان بن فروخ عن حماد بن سلمة بهذا السياق وهو أصح من سياق شريك' in q
assert a['xref']['anchor'] in clean(rows[48457]) and a['en'][0] in rows[11079]
print('PASS counts hashes bounded accounts and attribution')
