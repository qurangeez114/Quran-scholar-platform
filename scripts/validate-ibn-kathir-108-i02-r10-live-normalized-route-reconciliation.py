#!/usr/bin/env python3
"""Guard the live-row correction and keep source lineage distinct from text alignment."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-live-normalized-route-reconciliation-2026-12-12"
assert d["target"]["claim_id"]=="108-I02" and d["target"]["route_id"]=="108-I02-R10"
assert d["preflight"]["matrix"]["claims"]==74 and d["preflight"]["matrix"]["active_holds"]==48
assert d["preflight"]["closure_readiness"]["ibn_kathir_active_holds"]==8
assert d["preflight"]["closure_readiness"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["pr470"]["state"]=="merged"
assert d["preflight"]["pr470"]["live_qurtubi_correction_applied"] is False
assert d["prior_checkpoint_correction"]["checkpoint_id_superseded_interpretation"]=="ibn-kathir-108-i02-r10-islamweb-wakfeya-p500-structure-comparison-2026-12-12"
assert "not evidence that the route is absent" in d["prior_checkpoint_correction"]["correction"]
assert len(d["source_anchors"])==5
assert "content_norm" in d["source_anchors"][0]["locator"]
assert "electronic p.500" in d["source_anchors"][1]["locator"]
assert "printed folio 500" in d["source_anchors"][2]["locator"]
assert "1420/1999" in d["source_anchors"][3]["locator"]
assert "1422/2002" in d["source_anchors"][4]["locator"]
assert "contains the R10 route sequence" in d["finding"]["confirmed"]
assert "does not establish which edition" in d["finding"]["scope"]
assert len(d["finding"]["not_established"])==4
assert d["action"]["holds_cleared"]==0 and d["action"]["live_writes"]==0
assert d["live_readback"]["access"]=="SELECT only"
assert d["live_readback"]["row"]["id"]==48457
assert d["live_readback"]["row"]["source_url"] is None
assert d["live_readback"]["row"]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert "عن سفيان، واسرائيل" in d["live_readback"]["normalized_excerpt"]
assert "وقال اسرائيل" in d["live_readback"]["normalized_excerpt"]
assert "وحدثنا ابن حميد" in d["live_readback"]["normalized_excerpt"]
assert d["live_readback"]["accuracy_analysis_rows_sura108"]==0
assert d["live_readback"]["writes"]==0
assert d["reviewer"]["independent_scholarly_review"]=="pending"
assert d["reviewer"]["human_approval"]=="pending"
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_database_written"] is False and d["status"]["holds_cleared"]==0
assert d["unresolved"]["active_holds"]==48
assert d["unresolved"]["ibn_kathir_active_holds"]==8
assert d["unresolved"]["ibn_kathir_resolved_holds"]==0
assert "directly linked edition record" in d["next_bounded_step"]
print("PASS: normalized live row contains R10 boundary; edition lineage/authenticity unresolved; holds and live data preserved.")
