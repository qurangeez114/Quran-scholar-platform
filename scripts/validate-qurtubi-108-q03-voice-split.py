#!/usr/bin/env python3
"""Read-only validator for the staged Qurtubi 108-Q03 voice-boundary checkpoint."""
import json, sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else "data/tafsir/staging/qurtubi-108-q03-voice-split-2026-12-07.json")
d=json.loads(p.read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-Q03" and d["scope"]["verse"]==1
assert d["closure_baseline"]["baseline_total"]==74
assert d["closure_baseline"]["active_holds"]==48
assert d["closure_baseline"]["qurtubi_publication_ready"]==0
assert d["closure_baseline"]["holds_cleared"]==0
assert d["live_read_only"]["write_performed"] is False
assert d["live_read_only"]["counts"]["tafsir_entries"]=={"total":54992,"surah_108":27}
assert d["live_read_only"]["counts"]["tafsir_accuracy_analysis"]=={"total":331,"surah_108":0}
rows={x["id"]:x for x in d["live_read_only"]["rows"]}
assert rows[13239]["language"]=="ar" and rows[38030]["language"]=="en"
assert rows[13239]["sha256"]=="e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert rows[38030]["sha256"]=="60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert rows[13239]["source_url"]==rows[38030]["source_url"]=="671"
assert d["source_witness"]["arabic_anchors"][0].endswith("قاله عطاء")
assert "عن أنس قال" in d["source_witness"]["arabic_anchors"][1]
assert "قال : فإنه نهر وعدنيه ربي" in d["source_witness"]["arabic_anchors"][2]
assert "ثم يجوز أن يسمى ذلك النهر أو الحوض كوثرا" in d["source_witness"]["arabic_anchors"][3]
roles=d["bounded_finding"]["voice_sequence"]
assert [x.get("speaker_or_authority") or x.get("companion_narrator") or x.get("quoted_speaker") or x.get("voice") for x in roles]==["Ata","Anas","the Prophet","Qurtubi's commentary"]
assert d["bounded_finding"]["route_boundary"].startswith("The excerpt names a compiler")
assert d["bounded_finding"]["authentication_boundary"].startswith("This review records only")
assert d["review_status"]["claim_hold"]=="active"
assert d["review_status"]["independent_review"]=="pending"
assert d["review_status"]["scholarly_approval"]=="pending"
assert d["review_status"]["published"] is False
assert d["review_status"]["ui_validated"] is False
assert d["review_status"]["live_write"] is False
print("PASS: Qurtubi 108-Q03 voice sequence preserved; staged/held; no production writes.")
