"""Offline 108:1 JSON; compare manually transcribed anchors, not image authentication."""
import json,pathlib,hashlib,sys,unicodedata
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-i02-r11-tabari-207-2026-12-19.json','ibn-kathir-108-i02-r11-tabari-hajr-2026-12-18.json']]
for k in ('controls','live','status','route','hajr'):
    assert a[k]==b[k],k
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
def norm(i):
    return ' '.join(''.join(c if c.isalpha() else ' ' for c in rows[i] if not unicodedata.combining(c)).split())
e=a['earlier']
t,s=norm(5261),norm(48457)
segment=t[t.index(e['anchor']):].split(e['following'])[0].strip()
assert segment.endswith(e['end'])
span=a['hajr']['restoration']['span']
assert span not in segment and e['anchor'] not in s
assert 'يا أم المؤمنين '+span+' وما بطنان الجنة' in s
for i,k in [(5261,'tabari_md5'),(48457,'arabic_md5'),(11079,'ibn_kathir_content_md5_each')]:
    assert hashlib.md5(rows[i].encode()).hexdigest()==a['live'][k]
print('PASS')
