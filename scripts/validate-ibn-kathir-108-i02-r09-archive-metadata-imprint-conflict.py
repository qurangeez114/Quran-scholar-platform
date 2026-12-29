#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-archive-metadata-imprint-conflict-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("archive-metadata-imprint-conflict-v1")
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
    witnesses = data["witnesses"]
    combined = witnesses["internet_archive_combined_item"]
    assert combined["item_metadata_date"] == "2000-02-01"
    assert combined["volume10_imprint_observation"].startswith("The embedded Volume 10")
    assert "Second Edition: July 2003" in combined["volume10_imprint_observation"]
    assert combined["metadata_conflict"].endswith("embedded Volume 10 edition.")
    volume = witnesses["internet_archive_volume_set_item"]
    assert volume["volume10_image_pdf_sha256"] == "234f84509446b8fcd98c2911c7ea9851abc0e5d10600c3ddadba10b74bf9b58c"
    assert volume["volume10_text_pdf_sha256"] == "7fb48f6dcbbaadd8675d6287f00e15702d61d118d07fe0dbfbf6fcca59073788"
    assert witnesses["qpo_mirrors"]["finding"].endswith("neither supplies a first-edition witness.")
    finding = data["finding"]
    assert finding["classification"] == "archive_item_date_conflicts_with_embedded_volume10_imprint"
    assert finding["evidence_rule"].startswith("For edition attribution")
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
        (("witnesses", "internet_archive_combined_item", "item_metadata_date"), "2003-07-01"),
        (("finding", "classification"), "verified_first_edition"),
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
