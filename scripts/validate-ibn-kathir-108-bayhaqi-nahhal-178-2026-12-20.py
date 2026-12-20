"""Arguments: REST 108:1 JSON, Ithaf p.500, Salsabil index."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-bayhaqi-nahhal-178-2026-12-20.json','ibn-kathir-108-bayhaqi-sayrafi-2026-12-20.json']]
for k in ('controls','live','status','claim','opening','identity','report_143_seen'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def read(i):
    return ' '.join(re.sub('[ً-ْ،]','',open(sys.argv[i]).read()).split())
t=a['teacher_check']
name=a['identity']['candidate']+' '+t['form']
s=read(2).split('(١٧٨) '+name,1)[1]
assert '(٢) '+t['note'] in s.split('وورد: '+t['form']+' (٢)',1)[1]
assert '[198] '+name in read(3)
assert a['opening']['joint'][1]+'و'==t['form'] and not t['applies_to_report_130']
print('PASS')
