#!/usr/bin/env python3
"""Validate the bounded Ibn Kathir 108 I02-R09 numeric source-key pattern checkpoint."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-numeric-source-key-pattern-2026-12-15.json"
d = json.loads(PATH.read_text(encoding="utf-8"))

assert d["project_scope"] == "QuranHikma Tafsir only; separate from Global Equb"
assert d["target"] == {
    "claim_id": "108-I02",
    "route_id": "I02-R09",
    "subclaim_id": "english-source-key-774-semantic-pattern",
    "surah": 108,
    "verses": [1, 2, 3],
    "scholar": "Ibn Kathir",
}
base = d["baseline"]
assert base["blocker_matrix"]["source_level_claims"] == 74
assert base["blocker_matrix"]["active_holds"] == 48
assert base["blocker_matrix"]["resolved_holds"] == 0
assert base["six_scholar_readiness"]["complete_scholars"] == 0
assert base["six_scholar_readiness"]["publication_ready"] is False
live = d["live_read_only_audit"]
assert live["access"] == "SELECT-only"
assert live["tafsir_entries_surah_108"] == 27
assert live["tafsir_accuracy_analysis_surah_108"] == 0
k = live["source_key_774"]
assert (k["row_count"], k["surah_count"], k["min_surah"], k["max_surah"]) == (6235, 114, 1, 114)
assert k["distinct_content_hashes"] == 1894
assert [r["id"] for r in live["surah_108_english_rows"]] == [11079, 11080, 11081]
assert {r["md5"] for r in live["surah_108_english_rows"]} == {"5593d647a3c023779db6fe6b778325e5"}
assert [r["id"] for r in live["surah_108_arabic_rows"]] == [48457, 48458, 48459]
assert {r["md5"] for r in live["surah_108_arabic_rows"]} == {"56aa011d81a20c7c3a557d76a6305007"}
pattern = {r["scholar_key"]: (r["source_url"], r["corresponding_ah_death_year"]) for r in live["cross_scholar_numeric_values"]}
assert pattern == {
    "ibn_abbas": ("68", 68),
    "tabari": ("310", 310),
    "qurtubi": ("671", 671),
    "ibn_kathir": ("774", 774),
    "jalalayn": ("864", 864),
    "saadi": ("1376", 1376),
}
assert len(d["external_biographical_anchors"]) == 6
assert d["finding"]["status"] == "strong_cross-corpus_pattern_not_original-import-policy-proof"
assert any("original importer" in x for x in d["finding"]["limits"])
assert any("does not authenticate" in x for x in d["finding"]["limits"])
status = d["status"]
assert status == {
    "staged": True,
    "independent_scholarly_review": "pending",
    "human_approval": "pending",
    "published": False,
    "database_written": False,
    "database_rows_changed": 0,
    "live_ui_validated": False,
    "holds_cleared": 0,
    "active_holds_before": 48,
    "active_holds_after": 48,
    "surah_108_complete": False,
    "advance_to_surah_107": False,
}
assert "Do not map 774" in d["next_target"]["do_not"][0]
assert d["validation"]["result"] == "PASS"

for path, value in [
    (("status", "holds_cleared"), 1),
    (("status", "database_written"), True),
    (("status", "surah_108_complete"), True),
    (("status", "advance_to_surah_107"), True),
]:
    bad = copy.deepcopy(d)
    bad[path[0]][path[1]] = value
    assert bad["status"] != status

print("PASS: numeric source-key pattern is bounded; 74 claims/48 holds preserved; no publication")
