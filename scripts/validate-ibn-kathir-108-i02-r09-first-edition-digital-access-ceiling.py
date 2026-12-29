#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-first-edition-digital-access-ceiling-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("first-edition-digital-access-ceiling-v1")
    scope = data["scope"]
    assert scope["surah"] == 108
    assert scope["claim_id"] == "108-I02"
    assert scope["route_id"] == "I02-R09"
    assert scope["subclaim_id"] == "I02-R09-FIRST-EDITION-DIGITAL-ACCESS-CEILING"
    preflight = data["preflight"]
    assert preflight["claims_total"] == 74
    assert preflight["active_holds"] == 48
    assert preflight["advance_to_surah_107"] is False
    assert preflight["conflicting_r09_pr_found"] is False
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
    identity = data["first_edition_catalog_identity"]
    assert identity["edition"] == "1st ed."
    assert identity["year"] == 2000
    assert identity["open_library_edition_id"] == "OL19747845M"
    assert identity["volume_10_isbn_10_from_google_books_catalog"] == "9960892921"
    assert identity["volume_10_cataloged_pages_from_google_books"] == 696
    ol = data["open_library_api_read"]
    assert ol["returned_number_of_pages"] == 10
    assert "ten-volume set" in ol["pagination_interpretation"]
    assert ol["ocaid_field"] is None
    assert ol["ia_field"] is None
    assert ol["covers_field"] is None
    assert "no Open Library/Internet Archive scan identifier" in ol["access_result"]
    ia = data["internet_archive_exact_isbn_reads"]
    assert [item["query"] for item in ia] == ["isbn:9960892921", "isbn:9789960892924"]
    assert all(item["num_found"] == 0 for item in ia)
    finding = data["finding"]
    assert finding["classification"] == "first_edition_catalog_record_without_digital_page_witness"
    assert "exact Internet Archive ISBN searches return no item" in finding["source_confirmed_observation"]
    assert finding["catalog_boundary"].endswith("Al-Kawthar page.")
    assert finding["live_fidelity_effect"].startswith("No production correction is proposed")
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
        (("finding", "classification"), "first_edition_page_verified"),
        (("open_library_api_read", "ocaid_field"), "invented-scan-id"),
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
