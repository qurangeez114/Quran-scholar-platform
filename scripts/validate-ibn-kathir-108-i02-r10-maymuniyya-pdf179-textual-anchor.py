#!/usr/bin/env python3
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-I02" and d["scope"]["route_id"]=="R10"
assert "PDF viewer p.179" in d["source_observation"]
assert "elides narrator names" in d["r10_alignment"]
assert d["live_readback"]["analysis_rows_for_sura_108"]==0
assert d["chapter_baseline"]=={"claims":74,"active_holds":48,"resolved_holds":0,"complete_scholars":0,"publication_ready":False,"chapter_complete":False}
assert d["hold_changes"]==0 and d["status"]["database_writes"]==0
assert d["status"]["published"] is False and d["status"]["ui_validation"]=="not performed"
print("PASS: PDF p.179 OCR anchors the heading only; exact R10 route and provenance remain unverified, holds unchanged.")
