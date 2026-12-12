#!/usr/bin/env python3
"""Validate T44's bounded source-registry vs legacy source_url namespace finding."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t44-source-registry-vs-legacy-source-url-310-boundary-2026-11-30"
assert d["repository"] == "qurangeez114/Quran-scholar-platform"
assert d["pull_request"]["number"] == 489
assert d["pull_request"]["state"] == "open" and d["pull_request"]["draft"] is True
assert d["pull_request"]["merged"] is False
p = d["preflight"]
assert p["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert p["blocker_matrix"]["source_level_claims"] == 74
assert p["blocker_matrix"]["active_holds"] == 48
assert p["blocker_matrix"]["cleared_holds"] == 0
assert p["six_scholar_readiness"]["complete_scholars"] == 0
assert p["six_scholar_readiness"]["publication_ready"] is False
assert p["six_scholar_readiness"]["advance_to_surah_107"] is False
assert p["tabari"]["source_level_claims"] == 18 and p["tabari"]["active_holds"] == 8
assert p["tabari"]["independent_reviews_on_pr_489"] == 0
a = d["source_anchors"]
dist = next(x for x in a if "grouped distribution" in x["source"])
assert "4,611 rows" in dist["finding"] and "103 distinct suras" in dist["finding"]
catalog = next(x for x in a if "sources row id=1" in x["source"])
assert "url is NULL" in catalog["finding"]
book = next(x for x in a if "books row id=54" in x["source"])
assert "does not map source_url='310'" in book["finding"]
tree = next(x for x in a if "recursive Git tree" in x["source"])
assert "9,242 paths" in tree["locator"]
assert "not proof of no external" in tree["finding"]
rows = next(x for x in a if "Sūrah 108 Tabari row" in x["source"])
assert all(x in rows["finding"] for x in ["5261–5263", "source_url='310'", "c7008e66655d6b5138a26da25e2744d3"])
assert d["finding"]["not_established"] and any("original" in x for x in d["finding"]["not_established"])
assert d["status"]["source_id_mapping"] == "unresolved"
assert d["status"]["independent_scholarly_review"] == "pending"
assert d["status"]["human_approval"] == "pending"
assert d["status"]["published"] is False and d["status"]["live_changed"] is False
assert d["status"]["ui_validation"] == "not performed"
assert d["unresolved_holds"] == {"source_level_claims": 74, "active_holds": 48, "cleared": 0, "tabari_active_holds": 8}
assert d["live_read_only"]["read_only"] is True and d["live_read_only"]["writes"] == 0
assert d["live_read_only"]["counts"] == {"tafsir_entries_total": 54992, "surah108_entries": 27, "tafsir_accuracy_analysis_total": 331, "surah108_accuracy_rows": 0}
print("PASS: Tabari source registries remain distinct from legacy source_url='310'; source mapping unresolved and all 48 holds active.")
