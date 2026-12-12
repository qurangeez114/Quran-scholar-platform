#!/usr/bin/env python3
"""Validate bounded Tabari S108 source_url=310 repository provenance audit."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="tabari-108-t48-repository-ingestion-provenance-search-boundary-2026-11-30"
assert d["pull_request"]["number"]==489
assert d["preflight"]["latest_main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02"
m=d["preflight"]["blocker_matrix"]
assert (m["source_level_claims"],m["active_holds"],m["cleared_holds"])==(74,48,0)
assert m["publication_ready"] is False and m["advance_to_surah_107"] is False
r=d["preflight"]["six_scholar_readiness"]
assert r["complete_scholars"]==0 and r["publication_ready"] is False
assert d["target"]["claim_id"]=="108-T15"
assert len(d["source_anchors"])==6
assert d["status"]["tabari_active_holds"]==8 and d["status"]["chapter_active_holds"]==48
assert d["status"]["holds_cleared"]==0 and d["status"]["live_changed"] is False
assert d["live_read_only"]["writes"]==0
assert d["live_read_only"]["entry_ids"]==[5261,5262,5263]
assert d["live_read_only"]["source_url"]=="310"
assert d["live_read_only"]["surah108_entries"]==27
assert d["live_read_only"]["surah108_accuracy_rows"]==0
assert "not proof" in d["finding"]["search_limit"]
assert any("does not explain how S108 Tabari source_url='310'" in x["finding"] for x in d["source_anchors"])
assert d["actions"][2].startswith("No database INSERT")
print("PASS: T48 records a bounded producer search; source_id 310 remains unresolved and no hold or live row changed.")
