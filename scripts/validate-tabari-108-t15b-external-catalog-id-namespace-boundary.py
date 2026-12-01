#!/usr/bin/env python3
"""Validate the T15b provider-catalog namespace boundary checkpoint."""
import json
import sys
from pathlib import Path

data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert data["checkpoint_id"] == "tabari-108-t15b-external-catalog-id-namespace-boundary-2026-11-30"
assert data["target"]["claim_id"] == "108-T15"
assert data["preflight"]["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
matrix = data["preflight"]["blocker_matrix"]
assert (matrix["source_level_claims"], matrix["active_holds"], matrix["cleared_holds"]) == (74, 48, 0)
ready = data["preflight"]["six_scholar_readiness"]
assert ready["complete_scholars"] == 0 and ready["publication_ready"] is False
assert ready["advance_to_surah_107"] is False
live = data["live_read_only"]
assert live["performed"] is True and live["writes"] == 0
assert live["tabari_rows"] == [5261, 5262, 5263]
assert live["surah108_entries"] == 27 and live["surah108_accuracy_rows"] == 0
by_id = {r["id"]: r for r in data["source_anchors"] if r["source"] == "Live Supabase public.tafsir_entries read-only"}
assert "source_url='310'" in by_id["Live Supabase public.tafsir_entries read-only"]["finding"]
repo_catalog = data["source_anchors"][0]["finding"] + data["source_anchors"][1]["finding"]
assert "ID 310 as Russian Tafsir As-Saadi" in repo_catalog
assert "Tabari as ID 37" in repo_catalog
assert data["finding"]["not_established"][0].startswith("The historical source")
state = data["state"]
assert state["source_url_mapping"] == "unresolved"
assert state["chapter_claims"] == 74 and state["chapter_active_holds"] == 48
assert state["cleared_holds"] == 0 and state["tabari_active_holds"] == 8
assert state["independent_scholarly_review"] == "pending"
assert state["human_approval"] == "pending"
assert state["published"] is False and state["ui_validated"] is False and state["live_changed"] is False
assert data["staging_status"].startswith("addendum to existing draft PR #489")
print("PASS: upstream ID 310 remains provider-specific; live Tabari source_url mapping remains unresolved and all holds stay active.")
