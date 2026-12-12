#!/usr/bin/env python3
"""Validate T45's bounded live source-catalog namespace check."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t45-live-source-registry-lookup-boundary-2026-11-30"
assert d["repository"] == "qurangeez114/Quran-scholar-platform"
assert d["pull_request"]["number"] == 489
assert d["pull_request"]["state"] == "open" and d["pull_request"]["draft"] is True
assert d["pull_request"]["merged"] is False
p = d["preflight"]
assert p["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert p["blocker_matrix"]["source_level_claims"] == 74
assert p["blocker_matrix"]["active_holds"] == 48 and p["blocker_matrix"]["cleared_holds"] == 0
assert p["six_scholar_readiness"]["complete_scholars"] == 0
assert p["six_scholar_readiness"]["publication_ready"] is False
assert p["six_scholar_readiness"]["advance_to_surah_107"] is False
assert p["tabari"]["source_level_claims"] == 18 and p["tabari"]["active_holds"] == 8
sources = next(x for x in d["source_anchors"] if x["source"] == "Supabase public.sources, read-only")
assert "id=1" in sources["finding"] and "url NULL" in sources["finding"]
assert "No row id=310 matched" in sources["finding"]
books = next(x for x in d["source_anchors"] if x["source"] == "Supabase public.books, read-only")
assert "books.id=54" in books["finding"] and "No book id=310 matched" in books["finding"]
ancient = next(x for x in d["source_anchors"] if x["source"] == "Supabase public.ancient_sources, read-only")
assert "returned zero rows" in ancient["finding"] and "does not imply absence" in ancient["finding"]
tree = next(x for x in d["source_anchors"] if x["source"] == "QuranHikma main recursive Git tree, pinned")
assert "9,242 paths" in tree["locator"] and "bounded filename scan" in tree["finding"]
rows = next(x for x in d["source_anchors"] if x["source"] == "Live Sūrah 108 Tabari tafsir_entries rows")
assert all(v in rows["finding"] for v in ["5261–5263", "source_url='310'", "c7008e66655d6b5138a26da25e2744d3"])
assert d["status"]["source_id_mapping"] == "unresolved"
assert d["status"]["independent_scholarly_review"] == "pending"
assert d["status"]["human_approval"] == "pending"
assert d["status"]["published"] is False and d["status"]["live_changed"] is False
assert d["unresolved_holds"] == {"source_level_claims": 74, "active_holds": 48, "cleared": 0, "tabari_active_holds": 8}
assert d["live_read_only"]["read_only"] is True and d["live_read_only"]["writes"] == 0
assert d["live_read_only"]["counts"] == {"tafsir_entries_total": 54992, "surah108_entries": 27, "tafsir_accuracy_analysis_total": 331, "surah108_accuracy_rows": 0}
print("PASS: source catalog IDs are not a source_url crosswalk; 310 remains unresolved and all holds stay active.")
