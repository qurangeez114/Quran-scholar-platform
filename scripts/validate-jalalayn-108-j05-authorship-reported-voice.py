#!/usr/bin/env python3
"""Offline invariant checks for the staged J05 author/report checkpoint."""
import hashlib, json
from pathlib import Path

DATA = Path("data/tafsir/staging/jalalayn-108-j05-authorship-reported-voice-2026-12-02.json")
d = json.loads(DATA.read_text(encoding="utf-8"))
assert d["scope"]["claim_id"] == "108-J05" and d["scope"]["verse"] == 3
assert d["scope"]["surah"] == 108 and d["scope"]["scholar_key"] == "jalalayn"
live = d["live_read_only_witness"]
assert (live["id"], live["sura"], live["aya"], live["scholar_key"]) == (23673,108,3,"jalalayn")
assert live["source_url_value"] == "864"
assert "legacy numeric source identifier" in live["source_url_interpretation"]
content = live["content"]
assert hashlib.md5(content.encode()).hexdigest() == live["md5"]
assert hashlib.sha256(content.encode()).hexdigest() == live["sha256"]
assert "this was revealed regarding al-‘Āsī b. Wā’il" in content
arabic = d["source_anchors"][0]["arabic_anchor"]
assert "نزلت في العاصي بن وائل" in arabic and "عند موت ابنه القاسم" in arabic
assert "قال" not in arabic and "عن فلان" not in arabic
assert d["source_finding"]["textual_authorship"].startswith("The Jalalayn passage")
assert "not a source narrator/originator" in d["source_finding"]["report_provenance"]
assert d["existing_staged_voice_fields"]["mufassir_own_position"] == "reported_only"
assert d["existing_staged_voice_fields"]["originating_voice_type"] == "exegete_own_view"
assert d["existing_staged_voice_fields"]["transmission_route_action"] == "none"
assert d["closure_baseline"]["claims"] == 74
assert d["closure_baseline"]["active_holds"] == 48
assert d["closure_baseline"]["resolved_holds"] == 0
assert d["closure_baseline"]["jalalayn"]["active_holds"] == 8
assert d["closure_baseline"]["jalalayn"]["resolved_holds"] == 0
ledger = d["status_ledger"]
assert ledger["staged"] is True
assert ledger["independent_review"] == "pending"
assert ledger["human_approval"] == "pending"
assert ledger["published"] is False
assert ledger["database_written"] is False
assert ledger["live_rows_modified"] is False
assert ledger["ui_validated"] is False
assert ledger["chapter_complete"] is False
assert all(s["url"].startswith("https://") for s in d["source_anchors"])
probe = d["read_only_crosswalk_probe"]
assert probe["status"] == "unmapped_within_checked_surfaces"
assert probe["source_url_value"] == "864" and probe["database_written"] is False
surfaces = {x["surface"]: x["result"] for x in probe["checked_surfaces"]}
assert "No row id=864" in surfaces["public.sources"]
assert "row id=54" in surfaces["public.sources"]
assert "row id=55" in surfaces["public.books"]
assert surfaces["public.research_sources"] == "0 rows"
assert surfaces["public.research_items"] == "0 rows"
assert surfaces["public.book_entries"] == "0 rows"
assert surfaces["public.external_link_map"] == "0 rows"
assert "does not prove" in probe["conclusion"]
assert len(probe["target_live_rows"]) == 3
print("PASS J05: voice boundary, live hashes, 864 crosswalk probe, and all 48/8 holds preserved")
