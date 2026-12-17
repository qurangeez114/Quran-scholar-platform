#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-public-provenance-repository-ceiling-2026-12-16.json"


def validate(data):
    assert data["scope"]["surah"] == 108
    assert data["scope"]["claim_id"] == "108-I02"
    assert data["scope"]["route_id"] == "I02-R09"
    assert data["preflight"]["claims_total"] == 74
    assert data["preflight"]["active_holds"] == 48
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["english_ids"] == [11079, 11080, 11081]
    assert live["legacy_source_key"] == "774"
    assert live["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["database_writes"] == 0
    qf = data["quran_foundation_public_metadata"]
    assert qf["resource_169_fields"]["id"] == 169
    assert qf["resource_169_fields"]["author_name"] == "Hafiz Ibn Kathir"
    for field in [
        "publisher_field_exposed",
        "translator_field_exposed",
        "editor_field_exposed",
        "abridger_field_exposed",
        "print_edition_field_exposed",
        "route_specific_omission_field_exposed"
    ]:
        assert qf[field] is False
    official = data["quran_official_repository_boundary"]
    assert official["repository"] == "quran/quran.com-frontend"
    assert "DB is private" in official["database_statement"]
    mirror = data["historical_api_mirror_corroboration"]
    assert mirror["authority"].startswith("non-authoritative")
    assert mirror["database_submodule"] == "https://github.com/quran/quran.com-api-db.git"
    assert mirror["treatment"].endswith("not evidence for resource 169's edition.")
    alim = data["alim_official_public_repository_audit"]
    assert alim["recursive_tree_sha"] == "33c5d50e71debd0a89e4eb73ce5639fab3f98ba2"
    assert alim["tree_entries"] == 16014
    assert alim["tree_truncated"] is False
    assert alim["sql_files"] == 0
    assert alim["sqlite_files"] == 0
    assert alim["ibn_kathir_route_template"]["route_code"] == "TIK"
    assert "no tafsir text" in alim["ibn_kathir_route_template"]["behavior"]
    boundary = data["attribution_and_fidelity_boundary"]
    assert boundary["public_repository_provenance_record"].startswith("not present")
    assert boundary["private_or_nonpublic_record"] == "not assessed and may exist"
    assert boundary["print_to_live_lineage"] == "unresolved"
    assert boundary["responsible_agents_for_live_row"] == "unresolved"
    assert boundary["r09_omission_policy"] == "unresolved"
    assert boundary["oral_transmission_authentication"] == "not assessed"
    status = data["status"]
    assert status["stage"] == "staged"
    assert status["independent_scholarly_review"] == "pending"
    assert status["human_approval"] == "pending"
    assert status["published"] is False
    assert status["deployed"] is False
    assert status["ui_validated"] is False
    assert status["holds_cleared"] == 0
    assert status["source_lineage_hold"].startswith("active")
    assert status["r09_omission_policy_hold"] == "active"


def assert_unsafe_mutations_fail(data):
    mutations = [
        (("preflight", "active_holds"), 47),
        (("attribution_and_fidelity_boundary", "private_or_nonpublic_record"), "does not exist"),
        (("attribution_and_fidelity_boundary", "print_to_live_lineage"), "Darussalam 2003 verified"),
        (("status", "holds_cleared"), 1),
        (("status", "published"), True)
    ]
    for path, value in mutations:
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
