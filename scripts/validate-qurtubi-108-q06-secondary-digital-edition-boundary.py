#!/usr/bin/env python3
"""Validate the staged Qurtubi Q06 secondary digital-source boundary."""
from copy import deepcopy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKPOINT = ROOT / "data/tafsir/staging/qurtubi-108-q06-secondary-digital-edition-boundary-2026-12-04.json"
REQUIRED_HOLDS = {f"108-QURTUBI-SCHOLAR-H{i:02d}" for i in range(1, 9)}

def validate(d):
    assert d["target"]["claim_id"] == "108-Q06"
    assert d["preflight"]["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
    assert d["baseline"]["chapter_source_level_claims"] == 74
    assert d["baseline"]["chapter_active_holds"] == 48
    assert d["baseline"]["chapter_holds_cleared"] == 0
    assert d["baseline"]["qurtubi_active_holds"] == 8
    assert d["baseline"]["qurtubi_holds_resolved"] == 0
    assert set(d["unresolved_holds"]) == REQUIRED_HOLDS
    assert d["bounded_finding"]["q06_voice_boundary"].startswith("UNRESOLVED")
    assert d["bounded_finding"]["edition_mapping"].endswith("unmapped.")
    assert all(r["source_url"] == "671" for r in d["preflight"]["live_qurtubi_s108_v2"].values() if isinstance(r, dict) and "source_url" in r)
    assert all(s["url"].startswith("https://") for s in d["source_anchors"])
    assert d["action"]["live_rows_changed"] is False
    assert d["action"]["sql_executed"] is False
    assert d["action"]["holds_cleared"] == 0
    assert d["action"]["published"] is False
    assert d["action"]["ui_validated"] is False
    assert d["action"]["deployed"] is False

def main():
    d = json.loads(CHECKPOINT.read_text(encoding="utf-8"))
    validate(d)
    rejected = 0
    for change in (
        lambda x: x["bounded_finding"].update(q06_voice_boundary="RESOLVED"),
        lambda x: x["baseline"].update(chapter_holds_cleared=1),
        lambda x: x["unresolved_holds"].pop(),
        lambda x: x["action"].update(published=True),
        lambda x: x["action"].update(live_rows_changed=True),
        lambda x: x["action"].update(sql_executed=True),
    ):
        candidate = deepcopy(d)
        change(candidate)
        try:
            validate(candidate)
        except (AssertionError, KeyError):
            rejected += 1
        else:
            raise AssertionError("unsafe checkpoint mutation accepted")
    assert rejected == 6
    print(f"PASS: Q06 secondary-source checkpoint valid; rejected {rejected} unsafe mutations")

if __name__ == "__main__":
    main()
