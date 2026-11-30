#!/usr/bin/env python3
"""Validate the staged Q04I parallel-host textual boundary checkpoint."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DEFAULT_CHECKPOINT = (
    Path(__file__).resolve().parents[1]
    / "data/tafsir/staging/qurtubi-108-q04i-pronoun-parallel-host-textual-variant-check-2026-11-29.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("checkpoint", nargs="?", type=Path, default=DEFAULT_CHECKPOINT)
    d = json.loads(parser.parse_args().checkpoint.read_text(encoding="utf-8"))

    require(d["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1", "schema")
    require(d["target"]["claim_id"] == "108-Q04I", "bounded claim")
    require(d["target"]["extension_id"] == "108-Q04I-parallel-host-textual-variant-1", "extension ID")
    require(d["preflight"]["latest_observed_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02", "main baseline")
    m = d["preflight"]["closure_matrix"]
    require((m["claims"], m["active_holds"], m["cleared_holds"]) == (74, 48, 0), "chapter hold baseline")
    require(d["preflight"]["closure_readiness"]["publication_ready"] is False, "readiness gate")
    require(d["preflight"]["qurtubi_canonical_baseline"]["active_holds"] == 8, "Qurtubi hold count")

    qcom = next(s for s in d["source_anchors"] if s["source"].startswith("Quran.com"))
    qpedia = next(s for s in d["source_anchors"] if s["source"].startswith("Quranpedia"))
    require("وعنه" in qcom["excerpt"] and "هو الشفاعة" in qcom["excerpt"], "Quran.com clause")
    require("وعنه" in qpedia["excerpt"] and "هو الشفاعة" in qpedia["excerpt"], "Quranpedia clause")
    require("[ص: 193]" in qcom["locator"] and "[ص: 194]" in qcom["locator"], "Quran.com page markers")
    require("not a printed tafsir page" in qpedia["locator"], "Quranpedia locator limit")
    require("adds no named antecedent" in qcom["finding"], "pronoun boundary")
    require("no named antecedent" in qpedia["finding"], "parallel witness boundary")
    require(d["assessment"]["edition_limit"].startswith("Do not label the two presentations independent print witnesses"), "no false edition independence")

    live = d["live_read_only"]
    require(live["project_id"] == "ylosytbxpzxzwfzjpaej" and live["writes"] == 0, "read-only project")
    require(live["tafsir_entries_sura_108"] == 27 and live["tafsir_accuracy_analysis_sura_108"] == 0, "live counts")
    rows = {str(r["id"]): r for r in live["rows"]}
    require(rows["13239"]["md5"] == "d813e9174d86a6f60a76cb2d88d67a0c", "Arabic hash")
    require(rows["38030"]["md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7", "English hash")
    require(all(r["source_url"] == "671" for r in rows.values()), "legacy source ID retained")
    require(rows["13239"]["q04i_anchor_position_1_based"] == 2514, "Arabic Q04I anchor position")
    require(rows["38030"]["english_intercession_position_1_based"] == 0, "English omission")

    status = d["status"]
    require(status["staged"] is True, "staged")
    require(status["independent_scholarly_review"] == "pending", "review pending")
    require(status["human_approval"] == "pending", "approval pending")
    require(status["published"] is False and status["deployed"] is False, "not published/deployed")
    require(status["live_changed"] is False and status["ui_validated"] is False, "no live/UI claim")
    require("All 48 chapter holds" in d["assessment"]["holds"], "holds remain active")
    print("PASS: Q04I textual comparison, unresolved pronoun, edition limits, live hashes, and approval gates validated.")


if __name__ == "__main__":
    main()
