#!/usr/bin/env python3
"""Validate the staged Qurtubi 108-Q04C source-voice and English-absence checkpoint."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-Q04C" and d["scope"]["verse"]==1
assert d["closure_baseline"]["claims"]==74 and d["closure_baseline"]["active_holds"]==48
assert d["closure_baseline"]["qurtubi_publication_ready"]==0 and d["closure_baseline"]["holds_cleared"]==0
assert d["live_read_only"]["write_performed"] is False
assert d["live_read_only"]["counts"]=={"tafsir_entries":{"total":54992,"surah_108":27},"tafsir_accuracy_analysis":{"total":331,"surah_108":0}}
rows={x["id"]:x for x in d["live_read_only"]["rows"]}
assert rows[13239]["sha256"]=="e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert rows[38030]["sha256"]=="60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert rows[13239]["source_url"]==rows[38030]["source_url"]=="671"
assert d["source_witness"]["arabic_anchor"]=="الخامس : الإسلام ; حكاه المغيرة"
assert d["source_witness"]["adjacent_contrast_anchor"].endswith("قاله الحسين بن الفضل")
assert rows[38030]["contains_Islam"] is False and rows[38030]["contains_The_Fifth"] is False
assert "not evidence that the Arabic source omitted" in d["finding"]["paired_translation_boundary"]
assert "Do not construct an isnad" in d["finding"]["route_boundary"]
assert d["review_status"]["claim_hold"]=="active"
assert d["review_status"]["independent_review"]=="pending" and d["review_status"]["scholarly_approval"]=="pending"
assert d["review_status"]["published"] is False and d["review_status"]["ui_validation"] is False
assert d["review_status"]["live_write"] is False and d["review_status"]["chapter_complete"] is False
print("PASS: Qurtubi 108-Q04C reporting verb and English absence preserved; held/staged; no live writes.")
