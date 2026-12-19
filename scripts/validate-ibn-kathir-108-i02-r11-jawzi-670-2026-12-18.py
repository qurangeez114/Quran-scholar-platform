"""Pass 07_113021.pdf and 108:1 JSON rows. Manual scan transcription; no OCR."""
import json,pathlib,hashlib,sys,unicodedata
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-i02-r11-jawzi-670-2026-12-18.json','ibn-kathir-108-i02-r11-taybah-500-2026-12-18.json']]
for k in ('controls','live','status','route','sources','print'):
    assert a[k]==b[k]
w=a['secondPrint']
assert hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest()==w['sha256']
assert w['anchors'][1:]==a['print']['anchors']
rows={r['id']:r['content'] for r in json.load(open(sys.argv[2]))}
s=' '.join(''.join(c if c.isalpha() else ' ' for c in rows[48457] if not unicodedata.combining(c)).split())
start=s.index('يعقوب القمي عن حفص بن حميد عن شمر بن عطية')
segment=s[start:s.index('وحدثنا أبو كريب',start)]
pos=0
for t in w['anchors']:
    pos=segment.index(t,pos)+len(t)
assert w['note7']['qualification'] not in segment
for note in a['print']['apparatus']:
    assert note['lemma'] in segment and note['reading'] not in segment
print('PASS')
