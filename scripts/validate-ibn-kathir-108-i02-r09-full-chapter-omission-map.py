#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-full-chapter-omission-map-2026-12-16.json"


def validate(data):
    assert data["scope"]["surah"] == 108
    assert data["scope"]["claim_id"] == "108-I02"
    assert data["scope"]["route_id"] == "I02-R09"
    assert data["preflight"]["claims_total"] == 74
    assert data["preflight"]["active_holds"] == 48
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["project_id"] == "ylosytbxpzxzwfzjpaej"
    assert live["english_ids"] == [11079, 11080, 11081]
    assert live["legacy_source_key"] == "774"
    assert live["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["content_sha256_each"] == "7e5883c137fce598750407a0a0d4aca5fa03e791f371b3ffdd5d7c280511afda"
    assert live["content_chars_each"] == 8683
    assert live["database_writes"] == 0
    witness = data["bound_print_witness"]
    assert witness["pdf_sha256"] == "234f84509446b8fcd98c2911c7ea9851abc0e5d10600c3ddadba10b74bf9b58c"
    assert witness["surah_108_pdf_pages"] == [608, 609, 610, 611, 612, 613]
    assert witness["surah_108_printed_pages"] == [606, 607, 608, 609, 610, 611]
    readable = data["readable_chapter_extract"]
    assert readable["pdf_sha256"] == "d8e4305b3fbac4ef3662addea3fd3726d0cfe418cc5d773a6d4c3ec2a1a0560a"
    omission = data["omission_map"]
    assert omission["chapter_title"]["live_exact_phrase_present"] is False
    assert omission["numbered_verse_panel"]["separate_initial_panel_present"] is False
    assert omission["numbered_verse_panel"]["embedded_recitation_present"] is True
    assert omission["reporter_credit"]["live_exact_phrase_present"] is False
    assert omission["anas_scene_wrapper"]["live_exact_phrase_present"] is False
    footnotes = omission["printed_footnote_apparatus"]
    assert footnotes["printed_notes_count"] == 16
    assert footnotes["live_locator_notes_present"] == 0
    assert [x["number"] for x in footnotes["notes"]] == list(range(1, 17))
    assert {x["printed_page"] for x in footnotes["notes"]} == {606, 607, 608, 609, 610, 611}
    audit = data["retained_body_anchor_audit"]
    assert audit["anchors_expected"] == audit["anchors_present"] == 12
    assert len(audit["pages"]) == 6
    assert [x["printed_page"] for x in audit["pages"]] == [606, 607, 608, 609, 610, 611]
    assert all(x["all_present"] and len(x["anchors"]) == 2 for x in audit["pages"])
    boundary = data["attribution_and_fidelity_boundary"]
    assert boundary["print_to_live_lineage"] == "unresolved"
    assert boundary["resource_169_responsible_agents"] == "unresolved"
    assert boundary["abridgment_or_digital_omission_agent"] == "unresolved"
    assert boundary["full_text_identity"].startswith("not established")
    assert boundary["independent_scholarly_review"] == "pending"
    status = data["status"]
    assert status["stage"] == "staged"
    assert status["reviewed"] is False
    assert status["independent_scholarly_review"] == "pending"
    assert status["human_approval"] == "pending"
    assert status["published"] is False
    assert status["deployed"] is False
    assert status["ui_validated"] is False
    assert status["holds_cleared"] == 0
    assert status["source_lineage_hold"] == "active"
    assert status["r09_omission_policy_hold"] == "active"


def assert_unsafe_mutations_fail(data):
    mutations = [
        (("preflight", "active_holds"), 47),
        (("omission_map", "reporter_credit", "live_exact_phrase_present"), True),
        (("attribution_and_fidelity_boundary", "print_to_live_lineage"), "verified"),
        (("status", "reviewed"), True),
        (("status", "holds_cleared"), 1),
        (("status", "published"), True),
    ]
    for path, value in mutations:
        changed = copy.deepcopy(data)
        target = changed
        for key in path[:-1]:
            target = target[key]
        target[path[-1]] = value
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
