#!/usr/bin/env python3
"""Validate the bounded importer/migration candidate screen."""
import json,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path("data/tafsir/staging/ibn-kathir-108-i02-seed-migration-screen-2026-12-13.json")
d=json.loads(p.read_text(encoding="utf-8"))
assert d["schema_version"]=="quranhikma-ibn-kathir-seed-migration-screen-v1"
assert d["target"]["live_row_id"]==48457 and d["target"]["surah"]==108 and d["target"]["ayah"]==1
assert d["baseline"]["claims"]==74 and d["baseline"]["active_holds"]==48
assert d["baseline"]["ibn_kathir_active_holds"]==8 and d["baseline"]["ibn_kathir_resolved_holds"]==0
assert len(d["additional_paths"])==4
assert all("110–114" in x["scope"] or "chapter 9" in x["scope"] or "sura 9" in x["scope"] for x in d["additional_paths"])
assert d["live_readonly"]["source_url"] is None and d["live_readonly"]["writes"]==0
assert d["status"]["independent_review"]=="pending" and d["status"]["scholarly_approval"]=="pending"
assert d["status"]["published"] is False and d["status"]["live_change"] is False
assert "Do not infer" in d["conclusion"]
print("PASS: candidate scope screen remains bounded; row provenance and holds unresolved.")
