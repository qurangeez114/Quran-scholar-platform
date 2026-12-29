import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-W02" and d["scope"]["aya"]==1
assert d["scope"]["voice"]=="reported_only" and d["scope"]["transmission_route_action"]=="none"
assert "disputed" in d["scope"]["attribution"]
assert d["english"]["row_id"]==29980 and len(d["english"]["sha256"])==64
assert d["baseline"]=={"claims":74,"active_holds":48,"resolved_holds":0,"complete_scholars":0}
assert d["hold_changes"]==0 and d["status"]["database_writes"]==0
assert d["status"]["published"] is False and d["status"]["independent_review"]=="pending"
print("PASS: W02 separate river gloss staged; attribution and holds preserved.")
