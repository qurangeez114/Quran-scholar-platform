#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-independent-scan-image-reproduction-2026-12-16.json"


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
    assert live["database_writes"] == 0
    a = data["hosted_pdf_a"]
    b = data["hosted_pdf_b"]
    assert a["sha256"] == "234f84509446b8fcd98c2911c7ea9851abc0e5d10600c3ddadba10b74bf9b58c"
    assert b["sha256"] == "07de795f82d8ffde63251e5730b505661f082d6462001ae6bf06d3a05d9895c9"
    assert a["sha256"] != b["sha256"]
    assert a["pages"] == b["pages"] == 666
    method = data["comparison_method"]
    assert method["whole_pdf_byte_identical"] is False
    assert method["decoded_page_pixels_all_identical"] is True
    bib = data["internal_bibliography_image_match"]
    assert bib["pdf_page_3_exact_between_hosts"] is True
    assert bib["pdf_page_4_exact_between_hosts"] is True
    pages = data["surah_108_decoded_image_match"]
    assert pages["page_mapping"] == "PDF pages 608-613 display printed pages 606-611"
    assert pages["all_six_decoded_images_exact_between_hosts"] is True
    assert pages["pdf_608_printed_606_png_sha256"] == "baa0e558a0207ab741ded22c58a166696cb95218449179e9d2f5eebb634132e7"
    assert pages["pdf_613_printed_611_png_sha256"] == "53145e806e6ed3f9896c7d0d3f85b6864f4b488ba7cb69bca79af0db6867b499"
    boundary = data["attribution_and_fidelity_boundary"]
    assert boundary["independent_scholarly_review"] == "not supplied by host duplication"
    assert boundary["primary_publisher_provenance"] == "not established by either third-party host"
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
        (("attribution_and_fidelity_boundary", "independent_scholarly_review"), "complete"),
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
