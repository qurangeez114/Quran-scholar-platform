"""Arguments: REST 108:1 JSON, KSU, Quran.com, Bukhari 4964, Muslim 400a texts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-shayban-2026-12-20.json','ibn-kathir-108-river-routes-2026-12-20.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
for i,lang in enumerate(('ar','en','bukhari','muslim')):
    src=a['sources'][i]
    for s in [pathlib.Path(sys.argv[i+2]).read_text()]+([rows[src['row']]] if i<2 else []):
        s=' '.join(re.sub(r'【[0-9]+†|[】ً-ْـ،,:."«»*\u200f]','',s).split())
        for anchor in a[lang]:
            assert anchor in s,(lang,anchor)
            s=s.split(anchor,1)[1]
print('PASS five hashes and six witnesses')
