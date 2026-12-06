#!/usr/bin/env python3
"""Validate Qurtubi Q06 edition-specific page-locator checkpoint."""
from copy import deepcopy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/tafsir/staging/qurtubi-108-q06-print-locator-crosswalk-2026-12-04.json"
HOLDS = {f"108-QURTUBI-SCHOLAR-H{i:02d}" for i in range(1, 9)}

def validate(d):
    assert d["target"]["claim_id"] == "108-Q06"
    assert d["preflight"]["blocker_matrix"]["claims"] == 74
    assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
    assert d["preflight"]["blocker_matrix"]["cleared"] == 0
    assert d["preflight"]["live_read_only"]["qurtubi_108_2_ar_md5"] == "3d2217a0c2f75f6efc3f01b0b64c41cd"
    assert d["preflight"]["live_read_only"]["qurtubi_108_2_en_md5"] == "3ed8c6131721eb40bfd56416ad88be28"
    assert d["finding"]["voice_boundary"].startswith("UNRESOLVED")
    assert d["finding"]["source_id"].startswith("671 remains unmapped")
    assert set(d["unresolved_holds"]) == HOLDS
    assert len(d["source_anchors"]) == 4
    assert d["action"]["live_rows_changed"] is False
    assert d["action"]["sql_executed"] is False
    assert d["action"]["holds_cleared"] == 0
    assert d["action"]["published"] is False
    assert d["action"]["ui_validated"] is False
    assert d["action"]["deployed"] is False

def main():
    d = json.loads(FILE.read_text(encoding="utf-8"))
    validate(d)
    checks = (
        lambda x: x["finding"].update(voice_boundary="RESOLVED"),
        lambda x: x["preflight"]["blocker_matrix"].update(cleared=1),
        lambda x: x["unresolved_holds"].pop(),
        lambda x: x["action"].update(published=True),
        lambda x: x["action"].update(live_rows_changed=True),
        lambda x: x["action"].update(sql_executed=True),
    )
    for mutate in checks:
        candidate = deepcopy(d)
        mutate(candidate)
        try:
            validate(candidate)
        except (AssertionError, KeyError):
            continue
        raise AssertionError("unsafe state accepted")
    print(f"PASS: locator boundary checkpoint valid; rejected {len(checks)} unsafe mutations")

if __name__ == "__main__":
    main()
