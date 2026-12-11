import json
from pathlib import Path

p = Path("data/tafsir/staging/qurtubi-108-q07f-edition-locator-lineage-boundary-2026-11-29.json")
d = json.loads(p.read_text(encoding="utf-8"))
assert d["pull_request"]["number"] == 470 and d["pull_request"]["draft"] is True
assert d["target"]["claim_id"] == "108-Q07" and d["target"]["ayah"] == 2
assert d["preflight"]["blocker_matrix"]["source_level_claims"] == 74
assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
assert d["preflight"]["six_scholar_readiness"]["qurtubi_active_holds"] == 8
assert len(d["live_read_only"]["witnesses"]) == 2
assert all(w["source_url"] == "671" for w in d["live_read_only"]["witnesses"])
assert all(w["source_url_kind"] == "legacy_numeric_source_identifier_not_url" for w in d["live_read_only"]["witnesses"])
assert d["live_read_only"]["accuracy_analysis_rows_for_surah_108"] == 0
assert "printed p.219" in d["findings"]["locator"]
assert "not inspected" in d["findings"]["boundary"]
assert "remain unresolved" in d["findings"]["lineage"]
assert d["status"]["live_database"] == "read_only_unchanged"
assert d["status"]["sql_executed"] is False and d["status"]["pr_merged"] is False
assert d["status"]["publication"] == "not_published" and d["status"]["holds_cleared"] == 0
assert len(d["unresolved_holds"]) >= 6
assert d["validation"]["local_result"] == "pass"
print("PASS: Q07-F edition-locator checkpoint and hold/status invariants")
