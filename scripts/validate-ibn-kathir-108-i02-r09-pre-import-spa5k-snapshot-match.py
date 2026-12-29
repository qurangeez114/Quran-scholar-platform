#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-pre-import-spa5k-snapshot-match-2026-12-15.json"


def validate(data):
    assert data["scope"]["surah"] == 108
    assert data["scope"]["claim_id"] == "108-I02"
    assert data["scope"]["route_id"] == "I02-R09"
    baseline = data["required_baseline_readback"]
    assert baseline["claims_total"] == 74
    assert baseline["active_holds"] == 48
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["surah_108_tafsir_entries"] == 27
    assert live["surah_108_accuracy_analysis_rows"] == 0
    assert [row["id"] for row in live["english_rows"]] == [11079, 11080, 11081]
    assert live["legacy_source_key"] == "774"
    assert live["content_chars_each"] == 8683
    assert live["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["database_writes"] == 0
    match = data["immutable_snapshot_match"]
    assert match["pre_import_commit"]["sha"] == "0d94afb9dbcffbc3568156f08c4e9d589c4a72c6"
    assert match["surah_file"]["blob_sha"] == "6d88a61aafd4286f59d3ac196b43b6f8fdb914bb"
    assert match["surah_file"]["entries"] == 3
    assert match["surah_file"]["all_three_entries_repeat_same_chapter_block"] is True
    assert match["surah_file"]["byte_exact_match_to_live_rows_11079_11081"] is True
    assert match["edition_metadata"]["provider_resource_id"] == 169
    assert match["edition_metadata"]["name"] == "Tafsir Ibn Kathir (abridged)"
    assert match["edition_metadata"]["source"] == "https://quran.com/"
    assert "local legacy" in match["local_key_boundary"]
    later = data["post_live_snapshot_change"]
    assert later["commit"]["sha"] == "d9e451d9e16690d33a6211de4348629725db2aa8"
    assert later["content_chars_each"] == 9194
    assert later["byte_exact_match_to_live"] is False
    assert later["edition_metadata"]["provider_resource_id"] == 35
    bounds = data["scholarly_boundaries"]
    assert bounds["print_edition_identified"] is False
    assert bounds["r09_omission_policy_identified"] is False
    assert bounds["independent_witness_claim"] is False
    status = data["review_and_publication_status"]
    assert status["stage"] == "staged"
    assert status["independent_scholarly_review"] == "pending"
    assert status["human_approval"] == "pending"
    assert status["published"] is False
    assert status["deployed"] is False
    assert status["ui_validated"] is False
    assert status["holds_cleared"] == 0
    assert status["source_lineage_hold"] == "active pending independent review"
    assert status["r09_omission_policy_hold"] == "active"
    assert data["qurtubi_470_boundary"]["production_correction_applied"] is False


def assert_unsafe_mutations_fail(data):
    for path, value in [
        (("required_baseline_readback", "active_holds"), 47),
        (("review_and_publication_status", "holds_cleared"), 1),
        (("review_and_publication_status", "published"), True),
        (("scholarly_boundaries", "print_edition_identified"), True),
        (("post_live_snapshot_change", "byte_exact_match_to_live"), True)
    ]:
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
