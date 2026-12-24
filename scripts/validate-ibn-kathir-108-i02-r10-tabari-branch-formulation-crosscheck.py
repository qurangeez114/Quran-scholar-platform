import json
from pathlib import Path
d=json.loads(Path("data/tafsir/staging/ibn-kathir-108-i02-r10-tabari-branch-formulation-crosscheck-2026-12-11.json").read_text(encoding="utf-8"))
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["ibn_kathir_active_holds"]==8 and d["preflight"]["ibn_kathir_resolved_holds"]==0
assert "separately introduces Waki" in d["source_anchors"]["tabari_digital"]["observed"]
assert "not separate two-report wording" in d["source_anchors"]["live_arabic"]["observed"]
assert d["action"]=={"live_writes":0,"holds_cleared":0}
assert d["status"]["staged"] and not d["status"]["published"] and not d["status"]["ui_validated"]
assert any("authenticity judgment" in x for x in d["finding"]["not_established"])
print("PASS: route formulation difference recorded; no verdict inferred.")
