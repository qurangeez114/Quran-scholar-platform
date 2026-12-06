#!/usr/bin/env python3
"""Validate the bounded Qurtubi 108-Q07-E staging checkpoint; never changes live data."""
import json
from pathlib import Path

P = Path(__file__).parents[1] / "data/tafsir/staging/qurtubi-108-q07e-farra-language-report-variant-review-2026-11-29.json"
D = json.loads(P.read_text(encoding="utf-8"))

assert D["schema_version"] == "qh-qurtubi-108-q07e-language-report-variant-review-v1"
assert D["target"] == {
    "surah": 108, "ayah": 2, "scholar": "al-Qurtubi",
    "claim_id": "108-Q07", "subclaim_id": "108-Q07-E",
    "unit": "linguistic_usage_example",
}
assert D["preflight"]["source_claims"] == 74
assert D["preflight"]["active_holds"] == 48
assert D["preflight"]["resolved_holds"] == 0
assert D["preflight"]["publication_ready_rows"] == 0
assert D["pull_request"]["number"] == 470
assert D["pull_request"]["state"] == "open"
assert D["pull_request"]["draft"] and not D["pull_request"]["merged"]
assert len(D["live_read_only"]["witnesses"]) == 2
ar, en = D["live_read_only"]["witnesses"]
assert (ar["id"], ar["language"], ar["row_md5"]) == (13240, "ar", "3d2217a0c2f75f6efc3f01b0b64c41cd")
assert (en["id"], en["language"], en["row_md5"]) == (38031, "en", "3ed8c6131721eb40bfd56416ad88be28")
assert ar["source_url"] == en["source_url"] == "671"
assert ar["source_url_kind"] == en["source_url_kind"] == "legacy_numeric_source_identifier_not_url"
assert "سمعت بعض العرب" in ar["anchor_ar"]
assert "Al-Farra' said: I heard some Arabs" in en["anchor_en"]
ids = {s["source_id"] for s in D["source_anchors"]}
assert {"qurtubi_islamweb_108_2", "farra_maani_islamweb_108_2", "lisan_al_arab_nahr_islamweb", "qurtubi_quranpedia_book366_note3"} <= ids
analysis = D["analysis"]
assert len(analysis["voice_layers"]) == 2
assert "informants remain unnamed" in analysis["route_boundary"]
assert analysis["quranic_tafsir_chain"] is False
assert analysis["qurtubi_adoption"] == "not_established"
assert len(analysis["observed_variants"]) == 4
status = D["status"]
assert status["source_review"] == "bounded_source_review_complete"
assert status["staging"] == "staged_in_open_draft_pr"
assert status["independent_review"] == "not_observed"
assert status["scholarly_approval"] == "pending"
assert status["publication"] == "not_published"
assert status["ui_validation"] == "pending_publication"
assert status["live_database"] == "unchanged_read_only"
assert not any(status[k] for k in ("sql_executed", "pr_merged", "deployed", "chapter_complete", "advance_to_surah_107"))
assert status["holds_cleared"] == 0
assert D["unresolved_holds"] == [f"108-QURTUBI-SCHOLAR-H{i:02d}" for i in range(1, 9)]
print("PASS: Q07-E source voice, variant, live snapshot, and hold guards")
