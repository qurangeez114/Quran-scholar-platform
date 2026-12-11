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
    assert d["status"] == "staged_print_section_and_registry_probe_review_pending"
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

    meta = d["additional_source_recheck"]["source_metadata_recheck"]
    assert meta["live_entry_id"] == 11079
    assert meta["source_url_field_value"] == "774"
    assert meta["source_url_field_semantics"].startswith("numeric source key")
    assert meta["source_name"] == "Tafsir Ibn Kathir (abridged)"
    assert meta["content_md5"] == live["english_md5"]
    cross = meta["source_id_crosscheck"]
    assert cross["rows_for_source_id"] == 6235 and cross["surahs_covered"] == 114
    assert cross["surah108_rows"] == 3 and cross["english_rows"] == 6235
    assert cross["distinct_source_names"] == 1
    assert "does not identify a print edition" in cross["inference_limit"]
    q = meta["quran_com_digital_witness"]
    assert q["url"] == "https://quran.com/al-kawthar/1/tafsirs/en-tafisr-ibn-kathir"
    assert q["displayed_title"] == "Ibn Kathir (Abridged) Tafsir: Al-Kawthar Ayah 1"
    assert q["tafsir_scope_label"].endswith("108:1 to 108:3")
    assert q["direct_page_anchors"]["anas_bukhari_report"] == "lines 68-73"
    assert q["page_identifies_abridged_digital_witness"] is True
    assert q["page_identifies_print_edition_or_translator"] is False
    assert "selection policy" in meta["finding"]
    assert meta["proposition_count_effect"] == 0
    assert meta["status"] == "staged_source_metadata_and_digital_witness_identified_review_pending"

    edition = d["additional_source_recheck"]["print_edition_recheck"]
    pub = edition["publisher_record"]
    assert pub["publisher"] == "Darussalam"
    assert pub["book_editor"] == "Shaykh Safi-ur-Rahman Mubarakpuri"
    vol = edition["volume10_witness"]
    assert vol["imprint"].startswith("Darussalam; second edition")
    assert vol["table_of_contents_locator"].startswith("The Tafsir of Surat Al-Kawthar, printed p. 606")
    assert "No matches" in vol["route_search"]["result"]
    assert "source-key 774 lineage" in vol["route_search"]["limitation"]
    scan = vol["scan_inspection"]
    assert scan["printed_pages_visually_inspected"] == ["606", "607", "608", "609", "610", "611"]
    assert scan["pdf_viewer_pages_1based_for_printed_pages"] == {
        "606": 608, "607": 609, "608": 610, "609": 611, "610": 612, "611": 613
    }
    assert "Printed p.606" in scan["section_start"]
    assert "Printed p.611" in scan["section_end"]
    assert "not visible anywhere" in scan["route_check"]
    assert scan["independently_reviewed"] is False
    assert scan["authentication"] == "not assessed"
    assert "coverage/selection boundary only" in scan["finding_scope"]
    assert edition["source_identity_assessment"]["certainty"].startswith("Darussalam abridged edition family supported by publisher record and scanned volume imprint; no direct link from source key 774 to that edition was found in the checked catalogs; ingestion lineage remains unestablished.")
    probe = d["additional_source_recheck"]["source_key_provenance_probe"]
    assert probe["project_id"] == "ylosytbxpzxzwfzjpaej"
    assert probe["access"] == "SELECT-only" and probe["no_write"] is True
    assert probe["live_english_row"]["source_url"] == "774"
    assert probe["live_english_row"]["content_md5"] == "5593d647a3c023779db6fe6b778325e5"
    assert [(x["table"], x["result_rows"]) for x in probe["catalogs_checked"]] == [
        ("sources", 0), ("source_references", 0), ("research_sources", 0)
    ]
    assert "inspected public source catalogs do not link" in probe["finding"]
    assert "not exhaustive" in probe["repo_search"]["limitation"]
    assert d["live_readback"]["accuracy_analysis_query"]["row_count"] == 0
    assert d["live_readback"]["row_verification"]["rows"][0]["id"] == 11079
    assert d["live_readback"]["row_verification"]["rows"][1]["id"] == 48457
    assert edition["proposition_count_effect"] == 0
    assert edition["status"] == "staged_print_section_and_registry_probe_selection_review_pending"

    policy = d["additional_source_recheck"]["publisher_methodology_scope_recheck"]
    assert policy["source_url"] == "https://darussalam.in/products/tafsir-ibn-kathir-abridged-10-volumes-set"
    assert policy["source_anchor"] == "Detailed Description, lines 122-123"
    assert "translated and condensed" in policy["publisher_general_description"]
    assert "free of weak hadith" in policy["publisher_general_description"]
    assert "does not link live numeric source key 774 or English row 11079" in policy["scope_limit"]
    assert policy["r09_omission_reason"] == "not established"
    assert policy["grading_of_r09"] == "not assessed"
    assert policy["selection_policy_link_to_this_report"] == "not established"
    assert "Do not transfer the Arabic single-volume" in policy["inference_guard"]
    assert policy["proposition_count_effect"] == 0
    assert policy["source_text_changed"] is False
    assert policy["status"] == "staged_general_publisher_description_only_specific_route_rationale_unestablished"
    assert d["publisher_methodology_scope_status"] == "staged_review_pending"
    unresolved = "Darussalam's general 'free of weak hadith' product description does not identify why the Aisha/R09 route is absent from live English row 11079; no R09 grading or omission rationale is established."
    assert unresolved in d["unresolved"]

    version_scope = policy["edition_specific_crosscheck"]
    en_version = version_scope["english_ten_volume"]
    ar_version = version_scope["arabic_single_volume"]
    implication = version_scope["implication_for_live_english_row"]
    assert en_version["source_url"] == "https://darussalam.uk/products/tafsir-ibn-kathir-english-10-volume-set"
    assert "English 10-volume" in en_version["page_identity"]
    assert "no route-specific selection note" in en_version["methodology_scope"]
    assert ar_version["source_url"] == "https://darussalam.uk/products/al-misbah-al-munir-tafsir-ibn-e-kathir"
    assert "single-volume Arabic" in ar_version["page_identity"]
    assert "keeps sahih/hasan reports and reduces weak material" in ar_version["general_method"]
    assert "separate from the English 10-volume edition" in ar_version["cross_version_boundary"]
    assert implication["source_key"] == "774" and implication["live_entry_id"] == 11079
    assert implication["source_to_print_edition_link"] == "not established"
    assert implication["whether_arabic_single_volume_selection_method_applies_to_english_set"].startswith("not established")
    assert implication["r09_omission_reason"] == "not established"
    assert implication["r09_grading"] == "not assessed"
    assert version_scope["status"] == "staged_cross_version_methodology_boundary_route_rationale_unestablished"
    note = "Darussalam UK describes its Arabic single-volume abridgment as retaining sahih/hasan reports and reducing weak material, but its product page calls the English 10-volume set a separate translated and expanded edition. The English page does not give a route-specific R09 omission reason, and source key 774 is not linked to either print edition."
    assert note in d["unresolved"]

    hist = d["additional_source_recheck"]["retained_importer_history_probe"]
    assert hist["main_commit"] == d["repository_preflight"]["main_commit"]
    by_path = {x["path"]: x for x in hist["files_reviewed"]}
    assert len(by_path["seed_ibn_kathir_arabic.py"]["history"]) == 1
    assert "Arabic-only seeder" in by_path["seed_ibn_kathir_arabic.py"]["content_scope"]
    assert "Does not establish English row 11079" in by_path["seed_ibn_kathir_arabic.py"]["relevance"]
    assert len(by_path["import_last_five_fidelity_review.py"]["history"]) == 2
    assert "110–114" in by_path["import_last_five_fidelity_review.py"]["content_scope"]
    assert "do not account for live English key 774/row 11079" in hist["finding"]
    assert hist["mapping_established"] is False
    assert "not an exhaustive" in hist["limitation"]


    catalog = d["additional_source_recheck"]["database_catalog_lineage_probe"]
    assert catalog["access"] == "SELECT-only"
    assert catalog["schema_check"]["catalogs"] == "public.sources, public.source_references, public.research_sources"
    assert catalog["results"] == {
        "sources_table_row_count": 56, "sources_id_774_rows": 0,
        "source_references_id_774_rows": 0,
        "research_sources_rows_where_record_id_11079_or_source_id_774": 0
    }
    assert "no row keyed 774" in catalog["finding"]
    assert "does not cover deleted data" in catalog["limitation"]
    assert "not a navigable URL" in catalog["source_key_semantics"]
    assert "Request the original English tafsir ingestion manifest" in d["next_bounded_step"]

    usage = d["additional_source_recheck"]["live_source_key_usage_recheck"]
    assert usage["access"] == "SELECT-only"
    assert usage["rows"] == [{
        "source_url": "774", "source_name": "Tafsir Ibn Kathir (abridged)",
        "scholar_key": "ibn_kathir", "language": "en", "row_count": 6235,
        "first_surah": 1, "last_surah": 114, "surah108_row_count": 3
    }]
    assert usage["edition_mapping"] == "not established"
    assert usage["ingestion_lineage"] == "not established"
    assert "generic source_name do not identify" in usage["interpretation_limit"]

    repo_search = d["additional_source_recheck"]["repository_source_key_search"]
    assert repo_search["default_branch_commit"] == d["repository_preflight"]["main_commit"]
    assert repo_search["search_scope"].startswith("GitHub code search on the default branch")
    assert [q["results_returned"] for q in repo_search["queries"]] == [20, 6, 20]
    assert repo_search["no_mapping_inferred"] is True
    assert "not an exhaustive audit" in repo_search["limitation"]
    assert "Request the original English tafsir ingestion manifest" in d["next_bounded_step"]

    print_witness = d["additional_source_recheck"]["english_print_witness_recheck"]
    printed = print_witness["printed_witness"]
    guidance = print_witness["guideline_scope"]
    identifiers = print_witness["identifier_crosscheck"]
    assert print_witness["source_url"] == "https://adviceforparadise.com/media/books/Tafsir_Ibn_Kathir_Vol._10.pdf#page=1"
    assert printed["title"] == "Tafsir Ibn Kathir (Abridged), Volume 10"
    assert printed["edition"] == "Second edition, July 2003"
    assert printed["publisher"] == "Darussalam"
    assert printed["volume_10_isbn"] == "9960-892-92-1 / 9789960892924"
    assert printed["set_isbn"] == "9960-892-71-9"
    assert printed["relevant_section"].startswith("Printed pp. 15-16")
    assert "do not directly assess this specific chain" in guidance["r09_chain_overlap"]
    assert guidance["no_r09_grade_inferred"] is True
    assert guidance["no_route_selection_reason_inferred"] is True
    assert identifiers["darussalam_uk_english_product_page_isbn"] == "9789960892726"
    assert identifiers["identifiers_match"] is False
    assert "Ministry of Religious Affairs" in identifiers["official_catalog_crosscheck"]["record"]
    gov = identifiers["official_catalog_crosscheck"]
    assert gov["relation_to_scanned_title_page"].startswith("matches the scan's set and volume 10 ISBNs")
    assert gov["relation_to_live_source_key_774"] == "not established"
    assert "corroborates the scan's 2003 bibliographic identity" in identifiers["discrepancy_interpretation"]
    assert "does not map live source key 774" in identifiers["discrepancy_interpretation"]
    assert "corroborates the scan's set/volume ISBNs" in print_witness["staged_finding"]
    assert print_witness["status"] == "staged_historical_print_identity_crosschecked_source_key_mapping_pending"
    assert print_witness["live_source_key"] == "774"
    assert print_witness["live_english_row_id"] == 11079
    assert print_witness["source_key_to_scanned_print_edition_link"] == "not established"
    assert print_witness["status"] == "staged_historical_print_identity_crosschecked_source_key_mapping_pending"

    tree_probe = d["additional_source_recheck"]["repository_tree_importer_probe"]
    assert tree_probe["main_commit"] == "b10046e7de34b9dc07362a9658e005834d680771"
    assert tree_probe["current_tree_matches"] == 48
    assert tree_probe["mapping_established"] is False
    assert tree_probe["omission_rationale_established"] is False
    assert tree_probe["holds_cleared"] == 0
    assert len(tree_probe["reviewed_candidates"]) == 5
    assert any("not an all-surah English ingestion workflow" in row["finding"]
               for row in tree_probe["reviewed_candidates"])
    assert "not exhaustive" in tree_probe["limitation"]
    assert "source key 774" in tree_probe["next_step"]

    generic = tree_probe["generic_loader_audit"]
    assert len(generic["current_tree_reviewed"]) == 6
    assert any(x["path"] == "batch_tafsir_accuracy.py" and "does not ingest" in x["scope"]
               for x in generic["current_tree_reviewed"])
    assert generic["mapping_established"] is False
    assert generic["omission_rationale_established"] is False
    assert generic["holds_cleared"] == 0
    assert "Request the original English tafsir ingestion manifest" in d["next_bounded_step"]

    git_history = d["additional_source_recheck"]["git_history_probe"]
    relevant = git_history["relevant_manifest_commits"]
    assert relevant[0]["sha"] == "a2f658afdc2005e0402a38878f8bf97548887fec"
    assert "duplicated across verse rows" in relevant[0]["finding"]
    assert "database_written=false" in relevant[0]["finding"]
    assert "does not identify source-key 774" in relevant[0]["effect_on_R09"]
    assert relevant[1]["sha"] == "398570ee2f684caa0ea3f0b9ce5f7a7f3fddcc0f"
    assert "Jalalayn" in relevant[1]["finding"]
    assert "not an Ibn Kathir English ingestion workflow" in relevant[1]["finding"]
    assert "not a complete all-history audit" in git_history["search_scope_note"]
    assert git_history["source_key_mapping_established"] is False
    assert git_history["omission_rationale_established"] is False
    assert git_history["holds_cleared"] == 0
    git_paths = {x["path"]: x for x in git_history["paths_reviewed"]}
    assert git_paths["extract_last5_tafsir.py"]["commits_returned"] == 11
    assert "final-five" in git_paths["extract_last5_tafsir.py"]["scope"]
    assert git_paths["seed_ibn_kathir_arabic.py"]["commits_returned"] == 1
    assert "Arabic-only" in git_paths["seed_ibn_kathir_arabic.py"]["scope"]
    assert git_paths["batch_tafsir_accuracy.py"]["commits_returned"] == 15
    assert "not source-text ingestion" in git_paths["batch_tafsir_accuracy.py"]["scope"]
    assert git_paths[".github/workflows/tafsir-fidelity-batch.yml"]["earliest_relevant_commit"] == "5171391e23c671f51572f968987bfabf1b8e015a"
    assert "selected currently tracked" in git_history["scope_limit"]
    assert "Request the original English tafsir ingestion manifest" in d["next_bounded_step"]

    public_ids = d["additional_source_recheck"]["public_tafsir_resource_id_crosscheck"]
    assert public_ids["live_source_key"] == "774"
    assert [x["resource_id"] for x in public_ids["public_resource_witnesses"]] == [169, 35]
    assert all(x["resource_id"] != int(public_ids["live_source_key"]) for x in public_ids["public_resource_witnesses"])
    assert public_ids["proposition_count_effect"] == 0 and public_ids["holds_cleared"] == 0
    assert "do not establish the platform's local key registry" in public_ids["limit"]
        paired = d["additional_source_recheck"]["paired_english_rows_recheck"]
    assert paired["access"] == "SELECT-only" and paired["live_write"] is False
    assert [x["id"] for x in paired["rows"]] == [11079, 11080, 11081]
    assert {x["content_md5"] for x in paired["rows"]} == {"5593d647a3c023779db6fe6b778325e5"}
    assert {x["content_length"] for x in paired["rows"]} == {8683}
    assert "does not identify the English print edition" in paired["finding"]
    hist_search = d["additional_source_recheck"]["historical_loader_search"]
    assert hist_search["main_commit"] == "b10046e7de34b9dc07362a9658e005834d680771"
    assert hist_search["recursive_tree"]["paths_scanned"] == 9248
    assert hist_search["recursive_tree"]["truncated"] is False
    assert hist_search["recursive_tree"]["filtered_ingestion_candidates_outside_108_109"] == 9
    assert [x["results"] for x in hist_search["commit_searches"]] == [0, 0, 0]
    assert "remains unlocated" in hist_search["conclusion"]
    assert hist_search["holds_cleared"] == 0
    assert "Request the original English tafsir ingestion manifest" in d["next_bounded_step"]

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
    print("PASS: R09 source/print/registry checks and publisher-methodology scope limit staged; no omission rationale inferred, no hold cleared, no live write.")
