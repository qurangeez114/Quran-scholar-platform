#!/usr/bin/env python3
"""Guard Q06 exact-PDF search checkpoint against unsupported edition/hold promotion."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "data/tafsir/staging/qurtubi-108-q06-exact-pdf-identifier-catalog-search-boundary-2026-12-04.json"

def validate(d):
    assert d["checkpoint_id"] == "qurtubi-108-q06-exact-pdf-identifier-catalog-search-boundary-2026-12-04"
    assert d["target"]["claim_id"] == "108-Q06" and d["target"]["aya"] == 2
    assert d["preflight"]["blocker_matrix"]["claims"] == 74
    assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
    assert d["preflight"]["blocker_matrix"]["cleared"] == 0
    assert d["baseline"]["active_holds"] == 48 and d["baseline"]["holds_cleared"] == 0
    assert d["finding"]["edition_identity"].startswith("UNVERIFIED")
    assert d["finding"]["q06_speaker_boundary"].startswith("UNRESOLVED")
    assert d["preflight"]["live_read_only"]["qurtubi_108_2_ar"]["source_url"] == "671"
    assert d["preflight"]["live_read_only"]["qurtubi_108_2_en"]["source_url"] == "671"
    assert d["action"]["staged_only"] is True and d["action"]["live_rows_changed"] is False
    assert d["action"]["sql_executed"] is False and d["action"]["holds_cleared"] == 0
    assert d["action"]["published"] is False and d["action"]["deployed"] is False
    assert len(d["unresolved_holds"]) == 8

def main():
    d = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    validate(d)
    mutations = []
    x = copy.deepcopy(d); x["finding"]["edition_identity"] = "VERIFIED"
    mutations.append(x)
    x = copy.deepcopy(d); x["preflight"]["blocker_matrix"]["cleared"] = 1
    mutations.append(x)
    x = copy.deepcopy(d); x["action"]["live_rows_changed"] = True
    mutations.append(x)
    x = copy.deepcopy(d); x["action"]["holds_cleared"] = 1
    mutations.append(x)
    x = copy.deepcopy(d); x["finding"]["q06_speaker_boundary"] = "ATTRIBUTED"
    mutations.append(x)
    x = copy.deepcopy(d); x["preflight"]["live_read_only"]["qurtubi_108_2_ar"]["source_url"] = "https://example.invalid"
    mutations.append(x)
    rejected = 0
    for mutation in mutations:
        try:
            validate(mutation)
        except AssertionError:
            rejected += 1
    assert rejected == len(mutations), f"rejected {rejected}/{len(mutations)} unsafe mutations"
    print(f"PASS: checkpoint validated; {rejected} unsafe mutations rejected")

if __name__ == "__main__":
    main()
