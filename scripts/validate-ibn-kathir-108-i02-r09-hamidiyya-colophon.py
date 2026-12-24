"""Check inventory vs prior record, weekday consistency and optional scan digest."""
import datetime
import hashlib
import json
import sys
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data/tafsir/staging/ibn-kathir-108-i02-r09-hamidiyya-colophon-2026-12-17.json"
d = json.loads(path.read_text())
prior = json.loads(path.with_name("ibn-kathir-108-i02-r09-hamidiyya-43-conflict-2026-12-17.json").read_text())
inv, plate = d["scan"]["inventory"], d["scan"]["plate"]
for key in ("number", "volumes", "leaves"):
    assert inv[key] == prior["comparison"][key]
year, month, day = inv["date_ah"]
assert f"{day} {plate['month']} {year}" == prior["comparison"]["copy_date_ah"]
assert month == 8 and plate["month"] == "Shaaban"
# Civil epoch in proleptic Gregorian; 30-year leap cycle, alternating 30/29 days.
elapsed = 354*(year-1) + (11*year+3)//30 + (59*(month-1)+1)//2 + day-1
date = datetime.date(622, 7, 19) + datetime.timedelta(days=elapsed)
assert date.isoformat() == d["tabular_gregorian"]
assert date.weekday() == 1 and plate["weekday"] == "Tuesday"
assert not plate["shelfmark_visible_in_caption"] and d["selected_copy"] is None
assert d["manuscript_leaf_verified"] is False
assert d["controls"] == prior["controls"] and d["controls"]["holds"] == 48
assert d["status"] == prior["status"] and not d["status"]["published"]
if len(sys.argv) == 2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == d["scan"]["sha256"]
print("PASS: inventory and Tuesday consistent; 108:1 leaf unverified")
