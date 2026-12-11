#!/usr/bin/env python3
"""Guard the staged R07 comparison against name normalization and hold clearing."""

import json
import sys
from pathlib import Path


def validate(d):
    assert d["schema_version"] == "quranhikma-tafsir-route-followup-v1"
    assert (d["surah"], d["verse"], d["claim_id"], d["route_id"]) == (
        108, 1, "108-I02", "108-I02-R07"
    )
    assert d["status"] == "staged_digital_witness_variants_preserved_not_complete"
    assert d["staging_status"] == "staged"
    assert d["independent_scholarly_review"] == "pending"
    assert d["human_approval"] == "pending"
    assert d["published"] is False and d["ui_validated"] is False
    assert d["database_written"] is False

    ik = d["ibn_kathir_witness"]["literal_chain"]
    assert "أبو أيوب العباسي" in ik and "إبراهيم بن سعد" in ik
    assert "محمد بن عبد الله، ابن أخي ابن شهاب" in ik
    assert len(d["tabari_digital_witnesses"]) == 2
    tabari = d["tabari_digital_witnesses"][0]["literal_chain"]
    assert "أبو أيوب العباس" in tabari and "إبراهيم بن مسعدة" in tabari
    assert "محمد بن عبد الله بن مسلم ابن أخي ابن شهاب" in tabari

    variants = d["comparison"]["preserved_variants"]
    assert len(variants) == 3
    assert d["comparison"]["normalization"] == "none"
    assert d["comparison"]["authentication"] == "not_assessed"
    assert d["comparison"]["proposition_count_effect"] == 0
    assert d["comparison"]["independent_tafsir_proposition"] is False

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
        "data/tafsir/staging/ibn-kathir-108-i02-r07-witness-variants-2026-12-09.json"
    )
    validate(json.loads(path.read_text(encoding="utf-8")))
    print("PASS: R07 digital variants preserved; no normalization, no hold cleared, no live write.")
