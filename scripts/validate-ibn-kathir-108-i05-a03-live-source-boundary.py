#!/usr/bin/env python3
"""Validate the staged live-source checkpoint for Ibn Kathir 108-I05-A03."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "data/tafsir/staging/ibn-kathir-108-i05-a03-live-source-boundary-2026-12-08.json"

def require(condition, message):
    if not condition:
        raise ValueError(message)

d = json.loads(ARTIFACT.read_text(encoding="utf-8"))
require(d["checkpoint_id"] == "2026-12-08-s108-ibn-kathir-108-I05-A03-live-source-boundary", "checkpoint id")
require(d["preflight"]["main_sha"] == "aefd535d6b3907268afbce6c7d0e46115de2b940", "main baseline")
require(d["preflight"]["blocker_baseline"] == {"source_level_claims": 74, "active_holds": 48, "as_of": "2026-11-11"}, "chapter baseline")
ar = d["evidence"]["current_live_arabic"]
require((ar["entry_id"], ar["ayah"], ar["language"], ar["source_url"]) == (48458, 2, "ar", None), "Arabic row scope")
require(ar["observed_sequence"]["anonymous_marker"] == "وَقِيلَ:", "anonymous marker")
require(ar["observed_sequence"]["following_reporter_clause"] == "ذَكَرَ هَذِهِ الْأَقْوَالَ الثَّلَاثَةَ ابْنُ جَرِيرٍ.", "reporter clause")
en = d["evidence"]["current_live_english"]
require((en["entry_id"], en["ayah"], en["language"], en["source_url"]) == (11080, 2, "en", "774"), "English row scope")
require(en["bounded_transition_present"] is False, "English transition must remain absent")
require(all(v is False for v in en["read_only_checks"].values()), "English absence checks")
w = d["evidence"]["external_witness"]
require(w["url"] == "https://quran.ksu.edu.sa/tafseer/katheer/sura108-aya2.html", "witness URL")
require("page 602" in w["locator"], "witness locator")
holds = d["active_holds"]
require(holds["unit_hold_ids"] == [f"108-I05-A03-H0{i}" for i in range(1, 7)], "hold IDs")
require((holds["unit_active"], holds["resolved"], holds["waived"], holds["chapter_active_hold_baseline"], holds["chapter_hold_cleared"]) == (6, 0, 0, 48, False), "hold state")
require(d["statuses"]["published"] is False, "publication state")
require(d["statuses"]["live_database_changed"] is False, "database state")
require(d["statuses"]["live_ui_validated"] is False, "UI state")
require(d["reviewer_and_approval"]["independent_reviewer"] is None, "independent review")
require(d["reviewer_and_approval"]["scholarly_approval"] == "pending", "scholarly approval")
require("originator or endorser" in d["finding"]["attribution_boundary"]["ibn_jarir"], "attribution boundary")
print("PASS: I05-A03 checkpoint scope, witness anchors, English absence, active holds, and no-publication gates")
