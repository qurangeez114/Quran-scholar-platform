"""Pass REST entries, analysis and Turki digital excerpt including footnote 3, then Mizzi 5117 and Tabarani 2959."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-turki-mizzi-2026-12-30.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
q=clean(Path(sys.argv[3]).read_text()).split('ابن البرقي',1)[1]
assert d['turki']['reading'].replace('حرام','حرام (٣)') in q
note=q.split('(٣) في م:',1)[1].split('وينظر',1)[0]
assert [n for _,n in d['turki']['variants']]==re.findall(r'\(([ء-ي]+)\)',note)
assert 'وفى ت: (٢) (عرام) وفى ت (٣): (عزام)' in note
for i,key in enumerate([5261,48457]):
    assert d['barqi']['readings'][i] in clean(r[key]).split('ابن البرقي')[1].split('عن عبد الرحمن الأعرج')[0]
assert not re.search('hamza|barqi|usama',r[11079],re.I)
assert d['controls']['holds']==48 and not d['status']['published']
assert 'الجرح والتعديل (٣/ ٢٨٢)' in q
assert 'تهذيب الكمال (٢٤/ ٥٨٣)' in q
m=d['mizzi']
bio=clean(Path(sys.argv[4]).read_text()).split('5117')[1]
head,links=bio.split('روى عن :',1)
sources,students=links.split('روى عنه :',1)
assert m['subject'] in head and m['from'] in sources and m['student'] in students
parallel=clean(Path(sys.argv[5]).read_text()).split('٢٩٥٩')[1]
assert ' ثنا '.join([d['tabarani']['opening'],m['student'],m['subject']])+' قال '+d['barqi']['readings'][1] in parallel
assert not d['barqi']['identity_resolved']
print('PASS')
