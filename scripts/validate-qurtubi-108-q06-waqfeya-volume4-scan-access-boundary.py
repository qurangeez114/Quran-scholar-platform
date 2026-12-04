#!/usr/bin/env python3
"""Guard the staged Q06 source-access note against unsupported closure or attribution."""
from copy import deepcopy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKPOINT = ROOT / "data/tafsir/staging/qurtubi-108-q06-waqfeya-volume4-scan-access-boundary-2026-12-04.json"
REQUIRED_HOLDS = {f"108-QURTUBI-SCHOLAR-H{i:02d}" for i in range(1, 9)}

def validate(d):
    assert d["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1"
    assert d["target"]["claim_id"] == "108-Q06"
    assert d["target"]["subclaim_id"] == "nested-quote-edition-facsimile-access-boundary"
    assert d["preflight"]["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
    assert d["baseline"]["chapter_source_level_claims"] == 74
    assert d["baseline"]["chapter_active_holds"] == 48
    assert d["baseline"]["chapter_holds_cleared"] == 0
    assert d["baseline"]["qurtubi_active_holds"] == 8
    assert d["baseline"]["qurtubi_holds_resolved"] == 0
    assert set(d["unresolved_holds"]) == REQUIRED_HOLDS
    assert d["bounded_finding"]["q06_voice_boundary"].startswith("UNRESOLVED")
    assert d["bounded_finding"]["edition_mapping"].endswith("remains unmapped.")
    pdf = next(s for s in d["source_anchors"] if s["source_id"] == "waqfeya_archive_volume4_candidate")
    assert "could not be inspected" in pdf["finding"]
    assert d["live_rows"][0]["source_url"] == "671"
    assert d["live_rows"][1]["source_url"] == "671"
    a = d["action"]
    assert a["live_rows_changed"] is False
    assert a["sql_executed"] is False
    assert a["holds_cleared"] == 0
    assert a["published"] is False
    assert a["ui_validated"] is False
    assert a["deployed"] is False

def main():
    d = json.loads(CHECKPOINT.read_text(encoding="utf-8"))
    validate(d)
    unsafe = []
    for label, mutate in [
        ("resolved voice", lambda x: x["bounded_finding"].update(q06_voice_boundary="RESOLVED")),
        ("source URL remap", lambda x: x["live_rows"][0].update(source_url="https://example.invalid/")),
        ("hold clearance", lambda x: x["baseline"].update(chapter_holds_cleared=1)),
        ("hold deletion", lambda x: x["unresolved_holds"].pop()),
        ("publication", lambda x: x["action"].update(published=True)),
        ("database write", lambda x: x["action"].update(live_rows_changed=True)),
        ("SQL execution", lambda x: x["action"].update(sql_executed=True)),
    ]:
        candidate = deepcopy(d)
        mutate(candidate)
        try:
            validate(candidate)
        except (AssertionError, KeyError, StopIteration):
            unsafe.append(label)
        else:
            raise AssertionError(f"unsafe mutation accepted: {label}")
    assert len(unsafe) == 7
    print(f"PASS: checkpoint valid; rejected {len(unsafe)} unsafe mutations ({', '.join(unsafe)})")

if __name__ == "__main__":
    main()
