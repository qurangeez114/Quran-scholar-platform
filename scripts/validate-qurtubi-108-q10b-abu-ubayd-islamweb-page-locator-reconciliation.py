#!/usr/bin/env python3
"""Validate the staged Q10B-C IslamWeb page-locator checkpoint (metadata only)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DEFAULT_CHECKPOINT = (
    Path(__file__).resolve().parents[1]
    / "data/tafsir/staging/qurtubi-108-q10b-abu-ubayd-islamweb-page-locator-reconciliation-2026-11-29.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("checkpoint", nargs="?", type=Path, default=DEFAULT_CHECKPOINT)
    data = json.loads(parser.parse_args().checkpoint.read_text(encoding="utf-8"))

    require(data["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1", "schema")
    require(data["target"]["claim_id"] == "108-Q10B-C", "bounded claim")
    require(data["target"]["extension_id"] == "108-Q10B-C-direct-source-page-locator-boundary-3", "unique extension ID")
    require(data["preflight"]["latest_observed_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02", "main baseline")
    require(data["preflight"]["blocker_matrix"]["claims"] == 74, "claim baseline")
    require(data["preflight"]["blocker_matrix"]["active_holds"] == 48, "active holds")
    require(data["preflight"]["blocker_matrix"]["cleared_holds"] == 0, "no holds cleared")
    require(data["preflight"]["closure_readiness"]["publication_ready"] is False, "chapter not publication ready")
    require(data["preflight"]["canonical_inventory"]["claims"] == 23, "canonical Qurtubi inventory")
    require(data["preflight"]["canonical_inventory"]["q10b_is_supplemental"] is True, "supplemental status")

    islamweb = next(a for a in data["source_anchors"] if "IslamWeb" in a["source"])
    require("Part 1" in islamweb["locator"] and "127-129" in islamweb["locator"], "page-labelled locator")
    require("edition identity" in islamweb["locator"], "edition boundary stated")
    require(islamweb["exact_phrase_checked"] == "مثعب الحوض", "bounded search phrase")
    require("No match" in islamweb["result"], "recorded non-finding")
    qurtubi = next(a for a in data["source_anchors"] if a["source"].startswith("Qurtubi"))
    jawhari = next(a for a in data["source_anchors"] if a["source"].startswith("Al-Jawhari"))
    require("does not identify which Abu Ubayd work" in qurtubi["result"], "report/work boundary")
    require("separate lexicographic witness" in jawhari["result"], "direct/secondary distinction")

    live = data["live_read_only"]
    require(live["project_id"] == "ylosytbxpzxzwfzjpaej" and live["writes"] == 0, "read-only project")
    require(live["tafsir_entries_sura_108"] == 27, "live tafsir row count")
    require(live["tafsir_accuracy_analysis_sura_108"] == 0, "live analysis row count")
    rows = {str(row["id"]): row for row in live["rows"]}
    require(rows["13241"]["md5"] == "4963824f42a040edcaa995b7afbf8678", "Arabic live hash")
    require(rows["38032"]["md5"] == "a9d8970d560e8683641ee47e22a38a24", "English live hash")
    require(all(row["source_url"] == "671" for row in rows.values()), "legacy source ID preserved")
    require(live["source_url_note"].startswith("671 is a legacy source identifier"), "source ID meaning")

    status = data["status"]
    require(status["staged"] is True, "staged")
    require(status["independent_scholarly_review"] == "pending", "review pending")
    require(status["human_approval"] == "pending", "approval pending")
    require(status["published"] is False and status["deployed"] is False, "not published/deployed")
    require(status["live_changed"] is False and status["ui_validated"] is False, "no live/UI claim")
    print("PASS: Q10B-C page locator, bounded non-finding, edition limits, live hashes, and approval/hold gates validated.")


if __name__ == "__main__":
    main()
