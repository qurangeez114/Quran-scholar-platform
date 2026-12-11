#!/usr/bin/env python3
"""Validate T68's lexicon-scope boundary without promoting a translation."""
import json
import sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="qurtubi-108-q07c-nahirah-sihah-page824-semantic-range-boundary-2026-11-30"
assert d["repository"]=="qurangeez114/Quran-scholar-platform"
assert d["pull_request"]["number"]==470 and d["pull_request"]["state"]=="open"
assert d["pull_request"]["draft"] is True and d["pull_request"]["merged"] is False
p=d["preflight"]
assert p["latest_main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert p["chapter_matrix"]["source_level_claims"]==74
assert p["chapter_matrix"]["active_holds"]==48 and p["chapter_matrix"]["cleared_holds"]==0
assert p["six_scholar_readiness"]["complete_scholars"]==0
assert not p["six_scholar_readiness"]["publication_ready"] and not p["six_scholar_readiness"]["advance_to_surah_107"]
assert p["qurtubi"]["active_holds"]==8 and p["independent_reviews_on_pr_470"]==0
src=next(x for x in d["source_anchors"] if x["source"].startswith("al-Jawhari"))
assert src["locator"].startswith("printed page 824; vol.2")
assert "النحيرة as the last day of a month" in src["observed"]
assert "slaughtered" in src["observed"]
live=d["live_read_only"]
assert live["select_only"] is True and live["writes"]==0
assert (live["surah108_entries"],live["surah108_accuracy_rows"])==(27,0)
assert live["rows"][0]["md5"]=="3d2217a0c2f75f6efc3f01b0b64c41cd"
assert live["rows"][1]["md5"]=="3ed8c6131721eb40bfd56416ad88be28"
assert all(x["source_url"]=="671" for x in live["rows"])
f=d["finding"]
assert "distinct calendrical lexical use" in f["supported"]
assert any("exact Qurtubi dialogue" in x for x in f["not_established"])
assert any("raising hands" in x for x in f["not_established"])
assert any("approved for publication" in x for x in f["not_established"])
assert d["status"]["independent_scholarly_review"]=="pending"
assert d["status"]["human_approval"]=="pending"
assert d["status"]["published"] is False and d["status"]["live_changed"] is False
assert d["status"]["ui_validated"] is False and d["status"]["q07c"]=="held"
h=d["unresolved_holds"]
assert h["source_level_claims"]==74 and h["active_holds"]==48 and h["cleared"]==0
assert h["qurtubi_active_holds"]==8 and h["source_id_671_mapping"]=="unresolved"
print("PASS: T68 records the lexical range without claiming a contextual translation or changing live data.")
