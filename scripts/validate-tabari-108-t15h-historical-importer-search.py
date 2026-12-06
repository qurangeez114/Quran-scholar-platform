#!/usr/bin/env python3
"""Validate the T15h bounded historical-importer search checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "T15h"
assert d["preflight"]["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert [p["number"] for p in d["preflight"]["open_relevant_prs"]] == [470, 489, 492]
assert d["preflight"]["closure_matrix"] == {
    "dated": "2026-11-11",
    "source_level_claims": 74,
    "active_holds": 48,
    "complete_scholars": 0,
    "publish_ready": False,
}
live = d["preflight"]["live_readback"]
assert live["project_ref"] == "ylosytbxpzxzwfzjpaej"
assert live["tafsir_entries_total"] == 54992 and live["surah_108_entries"] == 27
assert live["tafsir_accuracy_analysis_total"] == 331 and live["surah_108_accuracy_rows"] == 0
rows = live["tabari_surah_108_rows"]
assert [r["id"] for r in rows] == [5261, 5262, 5263]
assert all(r["source_url"] == "310" for r in rows)
assert len({r["sha256"] for r in rows}) == 3
assert all(len(r["sha256"]) == 64 for r in rows)
assert d["holds"]["active_holds"] == 48 and d["holds"]["cleared"] == 0
assert d["holds"]["surah_108_source_claims"] == 74
assert d["status"]["live_database"].startswith("read-only")
assert d["status"]["published"] == "no" and d["status"]["deployed"] == "no"
assert d["finding"].startswith("source_url='310' remains an unresolved legacy identifier")
assert d["next_bounded_step"].startswith("If available, inspect a dated historical importer/ETL artifact")
assert not any("UPDATE" in a.upper() or "INSERT" in a.upper() or "DELETE" in a.upper()
               for a in [d["action_taken"], d["finding"]])
print("T15h checkpoint validation: PASS")
