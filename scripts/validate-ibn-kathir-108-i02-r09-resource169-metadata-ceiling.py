#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-resource169-metadata-ceiling-2026-12-15.json"


def validate(data):
    assert data["scope"]["surah"] == 108
    assert data["scope"]["claim_id"] == "108-I02"
    assert data["scope"]["route_id"] == "I02-R09"
    assert data["preflight"]["claims_total"] == 74
    assert data["preflight"]["active_holds"] == 48
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["surah_108_tafsir_entries"] == 27
    assert live["surah_108_accuracy_analysis_rows"] == 0
    assert live["english_ids"] == [11079, 11080, 11081]
    assert live["legacy_source_key"] == "774"
    assert live["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["database_writes"] == 0
    assert data["prior_exact_match"]["provider_resource_id"] == 169
    assert data["prior_exact_match"]["byte_exact_live_match"] is True
    qf = data["quran_foundation_official_metadata"]
    assert qf["resource_id"] == 169
    assert qf["author_name"] == "Hafiz Ibn Kathir"
    for field in [
        "publisher_field_exposed",
        "translator_field_exposed",
        "editor_field_exposed",
        "print_edition_field_exposed",
        "abridger_field_exposed",
    ]:
        assert qf[field] is False
    lead = data["official_quran_mcp_provisional_lead"]
    assert lead["qf_resource_id"] == 169
    assert lead["upstream_source"] == "Alim.org"
    assert lead["provenance_status"] == "provisional-internal"
    assert "Candidate upstream" in lead["treatment"]
    parallel = data["alim_surah_108_public_parallel"]
    assert parallel["byte_exact_comparison_performed"] is False
    assert parallel["publisher_or_print_edition_displayed_in_checked_page"] is False
    assert parallel["independent_witness_claim"] is False
    boundary = data["attribution_and_fidelity_boundary"]
    assert boundary["upstream_alim_lineage"] == "provisional lead only"
    assert boundary["print_edition"] == "unresolved"
    assert boundary["translator_editor_abridger"] == "unresolved"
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
    assert status["source_lineage_hold"] == "active pending independent review"
    assert status["r09_omission_policy_hold"] == "active"


def assert_unsafe_mutations_fail(data):
    mutations = [
        (("preflight", "active_holds"), 47),
        (("official_quran_mcp_provisional_lead", "provenance_status"), "verified"),
        (("attribution_and_fidelity_boundary", "print_edition"), "Darussalam"),
        (("status", "holds_cleared"), 1),
        (("status", "published"), True),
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
