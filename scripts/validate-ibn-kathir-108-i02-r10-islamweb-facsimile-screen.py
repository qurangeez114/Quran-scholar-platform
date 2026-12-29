#!/usr/bin/env python3
"""Validate a staging-only Islamweb facsimile search checkpoint."""
import json
from pathlib import Path
p=Path(__file__).parents[1]/"data/tafsir/staging/ibn-kathir-108-i02-r10-islamweb-facsimile-screen-2026-12-12.json"
d=json.loads(p.read_text(encoding="utf-8"))
assert d["repository"]["latest_main_sha"]=="09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["pull_request"]["number"]==540 and d["pull_request"]["state"]=="open_draft"
assert d["preflight"]["blocker_matrix"]["claims"]==74 and d["preflight"]["blocker_matrix"]["active_holds"]==48
assert d["preflight"]["blocker_matrix"]["resolved_holds"]==0
assert d["preflight"]["six_scholar_readiness"]["ibn_kathir_active_holds"]==8
assert d["preflight"]["six_scholar_readiness"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["pr470"]["correction_applied_live"] is False
assert d["records"]["islamweb_record"]["edition"]=="1422/2002; eight parts; edition number blank"
assert d["records"]["islamweb_record"]["facsimile_exposed"] is False
assert d["finding"]["live_row_provenance_established"] is False
rows={x["id"]:x for x in d["live_readback"]["rows"]}
assert rows[48457]["source_url"] is None and rows[48457]["md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert rows[11079]["md5"]=="5593d647a3c023779db6fe6b778325e5"
assert rows[38030]["source_url"]=="671" and rows[38030]["md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7"
assert d["live_readback"]["accuracy_analysis_rows"]==0 and d["live_readback"]["writes"]==0
assert d["status"]["holds_cleared"]==0 and not d["status"]["published"] and not d["status"]["ui_validated"]
print("PASS: metadata-only search; facsimile not found; no live attribution or hold change.")
