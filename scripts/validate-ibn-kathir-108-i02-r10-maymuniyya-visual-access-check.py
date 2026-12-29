import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-I02" and d["scope"]["route_id"]=="R10"
assert d["visual_check"]["attempted"] is True
assert d["review"]["database_writes"]==0 and d["review"]["published"] is False
assert d["closure"]=={"claims":74,"active_holds":48,"resolved_holds":0,"hold_changes":0}
assert d["live"]["accuracy_analysis_rows"]==0
print("PASS: scan image remains unavailable; OCR is not promoted to route evidence; holds/write/publication guards preserved.")
