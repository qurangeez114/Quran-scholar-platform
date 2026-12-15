import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert (d["scope"]["sura"],d["scope"]["aya"],d["scope"]["claim_id"])==(108,1,"108-W01")
assert d["scope"]["voice"]=="reported_only" and d["scope"]["transmission_route_action"]=="none"
assert "disputed" in d["scope"]["attribution"]
assert d["english"]["row_id"]==29980 and len(d["english"]["sha256"])==64
assert d["baseline"]=={"claims":74,"active_holds":48,"resolved_holds":0,"complete_scholars":0}
assert d["hold_changes"]==0 and d["status"]["database_writes"]==0 and d["status"]["published"] is False
assert d["status"]["independent_review"]=="pending" and d["status"]["ui_validation"] is False
print("PASS: W01 inclusion and separate river reading staged; disputed attribution and holds preserved.")
