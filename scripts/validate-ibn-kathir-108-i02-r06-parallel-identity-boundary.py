#!/usr/bin/env python3
"""Validate the staged, non-publication R06 parallel identity boundary."""

import json
import sys
from pathlib import Path


def validate(d):
    assert d["schema_version"] == "quranhikma-tafsir-route-followup-v1"
    assert (d["surah"], d["verse"], d["claim_id"], d["route_id"]) == (
        108, 1, "108-I02", "108-I02-R06"
    )
    assert d["status"] == "staged_parallel_identity_witness_rechecked_not_complete"
    assert d["staging_status"] == "staged"
    assert d["independent_scholarly_review"] == "pending"
    assert d["human_approval"] == "pending"
    assert d["published"] is False and d["ui_validated"] is False
    assert d["database_written"] is False

    source = d["source_review"]
    assert source["ibn_kathir_literal_chain"] == "وقال سعيد، عن قتادة، عن أنس"
    assert "سعيد بن أبي عروبة" in source["parallel_identity_witness"]["literal_chain_anchor"]
    assert source["parallel_identity_witness"]["report_number"] == 934
    assert "p. 1365" in source["parallel_identity_witness"]["digital_locator"]
    assert source["parallel_identity_witness"]["retrieval_note"].endswith(
        "direct page open was inaccessible in this run."
    )
    assert "do not expand or replace" in source["comparison"]["interpretation_limit"]
    assert source["comparison"]["authentication"] == "not_assessed"
    assert source["comparison"]["proposition_count_effect"] == 0
    assert source["comparison"]["english_route_anchor_present"] is False

    live = d["live_readback"]
    assert live["access"] == "read_only"
    assert live["arabic_entry_id"] == 48457
    assert live["arabic_md5"] == "56aa011d81a20c7c3a557d76a6305007"
    assert live["normalized_literal_anchor"] == source["ibn_kathir_literal_chain"]
    assert live["normalized_anchor_position_1based"] > 0
    assert live["english_entry_id"] == 11079
    assert live["english_md5"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["english_full_name_anchor_position_1based"] == 0

    baseline = d["baseline"]
    assert baseline["claim_count"] == 74
    assert baseline["active_holds"] == 48
    assert baseline["resolved_holds"] == 0
    assert baseline["ibn_kathir_active_holds"] == 8
    assert baseline["ibn_kathir_resolved_holds"] == 0
    assert baseline["main_commit"] == "b10046e7de34b9dc07362a9658e005834d680771"
    assert len(d["unresolved_holds"]) >= 5


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "data/tafsir/staging/ibn-kathir-108-i02-r06-parallel-identity-boundary-2026-12-09.json"
    )
    validate(json.loads(path.read_text(encoding="utf-8")))
    print("PASS: R06 parallel identity boundary; 74 claims/48 holds retained; no live write.")
