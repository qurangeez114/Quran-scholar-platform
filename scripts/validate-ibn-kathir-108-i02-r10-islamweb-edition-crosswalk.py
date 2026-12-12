#!/usr/bin/env python3
"""Validate only the bounded bibliographic crosswalk; never alters live data."""
import json
from pathlib import Path

p=Path(__file__).parents[1]/"data/tafsir/staging/ibn-kathir-108-i02-r10-islamweb-edition-crosswalk-2026-12-12.json"
d=json.loads(p.read_text(encoding="utf-8"))
assert d["repository"]["latest_main_sha"]=="09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["pull_request"]["number"]==540 and d["pull_request"]["state"]=="open_draft"
assert d["preflight"]["blocker_matrix"]["claims"]==74
assert d["preflight"]["blocker_matrix"]["active_holds"]==48
assert d["preflight"]["blocker_matrix"]["resolved_holds"]==0
assert d["preflight"]["six_scholar_readiness"]["ibn_kathir_active_holds"]==8
assert d["preflight"]["six_scholar_readiness"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["pr470"]["live_correction_applied"] is False
w=d["evidence"]["waqfeya"]["metadata"]; i=d["evidence"]["islamweb"]["metadata"]
assert w["publication"]=="1420 AH / 1999 CE" and w["edition_number"]==2
assert i["publication"]=="1422 AH / 2002 CE" and i["edition_number"]=="---"
assert w["publisher"]==i["publisher"]=="Dar Taybah"
assert w["volumes"]==i["parts"]==8
assert d["finding"]["distinct_printing_established"] is False
assert d["finding"]["live_row_edition_provenance_established"] is False
rows={r["id"]:r for r in d["live_readback"]["rows"]}
assert rows[48457]["md5"]=="56aa011d81a20c7c3a557d76a6305007" and rows[48457]["source_url"] is None
assert rows[11079]["md5"]=="5593d647a3c023779db6fe6b778325e5"
assert rows[38030]["md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7" and rows[38030]["source_url"]=="671"
assert d["live_readback"]["accuracy_analysis_rows"]==0 and d["live_readback"]["writes"]==0
assert d["status"]["holds_cleared"]==0 and not d["status"]["reviewed"] and not d["status"]["published"]
assert not d["status"]["ui_validated"] and d["review"]["human_approval"]=="pending"
print("PASS: edition dates preserved as separate catalog records; no live provenance or hold changed.")
