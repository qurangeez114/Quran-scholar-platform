#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-darussalam-numbering-basis-ceiling-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("numbering-basis-ceiling-v1")
    scope = data["scope"]
    assert scope["surah"] == 108
    assert scope["claim_id"] == "108-I02"
    assert scope["route_id"] == "I02-R09"
    assert scope["subclaim_id"] == "I02-R09-DARUSSALAM-BUKHARI-NUMBERING-BASIS"
    preflight = data["preflight"]
    assert preflight["claims_total"] == 74
    assert preflight["active_holds"] == 48
    assert preflight["conflicting_locator_pr_found"] is False
    assert preflight["related_muslim_locator_scope_excluded"] is True
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["project_id"] == "ylosytbxpzxzwfzjpaej"
    assert live["english_ids"] == [11079, 11080, 11081]
    assert live["legacy_source_key"] == "774"
    assert live["content_length_each"] == 8683
    assert live["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["locator_4946_position_each"] == 0
    assert live["locator_4964_position_each"] == 0
    assert live["database_writes"] == 0
    tafsir = data["tafsir_print_witness"]
    assert tafsir["pdf_sha256"] == "234f84509446b8fcd98c2911c7ea9851abc0e5d10600c3ddadba10b74bf9b58c"
    assert tafsir["pdf_page"] == 610
    assert tafsir["printed_page"] == 608
    assert tafsir["visible_footnote"] == "Al-Bukhari no. 4946."
    front = data["volume10_front_matter_check"]
    assert "no declaration" in front["bounded_result"]
    assert front["limit"].startswith("Pages 1-30 are a bounded")
    collection = data["same_publisher_collection_witness"]
    assert collection["publisher"] == "Darussalam Publishers and Distributors"
    assert collection["volume_isbn"] == "9960-717-37-2"
    assert collection["pdf_sha256"] == "5c5ca5872065a3986f17d78638c98feef5b7a122aeeda04087ce75f8cd963abf"
    assert collection["pdf_page"] == 412
    assert collection["printed_page"] == 411
    assert collection["visible_number"] == 4964
    assert collection["reporter"] == "Anas ibn Malik"
    assert collection["visible_arabic_route"] == ["Adam", "Shayban", "Qatada", "Anas ibn Malik"]
    wrong = data["nonmatching_4946_record"]
    assert wrong["number"] == 4946
    assert wrong["reporter"] == "Ali ibn Abi Talib"
    assert wrong["matches_al_kawthar_report"] is False
    assert data["external_corroboration"]["cross_number_table"]["role"] == "secondary corroboration only"
    finding = data["finding"]
    assert finding["classification"] == "unresolved_print_locator_conflict"
    assert finding["likely_explanation"] == "digit transposition is strongly supported but remains unapproved"
    assert finding["live_fidelity_effect"].startswith("No live numeric correction is needed")
    assert finding["hold_effect"].endswith("clear no hold.")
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
    assert status["printed_locator_conflict"] == "active"


def assert_unsafe_mutations_fail(data):
    mutations = [
        (("preflight", "active_holds"), 47),
        (("finding", "classification"), "confirmed_typographical_error"),
        (("finding", "likely_explanation"), "confirmed digit transposition"),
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
