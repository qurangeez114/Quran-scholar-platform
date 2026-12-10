#!/usr/bin/env python3
"""Guard R09 source recheck, live row anchors, numbering limits, and holds."""

import json
import sys
from pathlib import Path


def validate(d):
    assert d["schema_version"] == "quranhikma-tafsir-route-followup-v1"
    assert (d["surah"], d["verse"], d["claim_id"], d["route_id"]) == (
        108, 1, "108-I02", "108-I02-R09"
    )
    assert d["status"] == "staged_sahih_bukhari_digital_witness_recheck_not_complete"
    assert d["independent_scholarly_review"] == "pending"
    assert d["human_approval"] == "pending"
    assert d["published"] is False and d["ui_validated"] is False
    assert d["database_written"] is False

    ik = d["ibn_kathir_witness"]["literal_chain"]
    witness = d["direct_bukhari_witness"]
    assert witness["digital_number"] == 4965
    assert "حدثنا خالد بن يزيد الكاهلي" in witness["literal_chain"]
    locator = d["ibn_kathir_witness"]
    assert "vol. 8, printed p. 500" in locator["printed_locator"]
    assert "visually verified" in locator["printed_locator"]
    scan = d["additional_source_recheck"]["scan_inspection"]
    assert scan["pdf_viewer_page_1based"] == 500
    assert scan["printed_page_number"] == "٥٠٠"
    assert scan["printed_page_visually_confirmed"] is True
    assert scan["route_match_to_staged_R09"] is True
    assert scan["authentication"] == "not assessed"
    assert locator["locator_history"]["current_verification"]["status"] == "visually_verified_against_facsimile_scan"
    history = locator["locator_history"]
    assert history["previous_recorded_locator"].endswith("p. 499; no physical scan inspected")
    assert history["status"] == "superseded_for_the_exact_R09_route_by_direct_digital_page_check"
    edition = d["additional_source_recheck"]["khizanat_edition_labelled_digital_route_locator"]
    assert edition["displayed_locator"] == "vol. 8, p. 500"
    assert edition["metadata"]["publisher"] == "Dar Taybah"
    assert edition["metadata"]["edition"] == "2nd edition, 1420 AH / 1999 CE"
    assert edition["metadata"]["source_text"] == "OpenITI"
    assert edition["exact_route_and_report_match"] is True
    assert edition["physical_scan_inspected"] is False
    assert "عن أبي عبيدة عن عائشة" in ik
    assert d["comparison"]["exact_chain_match"] is True
    assert d["comparison"]["proposition_count_effect"] == 0
    assert d["comparison"]["authentication"].startswith("collection placement verified")
    assert d["comparison"]["interface_numbering_variants"] == [4965, 4701, 4681]
    crosswalk = d["comparison"]["numbering_crosswalk"]
    assert crosswalk["witness"]["displayed_labels"]["abd_al_baqi_number"] == 4701
    assert crosswalk["witness"]["displayed_labels"]["al_bagha_number"] == 4965
    labels = {x["label"] for x in crosswalk["additional_displayed_labels"] if "label" in x}
    assert labels == {4681}
    assert "not establish a single universal numbering rule" in crosswalk["scope_note"]

    live = d["live_readback"]
    assert live["access"] == "read_only"
    assert live["arabic_entry_id"] == 48457
    assert live["arabic_md5"] == "56aa011d81a20c7c3a557d76a6305007"
    assert live["normalized_route_start_position_1based"] > 0
    raw = live["raw_content_query"]
    assert raw["arabic_bukhari_heading_position_1based"] == 6033
    assert raw["arabic_chain_start_position_1based"] == 6056
    assert raw["arabic_chain_end_position_1based"] == 6150
    assert raw["english_name_position_1based"] == 0
    assert live["normalized_mid_chain_position_1based"] == 3811
    fresh = live["raw_content_query"]["current_run_normalized_recheck"]
    assert fresh["heading_position_1based"] == 3769 and fresh["chain_start_position_1based"] == 3783
    assert fresh["mid_chain_position_1based"] == 3811
    assert fresh["content_md5"] == live["arabic_md5"]
    assert "not isnad authentication" in fresh["interpretation"]
    source_recheck = d["additional_source_recheck"]
    assert source_recheck["bukhari_lna"]["displayed_hadith_number"] == 4681
    assert source_recheck["bukhari_lna"]["chapter_number"] == 461
    assert source_recheck["al_durar"]["displayed_bukhari_label"] == 4965
    assert source_recheck["isnad_authentication"] == "not assessed"
    assert live["english_entry_id"] == 11079
    assert live["english_md5"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["english_chain_name_anchor_positions"] == [0, 0, 0, 0]
    en = d["additional_source_recheck"]["english_alignment_recheck"]
    assert en["live_entry_id"] == 11079 and en["source_url"] == "774"
    assert en["content_md5"] == live["english_md5"]
    assert en["english_anchor_checks"] == {
        "Aish": 0, "A'ish": 0, "A’ish": 0, "Khalid bin Yazid": 0,
        "Abu Ubayda": 0, "Abu Ishaq": 0, "Aisha said": 0
    }
    assert en["proposition_count_effect"] == 0
    assert en["status"] == "staged_difference_requires_independent_review"

    base = d["closure_baseline"]
    assert base["claims"] == 74 and base["active_holds"] == 48
    assert base["resolved_holds"] == 0
    assert base["ibn_kathir_active_holds"] == 8
    assert base["ibn_kathir_resolved_holds"] == 0
    assert d["repository_preflight"]["pr470"]["draft"] is True
    assert d["repository_preflight"]["pr470"]["merged"] is False


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "data/tafsir/staging/ibn-kathir-108-i02-r09-bukhari-source-recheck-2026-12-09.json"
    )
    validate(json.loads(path.read_text(encoding="utf-8")))
    print("PASS: R09 scan locator and Arabic-English coverage boundary recorded; no hold cleared or live write.")
