#!/usr/bin/env python3
"""Validate the staged J05 passive-occasion attribution boundary."""
import json
import sys
from pathlib import Path

p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "data/tafsir/staging/jalalayn-108-j05-passive-occasion-attribution-boundary-2026-12-02.json"
)
d = json.loads(p.read_text(encoding="utf-8"))

def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)

require(d["scope"]["claim_id"] == "108-J05" and d["scope"]["verse"] == 3,
        "scope must remain limited to J05 / 108:3")
s = d["status_ledger"]
require(s["staged"] is True and s["independent_review"] == "pending"
        and s["human_approval"] == "pending", "review status must remain pending")
for k in ("published", "database_written", "live_rows_modified",
          "ui_validated", "chapter_complete"):
    require(s[k] is False, k + " must remain false")
require(s["holds_cleared"] == 0, "no hold may be cleared")
b = d["preflight"]["closure_baseline"]
require((b["total_claims"], b["active_holds"], b["resolved_holds"],
         b["waived_holds"]) == (74, 48, 0, 0),
        "chapter baseline must preserve 74 claims and 48 active holds")
require((b["jalalayn_claims"], b["jalalayn_active_holds"],
         b["jalalayn_resolved_holds"]) == (5, 8, 0),
        "Jalalayn baseline must remain 5 claims / 8 active / 0 resolved")
ar, en, live = (d["witness_comparison"][k]
                for k in ("arabic", "english_edition", "live_english"))
require("نَزَلَتْ فِي" in ar["anchor"] and "بْن وَائِل" in ar["anchor"],
        "Arabic witness must retain passive occasion wording and named subject")
require("PDF viewer p. 783" in en["locator"] and "108:3" in en["locator"],
        "English edition locator must remain page-specific")
require(live["entry_id"] == 23673 and live["source_url"].startswith("864"),
        "unexpected paired live witness/source identifier")
require(live["md5"] == "bfc428d0a843cf72c672275e26f1d49f"
        and live["sha256"] == "c87e16c462a22f83487462994014cd5c4628e5e427ad8474883f32ca63a9e8b8",
        "live row hash mismatch")
axes = d["attribution_analysis"]["axes"]
require(axes["claim_voice"] == "reported_only"
        and axes["narrative_subject"] == "al-ʿĀṣī b. Wāʾil"
        and axes["claim_originator"] == "not named in the paired clause"
        and axes["transmission_route"] == "none recorded"
        and axes["independence"] == "unknown",
        "do not invent narrator, route, origin, or independence")
require("does not authenticate or reject" in d["attribution_analysis"]["not_a_claim"],
        "authenticity limitation must remain explicit")
require(len(d["unresolved_holds"]) >= 6, "pending holds and gates must remain listed")
print("PASS: J05 passive report boundary; paired source anchors, live hashes, 74/48 and 5/8 holds preserved; no attribution upgrade, publication, live write, or hold clearance.")
