#!/usr/bin/env python3
"""Validate Jalalayn J05 vs Tabari attribution boundary; no route inheritance."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="jalalayn-108-j05-tabari-route-comparison-boundary-2026-12-04"
assert d["claim"]["claim_id"]=="108-J05" and d["claim"]["live_entry_id"]==23673
assert d["preflight"]["source_claims"]==74 and d["preflight"]["active_holds"]==48 and d["preflight"]["holds_cleared"]==0
t=next(x for x in d["source_anchors"] if x["source"].startswith("Al-Tabari"))
assert "فقال بعضهم" in t["finding"] and "not a route present in the Jalalayn clause" in t["finding"]
j=next(x for x in d["source_anchors"] if x["source"].startswith("Jalalayn"))
assert "no narrator, originator, or transmission route" in j["finding"]
assert d["live_read_only"]["md5"]=="bfc428d0a843cf72c672275e26f1d49f"
assert d["live_read_only"]["source_url"]=="864" and d["live_read_only"]["writes"]==0
assert not d["status"]["published"] and not d["status"]["live_changed"]
assert d["unresolved_holds"]["cleared"]==0 and d["unresolved_holds"]["active_holds"]==48
print("PASS: J05 passive-report boundary, Tabari route separation, and unchanged held lifecycle")
