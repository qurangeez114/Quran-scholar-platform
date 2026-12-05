#!/usr/bin/env python3
"""Validate T46's modern Quran Foundation resource-ID vs legacy source_url boundary."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t46-quran-foundation-api-resource-id-not-crosswalk-2026-11-30"
assert d["repository"] == "qurangeez114/Quran-scholar-platform"
assert d["pull_request"]["number"] == 489
assert d["pull_request"]["state"] == "open" and d["pull_request"]["draft"] is True
assert d["pull_request"]["merged"] is False
p = d["preflight"]
assert p["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert (p["blocker_matrix"]["source_level_claims"], p["blocker_matrix"]["active_holds"], p["blocker_matrix"]["cleared_holds"]) == (74, 48, 0)
assert p["six_scholar_readiness"]["complete_scholars"] == 0
assert p["six_scholar_readiness"]["publication_ready"] is False
assert p["six_scholar_readiness"]["advance_to_surah_107"] is False
assert p["tabari"]["source_level_claims"] == 18 and p["tabari"]["active_holds"] == 8
qf = next(x for x in d["source_anchors"] if x["source"] == "Quran Foundation Content API v4 Tafsirs resource documentation")
assert "resource id 15" in qf["finding"] and "API resource namespace only" in qf["finding"]
endpoint = next(x for x in d["source_anchors"] if x["source"] == "Quran Foundation Content API v4 tafsir-record endpoint documentation")
assert "path parameter tafsir_id" in endpoint["finding"] and "resource_id" in endpoint["finding"]
live = next(x for x in d["source_anchors"] if x["source"] == "Live Supabase public.tafsir_entries, read-only")
assert all(x in live["finding"] for x in ["source_url='310'", "4,611", "5261–5263", "c7008e66655d6b5138a26da25e2744d3"])
assert any("different, unmapped legacy" in x for x in d["finding"]["supported"])
assert any("Do not substitute" in x for x in d["finding"]["supported"])
assert any("not proof no mapping exists" in x for x in d["source_anchors"][-1]["finding"])
assert d["status"]["source_id_mapping"] == "unresolved"
assert d["status"]["independent_scholarly_review"] == "pending"
assert d["status"]["human_approval"] == "pending"
assert d["status"]["published"] is False and d["status"]["live_changed"] is False
assert d["unresolved_holds"] == {"source_level_claims": 74, "active_holds": 48, "cleared": 0, "tabari_active_holds": 8}
assert d["live_read_only"]["read_only"] is True and d["live_read_only"]["writes"] == 0
assert d["live_read_only"]["counts"] == {"tafsir_entries_total": 54992, "surah108_entries": 27, "tafsir_accuracy_analysis_total": 331, "surah108_accuracy_rows": 0}
print("PASS: Quran Foundation API ID 15 is documented in a separate namespace; live source_url='310' remains unmapped and holds remain active.")
