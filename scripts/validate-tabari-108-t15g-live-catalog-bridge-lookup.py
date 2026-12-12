#!/usr/bin/env python3
"""Validate the bounded Tabari T15g live-catalog lookup checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t15g-live-catalog-bridge-lookup-2026-12-01"
assert d["pull_request"]["number"] == 489
assert d["pull_request"]["state"] == "open" and d["pull_request"]["draft"] is True
m = d["preflight"]["blocker_matrix"]
assert (m["source_level_claims"], m["active_holds"], m["cleared_holds"]) == (74, 48, 0)
assert m["publication_ready"] is False and m["advance_to_surah_107"] is False
assert d["preflight"]["six_scholar_readiness"]["complete_scholars"] == 0
assert d["preflight"]["open_pr_review_submissions"] == {"470": 0, "489": 0, "492": 0}
assert d["live_read_only"]["entries_total"] == 54992
assert d["live_read_only"]["surah108_entries"] == 27
assert d["live_read_only"]["accuracy_total"] == 331
assert d["live_read_only"]["surah108_accuracy_rows"] == 0
assert d["live_read_only"]["writes"] == 0
assert d["live_read_only"]["catalog_results"] == {
    "external_link_map_tabari_310": 0,
    "tabari_source_id_310": 0,
    "tabari_source_catalog_id_1": 1,
    "tabari_book_id_310": 0,
    "tabari_book_id_54": 1,
    "ancient_sources_s108_tabari": 0,
}
assert [r["id"] for r in d["live_read_only"]["tabari_rows"]] == [5261, 5262, 5263]
assert all(r["source_url"] == "310" for r in d["live_read_only"]["tabari_rows"])
assert d["live_read_only"]["tabari_rows"][0]["sha256"] == "2eae44dd583cc8562eeda7d40aafeeecddd22b3b73055dcfec1363b6c27c87f4"
assert d["status"]["tabari_active_holds"] == 8
assert d["status"]["chapter_active_holds"] == 48 and d["status"]["holds_cleared"] == 0
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_changed"] is False
assert any("not the historical origin" in x for x in d["findings"]["established"])
print("PASS: T15g confirms only a bounded live catalog gap; no production or publication state advanced")
