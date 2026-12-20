"""Arguments: 108:1 REST JSON, Ahmad 11996, Muslim 400a, Quran.com opening."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-anas-question-2026-12-20.json','ibn-kathir-108-anas-ahmad-11996-2026-12-20.json']]
for k in ('controls','live','status','claim','sources','ahmad'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,:."«»]','',s).split())
q=a['question']
first,second=clean(rows[48457]).split('ولفظ مسلم')
assert q['ahmad'] in first and q['muslim'] in second
assert q['ahmad'] in clean(open(sys.argv[2]).read())
assert 'ف'+q['muslim'] in clean(open(sys.argv[3]).read())
for s in (rows[11079],open(sys.argv[4]).read()):
    intro,rest=s.split(q['english_start'],1)
    assert clean(intro).endswith('the Most Merciful لقد أنزلت علي آنفا سورة (')
    assert not re.search('smil|laugh|doz',intro,re.I)
    assert rest.index('Then he recited')<rest.index(q['later'])<rest.index('We said')
print('PASS')
