#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-darussalam-volume10-bound-pages-2026-12-16.json"


def validate(data):
    assert data["scope"]["surah"] == 108
    assert data["scope"]["claim_id"] == "108-I02"
    assert data["scope"]["route_id"] == "I02-R09"
    assert data["preflight"]["claims_total"] == 74
    assert data["preflight"]["active_holds"] == 48
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["english_ids"] == [11079, 11080, 11081]
    assert live["legacy_source_key"] == "774"
    assert live["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["heading_position_each"] == 1
    assert live["revelation_quote_position_each"] == 203
    assert live["reporter_credit_position_each"] == 0
    assert live["anas_wrapper_position_each"] == 0
    assert live["numbered_verse_panel_position_each"] == 0
    assert live["database_writes"] == 0
    scan = data["bound_scan"]
    assert scan["host_status"].startswith("third-party-hosted")
    assert scan["downloaded_bytes"] == 22673624
    assert scan["pdf_pages"] == 666
    assert scan["full_pdf_sha256"] == "234f84509446b8fcd98c2911c7ea9851abc0e5d10600c3ddadba10b74bf9b58c"
    bib = scan["bibliographic_identity"]
    assert bib["edition_statement"] == "Second Edition: July 2003"
    assert bib["publisher"] == "Darussalam"
    assert bib["volume_isbn"] == "9960-892-92-1"
    binding = data["surah_108_page_binding"]
    assert binding["page_mapping"] == "PDF pages 608-613 display printed pages 606-611"
    assert len(binding["page_pdf_sha256"]) == 6
    assert binding["page_pdf_sha256"]["pdf_608_printed_606"] == "11b9742147dc2074f406f15acb002affddb7e624c8ffc7589d16b45dafa2475b"
    assert "cross-file binding gap" in binding["binding_finding"]
    limits = data["comparison_and_limits"]
    assert len(limits["observed_live_omissions_relative_to_bound_printed_606"]) == 3
    assert limits["live_starts_at_embedded_quote_after_heading_and_basmala"] is True
    assert limits["full_byte_exact_print_to_live_comparison_performed"] is False
    assert limits["print_to_live_derivation_proven"] is False
    boundary = data["attribution_and_fidelity_boundary"]
    assert boundary["darussalam_volume10_identity"] == "directly bound and hashed candidate edition"
    assert boundary["print_to_live_lineage"] == "unresolved"
    assert boundary["responsible_agents_for_live_row"] == "unresolved"
    assert boundary["r09_omission_policy"] == "unresolved"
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
        (("comparison_and_limits", "full_byte_exact_print_to_live_comparison_performed"), True),
        (("comparison_and_limits", "print_to_live_derivation_proven"), True),
        (("attribution_and_fidelity_boundary", "print_to_live_lineage"), "Darussalam 2003 verified"),
        (("status", "holds_cleared"), 1),
        (("status", "published"), True)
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
