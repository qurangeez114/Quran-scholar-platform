"""Pass an offline JSON array of 108:1 id/content rows."""
import json,pathlib,hashlib,sys,unicodedata
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-i02-r11-corroboration-2026-12-18.json','ibn-kathir-108-i02-r11-jawzi-670-2026-12-18.json']]
for k in ('controls','live','status','route','sources','secondPrint'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
def norm(i):
    return ' '.join(''.join(c if c.isalpha() else ' ' for c in rows[i] if not unicodedata.combining(c)).split())
s,t=norm(48457),norm(5261)
def cut(s,l,r):
    i=s.index(l)
    return s[i:s.index(r,i)]
prev=cut(s,'وقال ابن جرير حدثنا أبو كريب حدثنا وكيع عن سفيان','وحدثنا ابن حميد')
r11=cut(s,'يعقوب القمي عن حفص بن حميد','وحدثنا أبو كريب')
for phrase in a['scopeComparison']['r11OnlyWithinPair']:
    assert phrase in r11 and phrase not in prev
v='الآنية عدد نجوم السماء'
assert v in prev.split('وقال إسرائيل')[1] and v not in r11
one=cut(t,'ثنا وكيع عن سفيان عن أبي إسحاق','حدثنا وكيع عن إسرائيل')
two=cut(t,'حدثنا وكيع عن إسرائيل','قال ثنا وكيع عن أبي جعفر')
three=t[t.index('ثنا مهران عن سفيان عن أبي إسحاق'):][:115]
assert 'در مجوف' in one and 'شاطئاه' not in one and v not in one
assert v in two and 'شاطئاه الدر المجوف' in three
print('PASS')
