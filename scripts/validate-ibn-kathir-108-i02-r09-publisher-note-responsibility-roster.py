#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-publisher-note-responsibility-roster-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("publisher-note-responsibility-roster-v1")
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
    assert live["qurtubi_control"]["arabic_muqatil_position"] == 52
    assert live["qurtubi_control"]["english_mujahid_position"] == 82
    assert live["qurtubi_control"]["english_muqatil_position"] == 0
    assert live["database_writes"] == 0
    witness = data["publisher_note_witness"]
    assert witness["statement_date_place"] == "Riyadh, March 2000"
    assert witness["signatory"].startswith("Abdul-Malik Mujahid")
    assert "project-level responsibility roster" in witness["witness_boundary"]
    roster = data["responsibility_roster"]
    assert len(roster["english_translation_team"]) == 6
    assert len(roster["english_editing_team"]) == 9
    assert roster["volume_or_passage_assignment_available"] is False
    assert "Safi-ur-Rahman Al-Mubarakpuri" in roster["arabic_abridgment_supervision"]
    roles = data["role_boundaries"]
    assert roles["supervisor_vs_translator"].endswith("six translators.")
    assert roles["project_roster_vs_passage_assignment"].startswith("No source inspected assigns")
    assert roles["print_project_vs_live_resource"].startswith("No source inspected maps")
    finding = data["finding"]
    assert finding["classification"] == "project_level_responsibility_roster_source_confirmed_passage_assignment_unresolved"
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
        (("responsibility_roster", "volume_or_passage_assignment_available"), True),
        (("role_boundaries", "print_project_vs_live_resource"), "verified mapping"),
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
