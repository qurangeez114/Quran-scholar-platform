#!/usr/bin/env python3
import json
from pathlib import Path
P=Path(__file__).parents[1]/"data/tafsir/staging/qurtubi-108-q04k-mizzi-name-variant-locator-2026-12-03.json"
D=json.loads(P.read_text(encoding="utf-8"))
def need(c,m):
    if not c: raise ValueError(m)
need(D["schema_version"]=="quranhikma-tafsir-source-fidelity-checkpoint-v1","schema")
need(D["claim"]["claim_id"]=="108-Q04K" and D["claim"]["surah"]==108 and D["claim"]["ayah"]==1,"claim")
pre=D["run_preflight"]
need(pre["latest_main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02","latest main")
need(pre["pr_state"]=="open_draft_unmerged" and pre["pr_mergeable"] and pre["pr_has_zero_submitted_reviews"],"PR status/reviews")
need(pre["latest_main_ahead_of_pr_base_by_commits"]==39,"base lag recorded")
b=D["baseline"]
need((b["six_scholar_source_level_claims"],b["active_chapter_holds"],b["qurtubi_active_holds"])==(74,48,8),"hold baseline")
need(b["holds_cleared"]==0 and not b["chapter_complete"] and not b["advance_to_surah_107"],"no closure")
live=D["live_read_only"]
need(live["select_only"] and live["writes"]==0 and live["chapter_accuracy_analysis_count"]==0,"read-only")
rows={x["id"]:x for x in live["paired_rows"]}
need(rows[13239]["content_md5"]=="d813e9174d86a6f60a76cb2d88d67a0c" and rows[13239]["characters"]==3383,"Arabic live row")
need(rows[38030]["content_md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7" and rows[38030]["characters"]==3583,"English live row")
need(rows[13239]["source_url"]==rows[38030]["source_url"]=="671","legacy source ID")
sources={x["source_id"]:x for x in D["source_locators"]}
m=sources["al_mizzi_tahdhib_al_kamal_entry_6634"]
need("1001/7935/" in m["url"] and "Vol. 30, p. 354" in m["locator"] and "entry 6634" in m["locator"],"al-Mizzi locator")
need("هلال بن يساف" in m["text_anchor"] and "ابن إساف" in m["text_anchor"],"name-form variant")
q=sources["qurtubi_kSU_electronic_witness"]
need(q["locator"].startswith("Electronic page label 602") and "lines 48 and 52" in q["locator"],"Qurtubi locator")
need(q["text_anchor"]=="الثالث عشر : قال هلال بن يساف : هو لا إله إلا الله محمد رسول الله","Qurtubi text anchor")
f=D["bounded_finding"]
need(f["biographical_variant_recorded"] and f["al_mizzi_entry_identifies_one_entry_for_yasaf_and_isaf_variant"],"variant finding")
need(not f["same_historical_person_intended_by_qurtubi_established"] and not f["isnad_or_transmission_route_in_q04k_attested"],"identity/route not inferred")
need(not f["authenticity_of_q04k_historical_report_assessed"] and not f["research_translation_approved"],"scholarship gates")
need(f["stored_english_q04k_meaning"]=="absent_in_paired_row_38030","English absence")
s=D["status"]
need(s["staged"] and not s["independently_reviewed"] and not s["human_approved"] and not s["published"] and not s["ui_validated"],"review gates")
need(not s["live_database_changed"] and not s["sql_executed"] and not s["pr_merged"] and not s["deployed"],"no live action")
need(len(D["unresolved_holds"])==8 and len(set(D["unresolved_holds"]))==8,"all Qurtubi holds retained")
print("PASS: Q04K al-Mizzi name-form locator, Qurtubi reported voice, live row hashes, unresolved identity, English absence, and no-clearance gates")
