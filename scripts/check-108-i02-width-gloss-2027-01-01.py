"""REST entries, analysis, tqa8.pdf, Quranpedia and Mihrab HTML in source order."""
import sys,json,hashlib,re,html
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-width-gloss-2027-01-01.json').read_text())
entries,analysis,pdf,ik,tab=map(Path,sys.argv[1:])
rows=json.loads(entries.read_text())
r={x['id']:x['content'] for x in rows}
v=d['live']
assert len(rows)==len(r)==27 and json.loads(analysis.read_text())==[]
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
a=d['source']
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==a['sha256']
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s.replace('-',' - ')).split())
phrase=' - '.join(a[k] for k in ('reply','aside','continuation'))
for key,path in [(48457,ik),(5261,tab)]:
    digital=html.unescape(re.sub('<[^>]*>',' ',path.read_text()))
    for witness in (r[key],digital):
        part=norm(witness).split('أخبرني أبو عمارة',1)[1]
        assert part.index('يدعى الكوثر')<part.index('فقال')<part.index(phrase)<140
assert 'وَعَرْضُهُ' in r[5261]
assert norm(r[48457]).split(phrase)[1].lstrip(' ".').startswith(a['after'])
assert a['after'] not in norm(r[5261]) and 'هنأك الله' in norm(r[5261])
assert not re.search(r'\b(Hamza|Khawla|coral|emeralds?)\b',r[11079],re.I)
print('PASS')
