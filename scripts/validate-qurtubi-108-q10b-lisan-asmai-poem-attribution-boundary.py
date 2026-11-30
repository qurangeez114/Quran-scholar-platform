#!/usr/bin/env python3
"""Validate the staged Qurtubi 108:3 Q10B al-Asma'i attribution checkpoint."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DEFAULT_CHECKPOINT = (
    Path(__file__).resolve().parents[1]
    / "data/tafsir/staging/qurtubi-108-q10b-lisan-asmai-poem-attribution-boundary-2026-11-29.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("checkpoint", nargs="?", type=Path, default=DEFAULT_CHECKPOINT)
    args = parser.parse_args()
    data = json.loads(args.checkpoint.read_text(encoding="utf-8"))

    require(data.get("schema_version") == "quranhikma-tafsir-source-fidelity-checkpoint-v1", "schema")
    require(data["target"]["claim_id"] == "108-Q10B-D", "bounded claim ID")
    require(data["target"]["extension_id"] == "108-Q10B-D-attribution-boundary-1", "extension ID")
    require("outside the pinned 23-claim" in data["target"]["canonical_status"], "supplemental status")
    require(data["preflight"]["closure_matrix"]["claims"] == 74, "74-claim baseline")
    require(data["preflight"]["closure_matrix"]["active_holds"] == 48, "48 active holds")
    require(data["preflight"]["closure_matrix"]["cleared_holds"] == 0, "no holds cleared")
    require(data["preflight"]["closure_readiness"]["publication_ready"] is False, "closure remains blocked")
    require(data["pull_request"]["number"] == 470 and data["pull_request"]["draft"] is True, "same draft PR")
    require(data["pull_request"]["merged"] is False, "PR remains unmerged")

    anchors = {a["source"]: a for a in data["source_anchors"]}
    lisan = next(a for a in data["source_anchors"] if a["source"].startswith("Ibn Manzur"))
    qurtubi = next(a for a in data["source_anchors"] if a["source"].startswith("Al-Qurtubi"))
    jawhari = next(a for a in data["source_anchors"] if a["source"].startswith("Al-Jawhari"))
    require("Vol.14" in lisan["edition_locator"] and "p.33" in lisan["edition_locator"], "Lisan locator")
    require("أنشد الأصمعي" in lisan["excerpt"], "explicit al-Asma'i citation")
    require("unnamed" in qurtubi["supports"].lower(), "Qurtubi local attribution boundary")
    require("Vol.2" in jawhari["edition_locator"] and "p.708" in jawhari["edition_locator"], "Jawhari locator")
    words = data["assessment"]["wording_boundary"]
    require(words["qurtubi"] == "إلى الإزاء", "Qurtubi reading")
    require(words["lisan"] == "إلى إزاء", "Lisan reading")
    require(words["jawhari"] == "إلا الازاء", "Jawhari reading")
    require("not priority or emendation" in words["finding"], "variant is not adjudicated")
    attr = data["assessment"]["attribution_boundary"]
    require("does not say he composed it" in attr["lisan_al_asmai"], "no authorship inference")
    require("No direct-copying" in attr["no_lineage_inference"], "no transmission-lineage inference")

    live = data["live_read_only"]
    require(live["project_id"] == "ylosytbxpzxzwfzjpaej", "correct Supabase project")
    require(live["writes"] == 0, "read-only database status")
    require(live["tafsir_entries_sura_108"] == 27, "live entry count")
    require(live["tafsir_accuracy_analysis_sura_108"] == 0, "live analysis count")
    rows = {str(r["id"]): r for r in live["rows"]}
    require(rows["13241"]["md5"] == "4963824f42a040edcaa995b7afbf8678", "Arabic live hash")
    require(rows["38032"]["md5"] == "a9d8970d560e8683641ee47e22a38a24", "English live hash")
    require(all(r["source_url"] == "671" for r in rows.values()), "legacy source ID preserved")
    require(rows["13241"]["phrase_position_1_based"] == 2415, "live Arabic phrase readback")
    require(rows["38032"]["poem_phrase_position_1_based"] == 0, "English omission remains visible")

    status = data["status"]
    require(status["staged"] is True, "staging recorded")
    require(status["independent_scholarly_review"] == "pending", "independent review pending")
    require(status["human_approval"] == "pending", "human approval pending")
    require(status["published"] is False and status["deployed"] is False, "not published/deployed")
    require(status["live_changed"] is False and status["ui_validated"] is False, "no live/UI claim")
    print("PASS: Q10B supplemental attribution boundary, source locators, live hashes and 74/48 hold gates validated.")


if __name__ == "__main__":
    main()
