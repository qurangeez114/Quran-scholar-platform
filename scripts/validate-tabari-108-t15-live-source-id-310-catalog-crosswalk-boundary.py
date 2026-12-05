#!/usr/bin/env python3
"""Validate T69's scoped legacy source-ID catalog crosswalk."""
import json
import sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="tabari-108-t15-live-source-id-310-catalog-crosswalk-boundary-2026-11-30"
assert d["repository"]=="qurangeez114/Quran-scholar-platform"
assert d["branch"]=="research/tafsir-108-tabari-t02-live-recheck-20261123"
assert d["pull_request"]["number"]==489 and d["pull_request"]["state"]=="open"
assert d["pull_request"]["draft"] is True and d["pull_request"]["merged"] is False
p=d["preflight"]
assert p["latest_main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert p["chapter_matrix"]["source_level_claims"]==74
assert p["chapter_matrix"]["active_holds"]==48 and p["chapter_matrix"]["cleared_holds"]==0
assert p["six_scholar_readiness"]["complete_scholars"]==0
assert not p["six_scholar_readiness"]["publication_ready"]
assert not p["six_scholar_readiness"]["advance_to_surah_107"]
assert p["tabari"]["active_holds"]==8 and p["independent_reviews_on_pr_489"]==0
live=d["live_read_only"]
assert live["select_only"] and live["writes"]==0
assert (live["surah108_entries"],live["surah108_accuracy_rows"])==(27,0)
row=live["tabari_row"]
assert row["id"]==5263 and row["source_url"]=="310"
assert row["md5"]=="57ca9390256ba18c29b9eaa60c0dd61e"
books=next(x for x in d["catalog_checks"] if x["table"]=="public.books")
assert "id 54" in books["result"] and "No books row id 310 returned" in books["result"]
sources=next(x for x in d["catalog_checks"] if x["table"]=="public.sources")
assert "id 1" in sources["result"] and "url blank" in sources["result"]
assert "No row id 310 returned" in sources["result"]
assert next(x for x in d["catalog_checks"] if x["table"]=="public.source_references")["result"]=="No matching row returned."
assert next(x for x in d["catalog_checks"] if x["table"]=="public.ancient_sources")["result"]=="No matching row returned."
assert "not proof" in d["schema_check"]["scope_limit"]
f=d["finding"]
assert "books catalog id 54" in f["supported"]
assert "sources catalog id 1" in f["supported"]
assert any("origin or semantic meaning" in x for x in f["not_established"])
assert any("proves no mapping exists elsewhere" in x for x in f["not_established"])
b=d["baseline"]
assert (b["source_level_claims"],b["active_holds"],b["cleared"])==(74,48,0)
assert b["tabari_active_holds"]==8
s=d["review_status"]
assert s["staged"] and s["independent_review"]=="pending"
assert s["published"] is False and s["live_changed"] is False and s["ui_validated"] is False
print("PASS: T69 distinguishes the legacy 310 value from catalog IDs 54/1 and preserves unresolved source provenance.")
