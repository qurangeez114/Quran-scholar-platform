#!/usr/bin/env python3
import json
from pathlib import Path
P = Path(__file__).parents[1] / "data/tafsir/staging/qurtubi-108-q04j-thalabi-edition-locator-and-variant-boundary-2026-12-03.json"
D = json.loads(P.read_text(encoding="utf-8"))
def require(ok, message):
    if not ok: raise ValueError(message)
require(D["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1", "schema")
require(D["checkpoint_id"] == "qurtubi-108-q04j-thalabi-edition-locator-and-variant-boundary-2026-12-03", "identity")
require(D["claim"]["claim_id"] == "108-Q04J" and D["claim"]["surah"] == 108 and D["claim"]["ayah"] == 1, "claim scope")
pre=D["run_preflight"]
require(pre["latest_main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02" and pre["pr_state"]=="open_draft_unmerged" and pre["pr_has_zero_submitted_reviews"], "preflight")
require(pre["q04j_new_print_locator_checkpoint_absent_before_staging"], "duplicate")
b=D["baseline"]
require((b["six_scholar_source_level_claims"],b["active_chapter_holds"],b["qurtubi_source_level_claims"],b["qurtubi_active_holds"])==(74,48,23,8), "claim/hold baseline")
require(b["holds_cleared"]==0 and b["publication_ready_rows"]==0 and b["scholars_complete"]==0 and not b["chapter_complete"] and not b["advance_to_surah_107"], "no clearance")
live=D["live_read_only"]
require(live["select_only"] and live["writes"]==0 and live["chapter_accuracy_analysis_count"]==0, "read only")
rows={x["id"]:x for x in live["paired_rows"]}
require(rows[13239]["content_md5"]=="d813e9174d86a6f60a76cb2d88d67a0c" and rows[13239]["characters"]==3383, "Arabic row")
require(rows[38030]["content_md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7" and rows[38030]["characters"]==3583, "English row")
require(rows[13239]["source_url"]==rows[38030]["source_url"]=="671", "legacy source id")
loc={x["source_id"]:x for x in D["source_locators"]}
require("page 310" in loc["al_thalabi_digital_text_page"]["locator"] and "معجزات أكثرت بها أهل الإجابة لدعوتك" in loc["al_thalabi_digital_text_page"]["text_anchor"], "Tha'labi locator")
require("p. 193" in loc["qurtubi_reporter_formula"]["locator"] and "حكاه الثعلبي" in loc["qurtubi_reporter_formula"]["text_anchor"], "Qurtubi reporter")
require("not been collated" in loc["al_thalabi_catalog_and_scan_route"]["observation"], "scan limitation")
f=D["bounded_finding"]
require(f["qurtubi_reporting_source"]=="al-Thaʿlabī" and f["origin_marker_in_both_witnesses"]=="qīla_unnamed", "reporter/origin")
require(not f["underlying_originator_identified"] and not f["oral_transmission_chain_attested"] and not f["exact_copying_route_established"], "no invented chain")
v=f["wording_difference_preserved"]
require(v["qurtubi"]=="معجزات الرب هدي بها أهل الإجابة لدعوتك" and v["al_thalabi_digital_text"]=="معجزات أكثرت بها أهل الإجابة لدعوتك", "variants")
require(not v["silent_normalization_permitted"] and f["edition_identity_between_ablibrary_transcription_and_turath_scan"]=="not_established", "edition boundary")
require(f["stored_english_q04j_meaning"]=="absent_in_paired_row_38030", "English absence")
val=D["validation"]
require(val["result"]=="PASS" and val["tested_on_candidate_before_staging"] and val["validator_path"]=="scripts/validate-qurtubi-108-q04j-thalabi-edition-locator-and-variant-boundary.py", "validation record")
s=D["status"]
require(s["staged"] and not s["independently_reviewed"] and not s["human_approved"], "review pending")
require(not s["published"] and not s["ui_validated"] and not s["live_database_changed"] and not s["sql_executed"] and not s["pr_merged"] and not s["deployed"], "not published/no write")
require(len(D["unresolved_holds"])==8 and len(set(D["unresolved_holds"]))==8, "all Qurtubi holds active")
print("PASS: Q04J locator, variant, attribution, live-readback, and hold-preservation checks")
