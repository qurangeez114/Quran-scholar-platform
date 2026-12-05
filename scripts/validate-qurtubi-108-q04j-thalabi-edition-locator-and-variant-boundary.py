#!/usr/bin/env python3
import json
from pathlib import Path
P=Path(__file__).parents[1]/"data/tafsir/staging/qurtubi-108-q04j-thalabi-edition-locator-and-variant-boundary-2026-12-03.json"
D=json.loads(P.read_text(encoding="utf-8"))
def need(c,m):
    if not c: raise ValueError(m)
need(D["schema_version"]=="quranhikma-tafsir-source-fidelity-checkpoint-v1","schema")
need(D["claim"]=={"claim_id":"108-Q04J","surah":108,"ayah":1,"subclaim_id":"qurtubi-report-source-vs-originating-authority-and-edition-locator"},"claim")
pre=D["run_preflight"]
need(pre["latest_main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02","main")
need(pre["latest_main_vs_pr_base"]["latest_main_ahead_by_commits"]==39 and not pre["latest_main_vs_pr_base"]["rebased_during_this_run"],"PR base lag")
need(pre["pr_state"]=="open_draft_unmerged" and pre["pr_has_zero_submitted_reviews"],"PR review state")
b=D["baseline"]
need((b["six_scholar_source_level_claims"],b["active_chapter_holds"],b["qurtubi_source_level_claims"],b["qurtubi_active_holds"])==(74,48,23,8),"hold baseline")
need(b["holds_cleared"]==0 and b["publication_ready_rows"]==0 and b["scholars_complete"]==0 and not b["chapter_complete"] and not b["advance_to_surah_107"],"no closure")
live=D["live_read_only"]
need(live["select_only"] and live["writes"]==0 and live["chapter_accuracy_analysis_count"]==0,"read only")
rows={x["id"]:x for x in live["paired_rows"]}
need(rows[13239]["content_md5"]=="d813e9174d86a6f60a76cb2d88d67a0c" and rows[13239]["characters"]==3383,"Arabic row")
need(rows[38030]["content_md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7" and rows[38030]["characters"]==3583,"English row")
need(rows[13239]["source_url"]==rows[38030]["source_url"]=="671","legacy ID")
loc={x["source_id"]:x for x in D["source_locators"]}
need("page 310" in loc["al_thalabi_digital_text_page"]["locator"],"ABLibrary locator")
need("page 309 before" in loc["al_thalabi_quranpedia_editioned_text"]["locator"],"Quranpedia locator")
need("معجزات أكثرت بها أهل الإجابة لدعوتك" in loc["al_thalabi_quranpedia_editioned_text"]["text_anchor"],"variant anchor")
need("not yet been collated" in loc["al_thalabi_catalog_and_scan_route"]["observation"],"scan limitation")
f=D["bounded_finding"]
need(f["qurtubi_reporting_source"]=="al-Thaʿlabī" and f["origin_marker_in_both_witnesses"]=="qīla_unnamed","reported vs origin")
need(not f["underlying_originator_identified"] and not f["oral_transmission_chain_attested"] and not f["exact_copying_route_established"],"no invented chain")
v=f["wording_difference_preserved"]
need(v["qurtubi"]=="معجزات الرب هدي بها أهل الإجابة لدعوتك" and v["al_thalabi_digital_text"]=="معجزات أكثرت بها أهل الإجابة لدعوتك","variant preserved")
align=f["digital_page_alignment"]
need(align["adjacent_pair_1"]["quranpedia_page_marker"]==308 and align["adjacent_pair_1"]["ablibrary_site_page"]==309,"adjacent page pair 1")
need(align["adjacent_pair_2"]["quranpedia_page_marker"]==309 and align["adjacent_pair_2"]["ablibrary_site_page"]==310,"adjacent page pair 2")
need(align["observed_provider_label_offset_pages"]==1 and align["digital_text_alignment_supported"] and not align["physical_scan_image_collated"],"digital crosswalk, not scan")
c=f["edition_locator_conflict"]
need(c["observed"]=={"quranpedia_page_label":309,"ablibrary_volume10_page_label":310} and not c["canonical_print_page_established"] and c["edition_or_platform_explanation_established"] and not c["scan_image_collated"],"page discrepancy")
need(not v["silent_normalization_permitted"] and f["edition_identity_between_ablibrary_transcription_and_turath_scan"]=="not_established","edition boundary")
need(f["stored_english_q04j_meaning"]=="absent_in_paired_row_38030","English absence")
val=D["validation"]
need(val["result"]=="PASS" and val["tested_on_candidate_before_staging"],"validation")
s=D["status"]
need(s["staged"] and not s["independently_reviewed"] and not s["human_approved"] and not s["published"] and not s["ui_validated"],"review gates")
need(not s["live_database_changed"] and not s["sql_executed"] and not s["pr_merged"] and not s["deployed"],"no writes")
need(len(D["unresolved_holds"])==8 and len(set(D["unresolved_holds"]))==8,"Qurtubi holds")
st={x["source_id"]:x for x in D["source_locators"]}
need("scribetools.com" in st["al_thalabi_scribetools_indexed_ocr_text"]["url"],"ScribeTools URL")
need("printed page marker 310" in st["al_thalabi_scribetools_indexed_ocr_text"]["locator"] and "Indexed OCR" in st["al_thalabi_scribetools_indexed_ocr_text"]["locator"],"OCR locator")
need(st["al_thalabi_scribetools_indexed_ocr_text"]["text_anchor"]=="وقيل: معجزات أكثرت بها أهل الإجابة لدعوتك","OCR wording")
sct=f["scribetools_textual_crosscheck"]
need(sct["corresponding_text_present"] and sct["q04j_context_page_marker"]==310 and sct["origin_marker"]=="qīla_unnamed","OCR context")
need(sct["textual_reading_corroborated"] and not sct["physical_scan_image_reviewed"] and not sct["digital_witness_independence_established"],"OCR limitations")
print("PASS: Q04J digital page crosswalk, OCR-vs-scan boundary, wording, attribution, live readback, and hold-preservation checks")
