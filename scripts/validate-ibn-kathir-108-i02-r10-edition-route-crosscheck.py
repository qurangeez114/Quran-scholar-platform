#!/usr/bin/env python3
"""Validate bounded Ibn Kathir R10 edition/route cross-check metadata."""
import json
from pathlib import Path

p = Path("data/tafsir/staging/ibn-kathir-108-i02-r10-edition-route-crosscheck-2026-12-11.json")
d = json.loads(p.read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-edition-route-crosscheck-2026-12-11"
assert d["repository"]["main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["baseline_source_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved_holds"] == 0
assert d["preflight"]["blocker_matrix_blob"] == "c867554bad096b2c3c66cd4d55266ef58929f42d"
assert d["preflight"]["closure_readiness_blob"] == "cbc3e6bd60c552de630fc872e94c02bb84d42373"
assert d["pull_request"]["number"] == 540 and d["pull_request"]["state"] == "open_draft"
assert d["preflight"]["pr470"]["live_qurtubi_correction_applied"] is False
live = d["source_anchors"]["live_supabase_rows"]
assert live["arabic"]["id"] == 48457 and live["arabic"]["md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert live["english"]["id"] == 11079 and live["english"]["source_name"] == "Tafsir Ibn Kathir (abridged)"
assert live["english"]["md5"] == "5593d647a3c023779db6fe6b778325e5"
assert d["live_readback"]["accuracy_analysis_rows_sura108"] == 0
w = d["source_anchors"]["identified_edition_digital_witness"]
assert "vol. 8, p. 474" in w["locator"] and "12/717" in w["route_observation"]
assert "Dar al-Kutub al-Ilmiyyah" in w["metadata"]
assert "not an inspected print scan" in w["limitation"].lower()
w2 = d["source_anchors"]["second_digital_witness"]
assert "lines 62-65" in w2["locator"]
assert "independently stated Ibn Kathir chain" in d["attribution_boundary"]["do_not_infer"]
assert "whether any omission is a translation error" in d["finding"]["not_established"]
assert d["actions"][-1].startswith("Staged a dated")
assert d["action"] == {"live_writes": 0, "holds_cleared": 0}
assert d["status"] == {"staged": True, "reviewed": False, "published": False, "ui_validated": False, "live_database_written": False}
assert len(d["preflight"]["related_open_tafsir_prs_reviewed"]) >= 40
print("PASS: two digital witnesses and live Arabic agree in route segmentation; edition provenance and authentication remain unresolved; no live writes or holds cleared.")
