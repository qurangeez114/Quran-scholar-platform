#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-provider-namespace-crosscheck-2026-12-15.json"


def validate(data):
    assert data["scope"]["surah"] == 108
    assert data["scope"]["claim_id"] == "108-I02"
    assert data["scope"]["route_id"] == "I02-R09"
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["project_id"] == "ylosytbxpzxzwfzjpaej"
    assert live["surah_108_tafsir_entry_count"] == 27
    assert live["surah_108_accuracy_analysis_count"] == 0
    assert live["database_writes"] == 0
    assert live["english_rows"]["ids"] == [11079, 11080, 11081]
    assert live["english_rows"]["source_url_legacy_key"] == "774"
    assert live["english_rows"]["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    profile = live["legacy_key_774_corpus_profile"]
    assert profile["rows"] == 6235
    assert profile["surah_range"] == [1, 114]
    assert profile["distinct_fetched_at_values"] == 1
    cross = data["provider_namespace_crosscheck"]
    spa = cross["spa5k_tafsir_api"]
    assert spa["english_ibn_kathir"]["id"] == 35
    assert spa["arabic_ibn_kathir"]["id"] == 22
    assert spa["exact_match_to_live"] is False
    shingles = spa["normalized_eight_word_shingle_comparison"]
    assert shingles["shared_unique_shingles"] == 1401
    assert 0.95 < shingles["live_shingle_coverage"] < 0.96
    assert cross["quran_foundation_api"]["english_ibn_kathir_resource_id"] == 169
    assert "neither" in cross["bounded_finding"]
    assert "Do not silently identify" in cross["prohibited_inference"]
    history = data["repository_history_boundary"]
    assert history["original_loader_or_numeric_source_dictionary_found"] is False
    status = data["status"]
    assert status["stage"] == "staged"
    assert status["independent_scholarly_review"] == "pending"
    assert status["human_approval"] == "pending"
    assert status["published"] is False
    assert status["deployed"] is False
    assert status["ui_validated"] is False
    assert status["claims_total"] == 74
    assert status["active_holds"] == 48
    assert status["holds_cleared_by_this_checkpoint"] == 0
    assert status["r09_source_lineage_hold"] == "active"
    assert status["r09_omission_policy_hold"] == "active"


def assert_unsafe_mutations_fail(data):
    mutations = [
        ("active_holds", 47),
        ("published", True),
        ("holds_cleared_by_this_checkpoint", 1),
    ]
    for key, value in mutations:
        changed = json.loads(json.dumps(data))
        changed["status"][key] = value
        try:
            validate(changed)
        except AssertionError:
            continue
        raise AssertionError(f"unsafe mutation unexpectedly passed: {key}={value!r}")


def main():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    validate(data)
    assert_unsafe_mutations_fail(data)
    print(f"PASS {PATH}")


if __name__ == "__main__":
    main()
