#!/usr/bin/env python3
"""Ensure the screened candidates remain bounded to later surahs/proposition workflows."""
import json,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path("data/tafsir/staging/ibn-kathir-108-i02-alternate-importer-screen-2026-12-13.json")
d=json.loads(p.read_text(encoding="utf-8"))
assert d["schema_version"]=="quranhikma-ibn-kathir-alternate-importer-screen-v1"
assert d["target"]["live_entry_id"]==48457 and d["target"]["surah"]==108 and d["target"]["aya"]==1
assert d["baseline"]["source_claims"]==74 and d["baseline"]["active_holds"]==48
assert d["baseline"]["ibn_kathir_active_holds"]==8 and d["baseline"]["ibn_kathir_resolved_holds"]==0
assert d["live_readonly"]["source_url"] is None and d["live_readonly"]["writes"]==0
assert len(d["screened_code_paths"])==4
assert all("110–114" in x["scope"] or "110" in x["scope"] for x in d["screened_code_paths"])
assert d["status"]["independent_review"]=="pending" and d["status"]["scholarly_approval"]=="pending"
assert d["status"]["published"] is False and d["status"]["live_change"] is False
assert "does not establish" in d["conclusion"]
print("PASS: four alternate paths screened; no 108:1 writer established; holds preserved.")
