"""Pass tqa8.pdf and a 108:1 id/content JSON array. Manual scan collation, not OCR."""
import json,pathlib,hashlib,sys,unicodedata
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-i02-r11-taybah-500-2026-12-18.json','ibn-kathir-108-i02-r11-tabari-boundary-2026-12-18.json']]
for k in ('controls','live','status','route','sources'):
    assert a[k]==b[k]
w=a['print']
assert hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest()==w['sha256']
rows={r['id']:r['content'] for r in json.load(open(sys.argv[2]))}
def norm(t):
    return ' '.join(''.join(c if c.isalpha() else ' ' for c in t if not unicodedata.combining(c)).split())
for i,k in [(48457,'arabic_md5'),(5261,'tabari_md5'),(11079,'ibn_kathir_content_md5_each')]:
    assert hashlib.md5(rows[i].encode()).hexdigest()==a['live'][k]
s=norm(rows[48457])
start=s.index('يعقوب القمي عن حفص بن حميد عن شمر بن عطية')
segment=s[start:s.index('وحدثنا أبو كريب',start)]
pos=0
for t in w['anchors']:
    pos=segment.index(t,pos)+len(t)
for note in w['apparatus']:
    assert note['lemma'] in segment and note['reading'] not in segment
assert 'وحصباؤه' in norm(rows[5261])
print('PASS')
