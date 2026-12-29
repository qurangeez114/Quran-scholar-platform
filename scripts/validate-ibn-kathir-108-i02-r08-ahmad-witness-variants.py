#!/usr/bin/env python3
"""Validate R08 source-scope, locator variants, live anchors, and held status."""

import json
import sys
from pathlib import Path


def validate(d):
    assert d["schema_version"] == "quranhikma-tafsir-route-followup-v1"
    assert (d["surah"], d["verse"], d["claim_id"], d["route_id"]) == (
        108, 1, "108-I02", "108-I02-R08"
    )
    assert d["status"] == "staged_ahmad_digital_witness_and_locator_variants_not_complete"
    assert d["independent_scholarly_review"] == "pending"
    assert d["human_approval"] == "pending"
    assert d["published"] is False and d["ui_validated"] is False
    assert d["database_written"] is False

    ik = d["ibn_kathir_witness"]["literal_chain"]
    assert "أبو سلمة الخزاعي" in ik
    assert "عبد الله بن مسلم بن شهاب عن أنس" in ik
    assert {13306, 13330}.issubset(
        {x["hadith_number"] for x in d["ahmad_digital_witnesses"]}
    )
    assert all("عبد الوهاب بن أبي بكر" in x["literal_chain"] for x in d["ahmad_digital_witnesses"])
    assert len(d["comparison"]["preserved_variants"]) == 4
    assert d["comparison"]["normalization"] == "none"
    assert d["comparison"]["authentication"] == "not_assessed"
    assert d["comparison"]["proposition_count_effect"] == 0

    live = d["live_readback"]
    assert live["access"] == "read_only"
    assert live["arabic_entry_id"] == 48457
    assert live["arabic_md5"] == "56aa011d81a20c7c3a557d76a6305007"
    assert all(v > 0 for v in live["normalized_anchor_positions_1based"].values())
    assert live["english_entry_id"] == 11079
    assert live["english_md5"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["normalized_chain_anchor_positions_english"] == [0, 0, 0, 0]

    base = d["closure_baseline"]
    assert base["claims"] == 74 and base["active_holds"] == 48
    assert base["resolved_holds"] == 0 and base["ibn_kathir_active_holds"] == 8
    assert base["ibn_kathir_resolved_holds"] == 0
    assert d["repository_preflight"]["pr470"]["draft"] is True
    assert d["repository_preflight"]["pr470"]["merged"] is False


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "data/tafsir/staging/ibn-kathir-108-i02-r08-ahmad-witness-variants-2026-12-09.json"
    )
    validate(json.loads(path.read_text(encoding="utf-8")))
    print("PASS: R08 variants/numbering preserved; live anchors verified; no hold cleared or live write.")
