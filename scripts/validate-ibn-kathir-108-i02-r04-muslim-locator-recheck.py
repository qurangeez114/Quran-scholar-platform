#!/usr/bin/env python3
"""Validate the Ibn Kathir R04 Muslim-locator recheck checkpoint."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r04-muslim-locator-recheck-2026-12-08.json"

def require(ok, label):
    if not ok: raise ValueError(label)

d=json.loads(FILE.read_text(encoding="utf-8"))
require(d["checkpoint_id"]=="2026-12-08-s108-ibn-kathir-108-I02-R04-muslim-locator-recheck","checkpoint")
require(d["preflight"]["chapter_baseline"]=={"claims":74,"active_holds":48},"chapter baseline")
require(d["preflight"]["ibn_kathir_holds"]=={"active":8,"resolved":0,"waived":0,"publication_ready":False},"scholar hold baseline")
ar=d["live_readback"]["arabic"]
require((ar["id"],ar["aya"],ar["language"],ar["source_url"],ar["md5"])==(48457,1,"ar",None,"56aa011d81a20c7c3a557d76a6305007"),"Arabic live row")
require("شَيْبَانَ بْنِ عَبْدِ الرَّحْمَنِ" in ar["excerpt"] and "وَهَذَا لَفْظُ الْبُخَارِيِّ" in ar["excerpt"],"Arabic attribution excerpt")
en=d["live_readback"]["english"]
require((en["id"],en["aya"],en["language"],en["source_url"],en["md5"])==(11079,1,"en","774","5593d647a3c023779db6fe6b778325e5"),"English live row")
s=d["external_sources"]
require(s["bukhari_exact"]["locator"]=="4964; Book 65, Hadith 486","Bukhari locator")
require(len(s["muslim_candidates_checked"])==5,"unique Muslim candidate checks")
require(any(x["url"]=="https://sunnah.com/muslim:2305b" and "does not match" in x["observed"] for x in s["muslim_candidates_checked"]),"reject unrelated Muslim 2305b")
require(any(x["locator"].startswith("Sahih Muslim 2802") and "same Shayban" in x["boundary"] and "moon" in x["observed"] for x in s["muslim_candidates_checked"]),"Muslim 2802 chain-match content mismatch")
require(any(x["locator"]=="Sahih Muslim 894a" and "rain prayer" in x["observed"] for x in s["muslim_candidates_checked"]),"reject unrelated Muslim 894a")
require("remains disputed" in s["conclusion"],"unresolved Muslim locator")
loc=s["muslim_locator_evidence"]
require("p. 337" in loc["source_specific_locator"] and "no. 1299" in loc["source_specific_locator"],"Muslim catalog locator")
require("Zuhayr ibn Harb" in loc["rijal_catalog_witness"]["observation"] and "al-Humaydi" in loc["rijal_catalog_witness"]["observation"],"contested Muslim route caveat")
require("not an uncomplicated" in loc["rijal_catalog_witness"]["limitation"],"catalog evidence limitation")
require("vol. 8, p. 473" in s["printed_edition"]["title"] and "does not furnish" in s["printed_edition"]["observation"],"printed edition locator and limitation")
require("secondary indexed transcription only" in d["source_access_followup_2026_12_09"]["source_leads"][2]["status"],"secondary transcript boundary")
require("not independently re-read" in d["source_access_followup_2026_12_09"]["source_leads"][0]["status"],"primary page access boundary")
require("1403/1983" in d["source_access_followup_2026_12_09"]["al_mizzi_primary_edition"]["edition"],"edition metadata")
require("page-337/no.1299 entry was not independently read" in d["source_access_followup_2026_12_09_al_mizzi_pdf_attempt"]["observation"],"scan access limit")
require("not successfully opened" in d["source_access_followup_2026_12_09"]["al_mizzi_primary_edition"]["exact_entry_status"],"exact entry remains unchecked")
rel=d["external_sources"]["related_muslim_reports"][0]
require(rel["locator"].startswith("Sahih Muslim 400a") and "not Ibn Kathir R04" in rel["boundary"],"related Muslim report boundary")
require(any(x["locator"].startswith("Sahih Muslim 400b") and "dozed" in x["observed"] and "not Ibn Kathir R04" in x["boundary"] for x in d["external_sources"]["related_muslim_reports"]),"Muslim 400b remains related, not exact R04")
require("by another route and in another setting" in d["external_sources"]["conclusion"],"exact versus related conclusion")
require(d["statuses"]["live_database_changed"] is False and d["statuses"]["published"] is False,"no write/publication")
require(d["holds"]["chapter_active"]==48 and d["holds"]["ibn_kathir_active"]==8 and d["holds"]["ibn_kathir_resolved"]==0,"holds preserved")
require(d["approvals"]["independent_reviewer"] is None and d["approvals"]["scholarly_approval"]=="pending","approval pending")
w=d["external_sources"]["related_editorial_witnesses"]
require(any(x["locator"]=="Pages 225–226, commentary following hadith 1187" and "secondary editorial note" in x["evidence_type"] and "not found" in x["observation"] for x in w),"secondary editorial dispute witness")
print("PASS: R04 scope, live hashes, Bukhari locator, contested Muslim catalog locator and limitation, active holds, and no-publication gate")
