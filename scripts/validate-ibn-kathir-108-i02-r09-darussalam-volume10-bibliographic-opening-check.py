#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-darussalam-volume10-bibliographic-opening-check-2026-12-15.json"


def validate(data):
    assert data["scope"]["surah"] == 108
    assert data["scope"]["claim_id"] == "108-I02"
    assert data["scope"]["route_id"] == "I02-R09"
    assert data["preflight"]["claims_total"] == 74
    assert data["preflight"]["active_holds"] == 48
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["surah_108_tafsir_entries"] == 27
    assert live["surah_108_accuracy_analysis_rows"] == 0
    assert live["english_ids"] == [11079, 11080, 11081]
    assert live["legacy_source_key"] == "774"
    assert live["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["initial_verse_panel_present"] is False
    assert live["anas_reporter_wrapper_present_before_revelation_quote"] is False
    assert live["database_writes"] == 0
    bib = data["candidate_print_bibliography"]
    assert "not yet proven" in bib["status"]
    assert bib["cover_title"] == "Tafsir Ibn Kathir (Abridged), Volume 10"
    assert bib["edition_statement"] == "Second Edition: July 2003"
    assert bib["publisher"] == "Darussalam"
    assert bib["volume_isbn"] == "9960-892-92-1"
    assert bib["visible_anchors"]["printed_surah_108_start_page"] == 606
    comparison = data["surah_108_opening_comparison"]
    assert comparison["public_volume10_parallel_opening_alignment"] is True
    assert comparison["live_omits_initial_verse_panel_relative_to_checked_opening"] is True
    assert comparison["live_omits_reporter_and_narrative_wrapper_relative_to_checked_opening"] is True
    assert comparison["byte_exact_full_volume_page_comparison_performed"] is False
    assert "does not prove" in comparison["bounded_finding"]
    boundary = data["attribution_and_fidelity_boundary"]
    assert boundary["darussalam_volume10"] == "bibliographically verified candidate print edition"
    assert boundary["print_to_live_lineage"] == "unresolved"
    assert "unresolved" in boundary["translator_editor_abridger"]
    assert boundary["r09_omission_policy"].startswith("unresolved")
    assert boundary["oral_transmission_authentication"] == "not assessed"
    status = data["status"]
    assert status["stage"] == "staged"
    assert status["independent_scholarly_review"] == "pending"
    assert status["human_approval"] == "pending"
    assert status["published"] is False
    assert status["deployed"] is False
    assert status["ui_validated"] is False
    assert status["holds_cleared"] == 0
    assert status["source_lineage_hold"].startswith("active")
    assert status["r09_omission_policy_hold"] == "active"


def assert_unsafe_mutations_fail(data):
    mutations = [
        (("preflight", "active_holds"), 47),
        (("surah_108_opening_comparison", "byte_exact_full_volume_page_comparison_performed"), True),
        (("attribution_and_fidelity_boundary", "print_to_live_lineage"), "Darussalam 2003 verified"),
        (("status", "holds_cleared"), 1),
        (("status", "published"), True),
    ]
    for path, value in mutations:
        changed = copy.deepcopy(data)
        changed[path[0]][path[1]] = value
        try:
            validate(changed)
        except AssertionError:
            continue
        raise AssertionError(f"unsafe mutation unexpectedly passed: {path}={value!r}")


def main():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    validate(data)
    assert_unsafe_mutations_fail(data)
    print(f"PASS {PATH}")


if __name__ == "__main__":
    main()
