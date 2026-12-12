#!/usr/bin/env python3
"""Validate T43's bounded source_url='310' distribution and ID namespace boundary."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t43-source-url-310-corpus-distribution-and-id-namespace-2026-11-30"
assert d["repository"] == "qurangeez114/Quran-scholar-platform"
assert d["pull_request"]["number"] == 489
assert d["pull_request"]["state"] == "open" and d["pull_request"]["draft"] is True
assert d["pull_request"]["merged"] is False
p = d["preflight"]
assert p["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert p["chapter_matrix"]["source_level_claims"] == 74
assert p["chapter_matrix"]["active_holds"] == 48 and p["chapter_matrix"]["cleared_holds"] == 0
assert p["six_scholar_readiness"]["complete_scholars"] == 0
assert p["six_scholar_readiness"]["publication_ready"] is False
assert p["six_scholar_readiness"]["advance_to_surah_107"] is False
assert p["tabari"]["source_level_claims"] == 18 and p["tabari"]["active_holds"] == 8
assert p["tabari"]["independent_reviews_on_pr_489"] == 0
distribution = d["live_read_only"]["source_url_310_distribution"]
assert distribution == {"rows": 4611, "distinct_suras": 103, "scholar_key": "tabari", "source_name": "Tafsir al-Tabari", "language": "ar", "distinct_source_url_values": 1}
assert len(d["live_read_only"]["s108_rows"]) == 3
assert all(x["source_url"] == "310" for x in d["live_read_only"]["s108_rows"])
assert [x["md5"] for x in d["live_read_only"]["s108_rows"]] == [
    "c7008e66655d6b5138a26da25e2744d3",
    "a27aae6e8678b6a2a3f6ccd285276a2d",
    "57ca9390256ba18c29b9eaa60c0dd61e",
]
assert d["live_read_only"]["read_only"] is True and d["live_read_only"]["writes"] == 0
anchors = d["source_anchors"]
script = next(x for x in anchors if x["source"].endswith("extract_last5_tafsir.py"))
assert "reporting_work_id" in script["finding"] and "source_url" in script["finding"]
assert "does not provide a mapping" in script["finding"]
assert "not itself a navigable URL" in d["finding"]["supported"]
assert any("original ETL/import" in x for x in d["finding"]["not_established"])
assert d["status"]["source_id_mapping"] == "unresolved"
assert d["status"]["independent_scholarly_review"] == "pending"
assert d["status"]["human_approval"] == "pending"
assert d["status"]["published"] is False and d["status"]["live_changed"] is False
assert d["status"]["ui_validation"] == "not performed"
assert d["unresolved_holds"]["source_level_claims"] == 74
assert d["unresolved_holds"]["active_holds"] == 48 and d["unresolved_holds"]["cleared"] == 0
assert d["unresolved_holds"]["tabari_active_holds"] == 8
print("PASS: corpus distribution does not imply source_url crosswalk; all 48 holds remain active.")
