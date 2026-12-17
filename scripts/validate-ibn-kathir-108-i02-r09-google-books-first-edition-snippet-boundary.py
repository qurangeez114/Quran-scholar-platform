#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-google-books-first-edition-snippet-boundary-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("google-books-first-edition-snippet-boundary-v1")
    scope = data["scope"]
    assert (scope["surah"], scope["claim_id"], scope["route_id"]) == (108, "108-I02", "I02-R09")
    preflight = data["preflight"]
    assert preflight["claims_total"] == 74
    assert preflight["active_holds"] == 48
    assert preflight["advance_to_surah_107"] is False
    assert preflight["conflicting_r09_pr_found"] is False
    assert preflight["pr_541_reviews"] == 0
    assert preflight["blocker_matrix_blob"] == "c867554bad096b2c3c66cd4d55266ef58929f42d"
    assert preflight["closure_readiness_blob"] == "a11c785d921c8f34b96fc8d4403a05d316800165"
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["ibn_kathir_english_ids"] == [11079, 11080, 11081]
    assert live["ibn_kathir_legacy_source_key"] == "774"
    assert live["ibn_kathir_content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["database_writes"] == 0
    witness = data["witness"]
    assert witness["volume_id"] == "JfDXAAAAMAAJ"
    catalog = witness["catalog_identity"]
    assert catalog["year"] == 2000
    assert catalog["original_from"] == "University of Michigan"
    assert catalog["isbn_10"] == "1591440211"
    assert catalog["cataloged_pages"] == 696
    searches = witness["search_observations"]
    assert searches["Kawthar"]["result_count"] == 4
    assert searches["Kawthar"]["displayed_printed_pages"] == [14, 606, 609]
    assert "Chapter - 108" in searches["Kawthar"]["page_606_snippet"]
    assert searches["Kawthar"]["page_609_snippet"].endswith("609")
    assert searches["4946"]["result_count"] == 0
    assert searches["4964"]["result_count"] == 0
    assert searches["This is the wording of Al-Bukhari"]["displayed_printed_page"] == 240
    finding = data["finding"]
    assert finding["classification"] == "first_edition_indexed_chapter_range_confirmed_locator_unresolved"
    assert "not evidence" in finding["evidence_rule"]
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
    assert status["first_edition_page_hold"] == "active"


def assert_unsafe_mutations_fail(data):
    mutations = [
        (("preflight", "active_holds"), 47),
        (("witness", "search_observations", "4946", "result_count"), 1),
        (("finding", "classification"), "printed_locator_verified"),
        (("status", "reviewed"), True),
        (("status", "holds_cleared"), 1),
        (("status", "printed_locator_conflict"), "cleared"),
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
