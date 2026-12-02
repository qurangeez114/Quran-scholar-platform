#!/usr/bin/env python3
"""Validate the staged, non-publishing J02 source/fidelity checkpoint."""
import json
import sys
from pathlib import Path

p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "data/tafsir/staging/jalalayn-108-j02-abundant-good-fidelity-2026-12-02.json"
)
d = json.loads(p.read_text(encoding="utf-8"))

def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)

require(d["scope"]["claim_id"] == "108-J02" and d["scope"]["verse"] == 1,
        "scope must remain limited to J02 / 108:1")
require(d["status_ledger"]["staged"] is True, "checkpoint must be staged")
for key in ("independent_review", "human_approval"):
    require(d["status_ledger"][key] == "pending", key + " must remain pending")
for key in ("published", "database_written", "live_rows_modified",
            "ui_validated", "chapter_complete"):
    require(d["status_ledger"][key] is False, key + " must remain false")
require(d["status_ledger"]["holds_cleared"] == 0, "no hold may be cleared")
baseline = d["preflight"]["closure_baseline"]
require((baseline["total_claims"], baseline["active_holds"],
         baseline["resolved_holds"], baseline["waived_holds"]) == (74, 48, 0, 0),
        "chapter baseline must preserve 74 claims and 48 active holds")
require((baseline["jalalayn_claims"], baseline["jalalayn_active_holds"],
         baseline["jalalayn_resolved_holds"]) == (5, 8, 0),
        "Jalalayn hold baseline must remain 5 claims / 8 active / 0 resolved")
live = d["live_readback"]
row = live["row"]
require((row["id"], row["sura"], row["aya"], row["scholar_key"], row["language"])
        == (23671, 108, 1, "jalalayn", "en"), "unexpected paired live row")
require(row["source_url"].startswith("864"), "source identifier changed unexpectedly")
require(row["md5"] == "9e979577977673cbd978c01aeacc83ef", "live MD5 mismatch")
require(row["sha256"] == "cbcef7915018869e68c64deb57a9ebb6fd18e1d2b417437b0e4a0ea1463823e0",
        "live SHA-256 mismatch")
ar = d["evidence"]["arabic_witness"]
require("الخير الكثير" in ar["source_anchor_ar"] and "نحوها" in ar["source_anchor_ar"],
        "Arabic anchor must retain the abundant-good clause and open-ended examples")
require("prophethood" in d["evidence"]["statement_en"].lower()
        and "quran" in d["evidence"]["statement_en"].lower()
        and "intercession" in d["evidence"]["statement_en"].lower()
        and "similar gifts" in d["evidence"]["statement_en"].lower(),
        "English paraphrase must preserve all named examples and ونحوها")
require("J01" in d["evidence"]["interpretation"], "J01/J02 distinction must remain explicit")
require(d["evidence"]["voice"]["transmission_route"] == "none"
        and d["evidence"]["voice"]["independence"] == "unknown",
        "do not invent a route or an independence claim")
require(len(d["unresolved_holds"]) >= 5, "unresolved scholarly/live gates must remain visible")
print("PASS: 108-J02 bounded fidelity checkpoint; source anchors, row hashes, 74/48 and 5/8 holds preserved; no publication, live mutation, or hold clearance.")
