#!/usr/bin/env python3
"""Validate the seeder contract conflict without converting it into a provenance claim."""
import json,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path("data/tafsir/staging/ibn-kathir-108-i02-seeder-transform-screen-2026-12-12.json")
d=json.loads(p.read_text(encoding="utf-8"))
assert d["schema_version"]=="quranhikma-ibn-kathir-seeder-transform-screen-v1"
assert d["target"]["entry_id"]==48457
assert d["baseline"]["source_claims"]==74 and d["baseline"]["active_holds"]==48
assert d["baseline"]["ibn_kathir_active_holds"]==8 and d["baseline"]["ibn_kathir_resolved_holds"]==0
assert ".strip()" in d["seeder_source"]["fetch_transform"]
assert d["seeder_source"]["source_url_transform"].endswith("mutable main.")
assert d["seeder_source"]["metadata"].startswith("Does not supply fetched_at")
assert d["live_readonly"]["source_url"] is None
assert d["comparison"]["source_url_matches_seeder"].startswith("no:")
assert d["comparison"]["local_normalized_comparison"]["exact"] is False
assert d["status"]["independent_review"]=="pending" and d["status"]["scholarly_approval"]=="pending"
assert d["status"]["published"] is False and d["status"]["live_change"] is False
assert "cannot establish" in d["comparison"]["interpretation"]
print("PASS: seeder payload mismatch recorded; no importer attribution; holds preserved.")
