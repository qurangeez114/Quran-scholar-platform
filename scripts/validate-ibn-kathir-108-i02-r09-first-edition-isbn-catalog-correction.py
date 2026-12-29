#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-first-edition-isbn-catalog-correction-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("first-edition-isbn-catalog-correction-v1")
    scope = data["scope"]
    assert (scope["surah"], scope["claim_id"], scope["route_id"]) == (108, "108-I02", "I02-R09")
    assert scope["supersedes_checkpoint"].endswith("isbn-edition-ambiguity-2026-12-16.json")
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
    witnesses = data["witnesses"]
    first = witnesses["google_books_2000_volume10"]
    second = witnesses["darussalam_2003_second_edition"]
    assert first["recorded_year"] == 2000
    assert first["original_from"] == "University of Michigan"
    assert first["isbn_10"] == "1591440211"
    assert first["isbn_13"] == "9781591440215"
    assert first["recorded_pages"] == 696
    assert second["edition_statement"] == "Second Edition: July 2003"
    assert second["isbn_10"] == "9960892921"
    assert second["isbn_13"] == "9789960892924"
    assert second["cataloged_pages"] == 664
    assert first["isbn_10"] != second["isbn_10"]
    assert witnesses["brunei_approved_books_register"]["isbn_volume10"] == second["isbn_10"]
    assert "cannot establish" in witnesses["superseded_secondary_listing"]["reason_rejected_for_edition_inference"]
    holding = witnesses["university_of_lahore_2000_holding"]
    assert holding["status"] == "actionable_physical_holding_lead_not_edition_page_proof"
    assert len(holding["available_barcodes_observed"]) == 9
    finding = data["finding"]
    assert finding["classification"] == "prior_isbn_reuse_inference_superseded_by_stronger_catalog_record"
    assert finding["superseded_inference"].endswith("is not retained.")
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
        (("witnesses", "google_books_2000_volume10", "isbn_10"), "9960892921"),
        (("finding", "classification"), "verified_first_edition_pages"),
        (("status", "reviewed"), True),
        (("status", "holds_cleared"), 1),
        (("status", "first_edition_page_hold"), "cleared"),
        (("status", "published"), True)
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
