#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-embedded-quran-translation-adaptation-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("embedded-quran-translation-adaptation-v1")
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
    assert live["english_ids"] == [11079, 11080, 11081]
    assert live["legacy_source_key"] == "774"
    assert live["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert list(live["adapted_phrase_positions_each"].values()) == [362, 402, 455]
    assert all(value == 0 for value in live["base_only_phrase_positions_each"].values())
    assert live["database_writes"] == 0
    sources = data["source_witnesses"]
    assert "Al-Hilali and Muhammad Muhsin Khan" in sources["darussalam_publisher_note"]["statement"]
    assert sources["bound_volume_10_scan"]["full_pdf_sha256"] == "234f84509446b8fcd98c2911c7ea9851abc0e5d10600c3ddadba10b74bf9b58c"
    assert sources["bound_volume_10_scan"]["printed_page"] == 606
    assert sources["hilali_khan_parallel"]["attribution_boundary"].startswith("The parallel service's short label")
    comparisons = data["verse_comparison"]
    assert [item["verse"] for item in comparisons] == ["108:1", "108:2", "108:3"]
    assert all(item["darussalam_volume_10"] == item["live_embedded_recitation"] for item in comparisons)
    assert comparisons[2]["hilali_khan_parallel"].startswith("For he who makes you angry")
    assert comparisons[2]["darussalam_volume_10"] == "For he who hates you, he will be cut off."
    finding = data["finding"]
    assert finding["classification"] == "hilali_khan_base_with_source_confirmed_darussalam_editorial_adaptation"
    assert finding["prohibited_labels"][0].startswith("Do not label")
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
        (("live_readback", "base_only_phrase_positions_each", "verse_3_makes_you_angry"), 1),
        (("finding", "classification"), "verbatim_hilali_khan"),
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
