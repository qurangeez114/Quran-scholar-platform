#!/usr/bin/env python3
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-I02" and d["scope"]["route_id"]=="R10"
assert d["external_source"]["pdf_page"]==179
assert "ellipses" in d["external_source"]["finding"]
assert "does not show whether" in d["comparison"]
assert d["holds"]=={"source_level_claims":74,"active":48,"resolved":0,"changed":0}
assert d["review_status"]["database_writes"]==0
assert d["review_status"]["published"] is False
assert d["review_status"]["independent_review"]=="pending"
print("PASS: OCR supports section/page locator only; route comparison, provenance, approval and 74/48 holds remain open.")
