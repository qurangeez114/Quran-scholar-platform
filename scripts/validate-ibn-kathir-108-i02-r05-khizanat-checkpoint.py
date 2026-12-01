#!/usr/bin/env python3
"""Validate the bounded Ibn Kathir S108 I02-R05 evidence checkpoint."""
import json
import sys
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "data/tafsir/staging/ibn-kathir-108-i02-r05-khizanat-edition-text-check-2026-12-01.json"
)
data = json.loads(path.read_text(encoding="utf-8"))
assert data["checkpoint_id"] == "S108-IBN-KATHIR-I02-R05-KHIZANAT-EDITION-TEXT-CHECK-2026-12-01"
assert data["claim"]["claim_id"] == "108-I02-R05"
assert data["claim"]["live_entry_id"] == 48457
assert data["baseline"]["source_level_claims"] == 74
assert data["baseline"]["active_holds"] == 48
assert data["baseline"]["holds_cleared"] == 0
assert data["baseline"]["waived_holds"] == 0
assert data["baseline"]["publication_ready_rows"] == 0
assert data["live_read_only"]["tafsir_entries_surah_108_rows"] == 27
assert data["live_read_only"]["tafsir_accuracy_analysis_surah_108_rows"] == 0
assert data["live_read_only"]["database_writes"] == 0
assert data["status_ledger"]["live_database_changed"] is False
assert data["status_ledger"]["published"] is False
assert data["status_ledger"]["ui_validated"] is False
assert data["reviewer_approval"]["independent_scholarly_review"] == "pending"
assert len(data["source_anchors"]) == 15
edition = next(item for item in data["source_anchors"] if item["role"] == "edition_bearing_text_and_footnote_witness")
assert edition["footnote_mapping"] == "web endnote 10 -> print note (7) -> al-Tabari 30/207"
assert "vol. 24 p. 682" in data["next_bounded_target"]
waq = next(item for item in data["source_anchors"] if item["role"] == "catalog_corroboration_and_unread_scan")
attempt = waq["scan_retrieval_attempt_2026_12_01"]
assert attempt["original_url"] == "https://archive.org/download/FP43005/tqa8.pdf"
assert "no scan bytes/page image inspected" in attempt["retrieval_result"]
assert "not evidence of text absence" in attempt["evidence_boundary"]
names = {item.get("observed_name") for item in data["source_anchors"]}
assert {"سليمان بن هلال", "سليمان بن بلال"} <= names
assert any(item["role"] == "edition_bearing_digital_text_witness" for item in data["source_anchors"])
assert any(item["role"] == "quoted_source_digital_witness" for item in data["source_anchors"])
turki = next(item for item in data["source_anchors"] if item["role"] == "al_turki_edition_metadata_and_surah_locator")
assert "Dar Hajr" in turki["locator"] and "1422/2001" in turki["locator"]
secondary = next(item for item in data["source_anchors"] if item["role"] == "secondary_correction_note_identifying_turki_locator")
assert "24/682" in secondary["locator"] and secondary["observed_name"] == "سليمان بن بلال"
old_edition = next(item for item in data["source_anchors"] if item["role"] == "separate_30_207_edition_and_text_witness")
assert "30" in old_edition["locator"] and old_edition["observed_name"] == "سليمان بن بلال"
assert any("exact page 682 scan/text was not opened" in item for item in data["finding_boundary"]["established"])
assert "vol. 24 p. 682" in data["next_bounded_target"]
turath_api = next(item for item in data["source_anchors"] if item["role"] == "alternate_print_page_interface_discovery_not_queried")
assert "printed page" in turath_api["locator"]
assert "no Turath MCP method" in turath_api["retrieval_result"]
assert "No OCR passage" in turath_api["evidence_boundary"]
assert "not-accessible errors" in turath_api["retrieval_result"]
assert "Hilal/Bilal" in turath_api["evidence_boundary"]
assert any("unqueried printed-page retrieval method" in item for item in data["finding_boundary"]["not_established"])
islamweb = next(item for item in data["source_anchors"] if item["role"] == "third_portal_print_pagination_text_witness_not_scan")
assert islamweb["observed_name"] == "سليمان بن هلال"
assert "printed page 499" in islamweb["locator"] and "edition/editor" in islamweb["relationship"]
assert "no physical scan" in islamweb["evidence_boundary"]
islamland = next(item for item in data["source_anchors"] if item["role"] == "dar_taybah_volume8_pdf_access_failure")
assert "12.7 MB" in islamland["retrieval_result"]
assert "not page content or absence" in islamland["evidence_boundary"]
assert any("Islamweb's volume-8 digital text" in item for item in data["finding_boundary"]["established"])
assert any("independent edition" in item for item in data["finding_boundary"]["not_established"])
crosspost = next(item for item in data["source_anchors"] if item["role"] == "same_archive_scan_mirror_catalog_crosspost")
assert "tqa8.pdf" in crosspost["locator"] and "1420/1999" in crosspost["locator"]
assert "not an independent textual witness" in crosspost["relationship"]
viewer = next(item for item in data["source_anchors"] if item["role"] == "google_viewer_scan_access_attempt")
assert ">10 MB" in viewer["retrieval_result"] and "Loading" in viewer["retrieval_result"]
assert "No edition-bearing title page" in viewer["evidence_boundary"]
assert any("Dar Taybah volume-8 scan via the archive" in item for item in data["finding_boundary"]["not_established"])
print("PASS: S108 I02-R05 evidence, hold, and no-live-write invariants")
