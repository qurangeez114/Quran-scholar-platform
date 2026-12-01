#!/usr/bin/env python3
"""Validate the bounded Tabari T15f p. 208 facsimile checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t15f-nyu-page208-facsimile-crosswalk-2026-11-30"
assert d["pull_request"]["number"] == 489
assert d["pull_request"]["state"] == "open" and d["pull_request"]["draft"] is True
matrix = d["preflight"]["blocker_matrix"]
assert (matrix["source_level_claims"], matrix["active_holds"], matrix["cleared_holds"]) == (74, 48, 0)
assert matrix["publication_ready"] is False and matrix["advance_to_surah_107"] is False
assert d["preflight"]["six_scholar_readiness"]["complete_scholars"] == 0
assert d["preflight"]["open_pr_review_submissions"] == {"470": 0, "489": 0, "492": 0}
assert d["live_read_only"]["tabari_entry_id"] == 5261
assert d["live_read_only"]["source_url"] == "310"
assert d["live_read_only"]["row_sha256"] == "2eae44dd583cc8562eeda7d40aafeeecddd22b3b73055dcfec1363b6c27c87f4"
assert d["live_read_only"]["heading_substring"] == "وقال آخرون: عُنِي بالكوثر: الخير الكثير."
assert d["live_read_only"]["accuracy_total"] == 331
assert d["live_read_only"]["surah108_accuracy_rows"] == 0
seq570 = next(a for a in d["source_anchors"] if a["source"].endswith("sequence 570"))
seq571 = next(a for a in d["source_anchors"] if a["source"].endswith("sequence 571"))
assert "page number ٢٠٨" in seq570["locator"] and "page number ٢٠٩" in seq571["locator"]
assert "not a full-row" in seq570["finding"]
assert d["status"]["tabari_active_holds"] == 8
assert d["status"]["chapter_active_holds"] == 48 and d["status"]["holds_cleared"] == 0
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_changed"] is False and d["live_read_only"]["writes"] == 0
assert any("Whole-row textual equivalence" in item for item in d["findings"]["not_established"])
print("PASS: bounded T15f facsimile checkpoint; no live or publication status advanced")
