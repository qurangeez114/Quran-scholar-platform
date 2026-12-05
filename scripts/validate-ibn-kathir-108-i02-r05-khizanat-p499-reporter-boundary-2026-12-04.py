#!/usr/bin/env python3
"""Validate the bounded Ibn Kathir R05 p.499 reporter boundary checkpoint."""
import json, sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r05-khizanat-p499-reporter-boundary-2026-12-04"
assert d["project"]["supabase_project_id"]=="ylosytbxpzxzwfzjpaej"
assert d["repository_preflight"]["target_pull_request"]==492
assert d["repository_preflight"]["blocker_matrix"]=={"source_level_claims":74,"active_holds":48,"cleared_holds":0}
assert d["claim"]["claim_id"]=="108-I02-R05" and d["claim"]["live_entry_id"]==48457
k=next(a for a in d["source_anchors"] if a["source"].startswith("Khizanat, Ibn Kathir"))
assert "وقال ابن جرير" in k["finding"] and "سليمان بن هلال" in k["finding"]
live=next(a for a in d["source_anchors"] if a["source"].startswith("Live Supabase"))
assert "56aa011d81a20c7c3a557d76a6305007" in live["finding"] and "NULL" in live["finding"]
assert d["status"]["staged"] and not d["status"]["reviewed"] and not d["status"]["published"]
assert not d["status"]["live_changed"] and d["live_read_only"]["writes"]==0
assert d["unresolved_holds"]=={"source_level_claims":74,"active_holds":48,"cleared":0,"claim_hold":"active"}
print("PASS: R05 p.499 reporter boundary, live row hash, and held publication lifecycle")
