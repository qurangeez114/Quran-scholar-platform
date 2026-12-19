"""Pass JSON array of 108:1 id/content rows. Offline only."""
import json,pathlib,hashlib,sys,unicodedata
a=json.loads((pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging/ibn-kathir-108-i02-r11-tabari-boundary-2026-12-18.json').read_text())
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
def norm(t):
    return ' '.join(''.join(c if c.isalpha() else ' ' for c in t if not unicodedata.combining(c)).split())
for w,other,key in zip(a['sources'],a['sources'][::-1],['arabic_md5','tabari_md5']):
    raw=rows[w['id']]
    assert hashlib.md5(raw.encode()).hexdigest()==a['live'][key]
    s=norm(raw)
    start=s.index(a['shared'][0])
    segment=s[start:s.index('اللؤلؤ والياقوت',s.index('ترابه المسك',start))+16]
    assert all(t in segment for t in a['shared']+w['unique'])
    assert not any(t in segment for t in other['unique'])
assert hashlib.md5(rows[11079].encode()).hexdigest()==a['live']['ibn_kathir_content_md5_each']
print('PASS')
