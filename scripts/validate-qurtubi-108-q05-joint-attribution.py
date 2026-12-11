#!/usr/bin/env python3
"""Read-only validator for Qurtubi 108-Q05 joint attribution checkpoint."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["subclaim_id"]=="108-Q05-Qatada-Ata-Ikrimah-joint-attribution"
assert d["repository_state"]["main_sha"]=="b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["repository_state"]["q05_joint_attribution_pr_found"] is False
assert d["preflight"]["baseline_claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["qurtubi_claim_count"]==23 and d["preflight"]["qurtubi_publication_ready_rows"]==0
assert d["preflight"]["holds_cleared"]==0
assert d["live_read_only"]["counts"]=={"tafsir_entries":{"total":54992,"surah_108":27},"tafsir_accuracy_analysis":{"total":331,"surah_108":0}}
rows={r["id"]:r for r in d["live_read_only"]["rows"]}
assert rows[13240]["sha256"]=="0c5c2323d19824e53fcf8821838df214033284a8ea65d94a3ff5e1aecea45857"
assert rows[38031]["sha256"]=="a96d7aed0bccc235c2ab86c0eed60651d677ce70d41b89b26f196dbaeda59894"
assert rows[13240]["anchor_positions_1based"]=={"joint_attribution":129,"prayer_gloss":164,"offering_gloss":188}
assert rows[38031]["anchor_positions_1based"]["english_joint_attribution"]==300
assert rows[13240]["source_url"]==rows[38031]["source_url"]=="671"
assert d["source_anchors"]["group_marker"]=="وقال قتادة وعطاء وعكرمة"
assert d["source_anchors"]["next_voice_marker"]=="وقال أنس"
assert "Preserve the group" in d["finding"]["attribution_boundary"]
assert "same grouped unit" in d["finding"]["sequence_boundary"]
assert "supplies an isnad" in d["finding"]["route_boundary"]
assert "not an independent Arabic source" in d["finding"]["translation_boundary"]
assert d["status_ledger"]["claim_hold"]=="active"
assert d["status_ledger"]["independent_review"]=="pending"
assert d["status_ledger"]["scholarly_approval"]=="pending"
assert d["status_ledger"]["publication_status"]=="not_published"
assert d["status_ledger"]["live_write"] is False and d["status_ledger"]["chapter_complete"] is False
assert d["live_read_only"]["database_write_performed"] is False
print("PASS: Q05 joint attribution and translation boundary; held; no live write.")
