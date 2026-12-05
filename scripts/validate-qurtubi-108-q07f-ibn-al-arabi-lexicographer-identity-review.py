#!/usr/bin/env python3
"""Validate Q07-F attribution scope and identity; no database writes."""
import json
from pathlib import Path

P = Path(__file__).parents[1] / "data/tafsir/staging/qurtubi-108-q07f-ibn-al-arabi-lexicographer-identity-review-2026-11-29.json"
D = json.loads(P.read_text(encoding="utf-8"))

assert D["schema_version"] == "qh-qurtubi-108-q07f-lexicographer-identity-review-v1"
assert D["target"] == {
    "surah": 108, "ayah": 2, "scholar": "al-Qurtubi",
    "claim_id": "108-Q07", "subclaim_id": "108-Q07-F",
    "unit": "reported_lexical_definition_and_person_identity",
}
assert D["preflight"]["six_scholar_source_claims"] == 74
assert D["preflight"]["active_chapter_holds"] == 48
assert D["preflight"]["resolved_holds"] == 0
assert D["preflight"]["publication_ready_rows"] == 0
assert D["pull_request"]["number"] == 470
assert D["pull_request"]["state"] == "open" and D["pull_request"]["draft"]
assert not D["pull_request"]["merged"]
ar, en = D["live_read_only"]["witnesses"]
assert (ar["id"], ar["language"], ar["row_md5"]) == (13240, "ar", "3d2217a0c2f75f6efc3f01b0b64c41cd")
assert (en["id"], en["language"], en["row_md5"]) == (38031, "en", "3ed8c6131721eb40bfd56416ad88be28")
assert ar["source_url"] == en["source_url"] == "671"
assert ar["source_url_kind"] == en["source_url_kind"] == "legacy_numeric_source_identifier_not_url"
assert "ابن الأعرابي" in ar["anchor"] and "Ibn al-A'rabi" in en["anchor"]
identity = D["finding"]["identity"]
assert identity["person_named"] == "Ibn al-A'rabi (ابن الأعرابي), lexicographer"
assert "Muhammad ibn Ziyad" in identity["biographical_identification"]
assert "543 AH" in identity["distinct_person"]
assert "الأعرابي and العربي differ" in identity["orthographic_boundary"]
assert "no transmission route" in D["finding"]["qurtubi_attribution_scope"]
assert len(D["finding"]["wording_comparison"]) == 3
assert "no correction proposed" in D["finding"]["translation_finding"]
assert "does not by itself establish" in D["finding"]["lineage_limit"]
source_ids = {s["id"] for s in D["sources"]}
assert {"qurtubi_islamweb_108_2", "lisan_al_arab_nahr_islamweb", "ibn_al_arabi_lexicographer_dorar", "ibn_al_arabi_jurist_islam_museum"} <= source_ids
status = D["status"]
assert status["source_review"] == "bounded_source_review_complete"
assert status["staging"] == "staged_in_open_draft_pr"
assert status["independent_review"] == "not_observed" and status["scholarly_approval"] == "pending"
assert status["publication"] == "not_published" and status["ui_validation"] == "pending_publication"
assert status["live_database"] == "unchanged_read_only"
assert status["holds_cleared"] == 0
assert not any(status[k] for k in ("sql_executed", "pr_merged", "deployed", "chapter_complete", "advance_to_surah_107"))
assert D["unresolved_holds"] == [f"108-QURTUBI-SCHOLAR-H{i:02d}" for i in range(1, 9)]
print("PASS: Q07-F identity, attribution, variants, and hold guards")
