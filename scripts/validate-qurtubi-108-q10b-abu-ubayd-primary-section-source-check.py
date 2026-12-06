#!/usr/bin/env python3
"""Validate the staged Qurtubi Q10B-C direct-source boundary checkpoint."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DEFAULT_CHECKPOINT = (
    Path(__file__).resolve().parents[1]
    / "data/tafsir/staging/qurtubi-108-q10b-abu-ubayd-primary-section-source-check-2026-11-29.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("checkpoint", nargs="?", type=Path, default=DEFAULT_CHECKPOINT)
    args = parser.parse_args()
    data = json.loads(args.checkpoint.read_text(encoding="utf-8"))

    require(data["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1", "schema")
    require(data["target"]["claim_id"] == "108-Q10B-C", "bounded target")
    require(data["target"]["extension_id"] == "108-Q10B-C-direct-source-boundary-2", "extension ID")
    require("outside the pinned 23-claim" in data["target"]["canonical_status"], "supplemental claim status")
    require(data["preflight"]["closure_matrix"]["claims"] == 74, "74-claim baseline")
    require(data["preflight"]["closure_matrix"]["active_holds"] == 48, "48 active holds")
    require(data["preflight"]["closure_matrix"]["cleared_holds"] == 0, "no hold clearance")
    require(data["preflight"]["closure_readiness"]["publication_ready"] is False, "publication readiness remains false")
    require(data["pull_request"]["number"] == 470 and data["pull_request"]["draft"] is True, "same draft PR")
    require(data["pull_request"]["merged"] is False, "PR not merged")

    anchors = data["source_anchors"]
    direct = next(a for a in anchors if "ScribeTools" in a["source"])
    named_edition = next(a for a in anchors if "Arabic Keyboard" in a["source"])
    qurtubi = next(a for a in anchors if "Al-Qurtubi" in a["source"])
    jawhari = next(a for a in anchors if "Al-Jawhari" in a["source"])
    require("p.127" in direct["edition_locator"] and "p.139" in direct["edition_locator"], "page-label locators")
    require("does not identify which edition" in direct["edition_locator"], "edition mapping remains limited")
    require("1384/1964" in named_edition["edition_locator"], "edition metadata recorded separately")
    require("no printed page number" in named_edition["edition_locator"], "no false page mapping")
    require("مثعب الحوض" in qurtubi["excerpt"] and "أبو عبيد" in qurtubi["excerpt"], "Qurtubi report anchor")
    require("not the direct Abu Ubayd text" in jawhari["supports"], "secondary/direct witness distinction")

    assessment = data["assessment"]
    require("does not prove" in assessment["direct_source_boundary"], "bounded negative finding")
    require("Do not upgrade" in assessment["attribution_boundary"], "no source attribution upgrade")
    require("Do not combine" in assessment["scope_boundary"], "no false edition/page mapping")
    require("Do not substitute" in assessment["semantic_boundary"], "no lexical substitution")

    live = data["live_read_only"]
    require(live["project_id"] == "ylosytbxpzxzwfzjpaej", "correct Supabase project")
    require(live["writes"] == 0, "read-only status")
    require(live["tafsir_entries_sura_108"] == 27, "live tafsir row count")
    require(live["tafsir_accuracy_analysis_sura_108"] == 0, "live analysis row count")
    rows = {str(row["id"]): row for row in live["rows"]}
    require(rows["13241"]["md5"] == "4963824f42a040edcaa995b7afbf8678", "Arabic live hash")
    require(rows["38032"]["md5"] == "a9d8970d560e8683641ee47e22a38a24", "English live hash")
    require(all(row["source_url"] == "671" for row in rows.values()), "legacy source ID preserved")
    require(rows["13241"]["qurtubi_poem_position_1_based"] == 2415, "Arabic row span readback")
    require(rows["38032"]["q10b_phrase_position_1_based"] == 0, "English gap preserved")

    status = data["status"]
    require(status["staged"] is True, "staging recorded")
    require(status["independent_scholarly_review"] == "pending", "independent review pending")
    require(status["human_approval"] == "pending", "human approval pending")
    require(status["published"] is False and status["deployed"] is False, "not published or deployed")
    require(status["live_changed"] is False and status["ui_validated"] is False, "no live/UI claim")
    print("PASS: Q10B-C direct-source scope, witness/page boundary, live hashes and 74/48 hold gates validated.")


if __name__ == "__main__":
    main()
