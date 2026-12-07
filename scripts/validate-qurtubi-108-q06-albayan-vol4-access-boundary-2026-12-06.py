#!/usr/bin/env python3
import json
from pathlib import Path
p=Path(__file__).parent.parent/"data/tafsir/staging/qurtubi-108-q06-albayan-vol4-access-boundary-2026-12-06.json"
d=json.loads(p.read_text(encoding="utf-8"))
assert d["target"]["claim_id"]=="108-Q06"
assert d["preflight"]["chapter_claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["cleared_holds"]==0
assert d["finding"]["edition_match"]=="not_established"
assert d["finding"]["pdf_retrieved"] is False
assert d["finding"]["live_source_url_671_mapped"] is False
assert d["action"]["live_rows_changed"] is False and d["action"]["sql_executed"] is False
assert d["action"]["holds_cleared"]==0 and d["action"]["published"] is False
assert d["action"]["ui_validated"] is False and d["action"]["deployed"] is False
print("PASS: alternate volume-4 catalog is not misattributed to Q06; access failure and hold preserved")
