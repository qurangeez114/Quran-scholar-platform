#!/usr/bin/env python3
"""Validate the staged Qurtubi 108:2 question/reply gloss boundary checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "qurtubi-108-q07c-nahirah-reported-reply-context-boundary-2026-11-30"
assert d["repository"] == "qurangeez114/Quran-scholar-platform"
assert d["pull_request"]["number"] == 470
assert d["pull_request"]["state"] == "open" and d["pull_request"]["draft"] is True
assert d["pull_request"]["merged"] is False
p = d["preflight"]
assert p["chapter_matrix"]["source_level_claims"] == 74
assert p["chapter_matrix"]["active_holds"] == 48 and p["chapter_matrix"]["cleared_holds"] == 0
assert p["six_scholar_readiness"]["complete_scholars"] == 0
assert p["six_scholar_readiness"]["publication_ready"] is False
assert p["six_scholar_readiness"]["advance_to_surah_107"] is False
assert p["qurtubi"]["active_holds"] == 8 and p["qurtubi"]["independent_reviews_on_pr_470"] == 0
anchors = d["source_anchors"]
assert any("KSU" in x["source"] and "602" in x["locator"] for x in anchors)
assert any("IslamWeb" in x["source"] and "195" in x["locator"] for x in anchors)
assert all("raising hands" in x["finding"] or "raising hands" in " ".join(x["textual_anchors"]) for x in anchors)
live = d["live_read_only"]
assert live["select_only"] is True and live["writes"] == 0
assert live["table_counts"]["surah108_entries"] == 27
assert live["table_counts"]["surah108_accuracy_rows"] == 0
rows = {r["id"]: r for r in live["rows"]}
assert rows[13240]["content_md5"] == "3d2217a0c2f75f6efc3f01b0b64c41cd"
assert rows[38031]["content_md5"] == "3ed8c6131721eb40bfd56416ad88be28"
assert rows[13240]["source_url"] == rows[38031]["source_url"] == "671"
assert "not an explicit lexical gloss" in d["finding"]["supported"]
assert any("translation error" in x for x in d["finding"]["not_established"])
assert d["status_ledger"]["independent_scholarly_review"] == "pending"
assert d["status_ledger"]["human_approval"] == "pending"
assert d["status_ledger"]["published"] is False
assert d["status_ledger"]["live_changed"] is False
assert d["status_ledger"]["claim_status"] == "held"
assert d["unresolved_holds"]["active_holds"] == 48
assert d["unresolved_holds"]["cleared"] == 0
assert d["unresolved_holds"]["qurtubi_active_holds"] == 8
print("PASS: question/reply placement is recorded without a lexical ruling, hold clearance, or live change.")
