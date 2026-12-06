#!/usr/bin/env python3
import json
from pathlib import Path
P=Path(__file__).parents[1]/"data/tafsir/staging/qurtubi-108-q04j-thalabi-scan-page-310-visual-collation-2026-12-03.json"
D=json.loads(P.read_text(encoding="utf-8"))
def need(c,m):
    if not c: raise ValueError(m)
need(D["schema_version"]=="quranhikma-tafsir-source-fidelity-checkpoint-v1","schema")
need(D["validation"]["result"]=="PASS" and D["validation"]["tested_on_candidate_before_staging"],"candidate validation state")
need(D["claim"]["claim_id"]=="108-Q04J" and D["claim"]["surah"]==108 and D["claim"]["ayah"]==1,"claim")
pre=D["run_preflight"]
need(pre["latest_main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02","latest main")
need(pre["pr_state"]=="open_draft_unmerged" and pre["pr_mergeable"] and pre["pr_has_zero_submitted_reviews"],"PR review state")
need(pre["main_ahead_of_pr_base_by_commits"]==39,"base lag explicitly recorded")
b=D["baseline"]
need((b["six_scholar_source_level_claims"],b["active_chapter_holds"],b["qurtubi_active_holds"])==(74,48,8),"hold baseline")
need(b["holds_cleared"]==0 and not b["chapter_complete"] and not b["advance_to_surah_107"],"closure blocked")
live=D["live_read_only"]
need(live["select_only"] and live["writes"]==0 and live["chapter_accuracy_analysis_count"]==0,"read-only")
rows={x["id"]:x for x in live["paired_rows"]}
need(rows[13239]["content_md5"]=="d813e9174d86a6f60a76cb2d88d67a0c" and rows[13239]["characters"]==3383,"Arabic row")
need(rows[38030]["content_md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7" and rows[38030]["characters"]==3583,"English row")
need(rows[13239]["source_url"]==rows[38030]["source_url"]=="671","legacy source ID")
scan={x["source_id"]:x for x in D["source_locators"]}["al_thalabi_volume10_scan_page"]
need("10_56785" in scan["url"] and "/page/n309/" in scan["url"],"scan file and sequence")
need("printed p. 310" in scan["locator"] and scan["observation"].startswith("Visual inspection"),"scan locator")
need(scan["text_anchor"]=="وقيل: معجزات أكثرت بها أهل الإجابة لدعوتك","scan anchor")
f=D["bounded_finding"]
need(f["scan_page_image_visually_inspected"] and f["scan_visible_printed_page"]==310 and f["scan_bookreader_sequence"]=="n309","visual collation")
need(f["anonymous_origin_marker"]=="qīla_unnamed" and not f["originator_identified"] and not f["oral_transmission_chain_attested"],"anonymous origin and no chain")
need(f["qurtubi_reporting_source"]=="al-Thaʿlabī" and not f["qurtubi_personal_preference_established"] and not f["exact_copying_route_established"],"reporting attribution boundary")
a=f["page_label_assessment"]
need((a["quranpedia_digital_marker"],a["ablibrary_site_page_label"],a["archive_scan_printed_page"])==(309,310,310),"distinct page locators")
need(a["scan_supports_printed_page_locator_for_this_image"] and not a["edition_identity_and_reason_for_provider_label_offset_resolved"],"scope of scan result")
need(not f["cross_edition_identity_established"] and not f["source_id_671_mapped_to_scan"],"edition/source mapping held")
w=f["wording_difference_preserved"]
need(w["qurtubi"]=="معجزات الرب هدي بها أهل الإجابة لدعوتك" and w["al_thalabi_scan"]=="معجزات أكثرت بها أهل الإجابة لدعوتك" and not w["silent_normalization_permitted"],"variant preserved")
need(f["stored_english_q04j_meaning"]=="absent_in_paired_row_38030","English absence preserved")
s=D["status"]
need(s["staged"] and not s["independently_reviewed"] and not s["human_approved"] and not s["published"] and not s["ui_validated"],"review gates")
need(not s["live_database_changed"] and not s["sql_executed"] and not s["pr_merged"] and not s["deployed"],"no production actions")
need(len(D["unresolved_holds"])==8 and len(set(D["unresolved_holds"]))==8,"all Qurtubi holds retained")
print("PASS: Q04J volume-10 scan page 310 visual collation, distinct digital locators, anonymous attribution, preserved wording variant, live hashes, and no-clearance gates")
