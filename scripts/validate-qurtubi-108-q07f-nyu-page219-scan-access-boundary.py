import json
from pathlib import Path

p = Path("data/tafsir/staging/qurtubi-108-q07f-nyu-page219-scan-access-boundary-2026-11-29.json")
d = json.loads(p.read_text(encoding="utf-8"))
assert d["pull_request"]["number"] == 470 and d["pull_request"]["draft"] is True
assert d["target"]["claim_id"] == "108-Q07" and d["target"]["subclaim_id"] == "108-Q07-F"
assert d["preflight"]["blocker_matrix"]["claims"] == 74
assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
assert d["preflight"]["blocker_matrix"]["resolved_holds"] == 0
assert d["preflight"]["six_scholar_readiness"]["qurtubi_active_holds"] == 8
assert len(d["live_read_only"]["witnesses"]) == 2
assert all(r["source_url"] == "671" for r in d["live_read_only"]["witnesses"])
assert all(r["source_url_kind"] == "legacy_numeric_source_identifier_not_url" for r in d["live_read_only"]["witnesses"])
assert d["live_read_only"]["accuracy_analysis_rows_for_surah_108"] == 0
assert "has not been inspected" in d["finding"]["unresolved"]
assert "not independently confirmed" in d["retrieval_attempts"][3]["result"]
assert d["status"]["live_database"] == "read_only_unchanged"
assert d["status"]["sql_executed"] is False and d["status"]["pr_merged"] is False
assert d["status"]["publication"] == "not_published" and d["status"]["holds_cleared"] == 0
assert len(d["unresolved_holds"]) == 5
assert d["validation"]["result"] == "PASS"
print("PASS: Q07-F scan-access checkpoint, source boundary, and hold invariants")
