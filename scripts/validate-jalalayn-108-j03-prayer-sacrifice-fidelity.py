#!/usr/bin/env python3
"""Validate the staged J03 paired-witness fidelity checkpoint."""
import json
import sys
from pathlib import Path

p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "data/tafsir/staging/jalalayn-108-j03-prayer-sacrifice-fidelity-2026-12-02.json"
)
d = json.loads(p.read_text(encoding="utf-8"))

def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)

require(d["scope"]["claim_id"] == "108-J03" and d["scope"]["verse"] == 2,
        "scope must remain J03 / 108:2")
s = d["status_ledger"]
require(s["staged"] is True and s["independent_review"] == "pending"
        and s["human_approval"] == "pending", "review gates must remain pending")
for key in ("published", "database_written", "live_rows_modified",
            "ui_validated", "chapter_complete"):
    require(s[key] is False, key + " must remain false")
require(s["holds_cleared"] == 0, "no hold may be cleared")
b = d["preflight"]["closure_baseline"]
require((b["total_claims"], b["active_holds"], b["resolved_holds"],
         b["waived_holds"]) == (74, 48, 0, 0),
        "chapter baseline must preserve 74 claims and 48 active holds")
require((b["jalalayn_claims"], b["jalalayn_active_holds"],
         b["jalalayn_resolved_holds"]) == (5, 8, 0),
        "Jalalayn baseline must remain 5 claims / 8 active / 0 resolved")
e = d["evidence"]
ar, en, live = (e[k] for k in
                ("arabic_witness", "english_edition_witness", "live_row"))
require("صَلَاة عِيد النَّحْر" in ar["anchor"] and "نُسُكك" in ar["anchor"],
        "Arabic anchors must preserve both J03 glosses")
require("/2/tafsirs/" in ar["url"] and "page=783" in en["url"]
        and "[108:2]" in en["locator"], "source locators must remain verse-specific")
require("Festival of Immolation" in en["finding"] and "offering" in en["finding"],
        "English witness must preserve both glosses")
require((live["id"], live["sura"], live["aya"], live["scholar_key"], live["language"])
        == (23672, 108, 2, "jalalayn", "en"), "unexpected live entry mapping")
require(live["source_url"].startswith("864")
        and live["md5"] == "7ea70f59952b881022f47c78cc6ed96a"
        and live["sha256"] == "926c19acf9d6aaca6265c89ca1ed6f835287e4cfbbee08437d151983e8fb1eb0",
        "live row fingerprints or source identifier changed")
require("legal exclusivity" in live["finding"],
        "interpretive scope must not expand to a legal ruling")
require(len(d["unresolved_holds"]) >= 5, "open holds and gates must remain visible")
print("PASS: J03 paired-witness fidelity; edition locators, live hashes, 74/48 and 5/8 holds preserved; no publication, live mutation, or hold clearance.")
