#!/usr/bin/env python3
"""Read-only validator for the Qurtubi 108-Q05 Anas report checkpoint."""
import json, sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-Q05"
assert d["scope"]["subclaim_id"]=="108-Q05-Anas-prayer-order-report"
assert d["repository_state"]["main_sha"]=="b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["repository_state"]["q05_specific_open_pr_found"] is False
assert d["preflight"]["baseline_claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["qurtubi_claim_count"]==23 and d["preflight"]["qurtubi_publication_ready_rows"]==0
assert d["preflight"]["holds_cleared"]==0
assert d["live_read_only"]["counts"]=={"tafsir_entries":{"total":54992,"surah_108":27},"tafsir_accuracy_analysis":{"total":331,"surah_108":0}}
rows={x["id"]:x for x in d["live_read_only"]["rows"]}
assert rows[13240]["sha256"]=="0c5c2323d19824e53fcf8821838df214033284a8ea65d94a3ff5e1aecea45857"
assert rows[38031]["sha256"]=="a96d7aed0bccc235c2ab86c0eed60651d677ce70d41b89b26f196dbaeda59894"
assert rows[13240]["anchor_positions_1based"]=={"anis_marker":201,"prayer_order":260}
assert rows[38031]["anchor_positions_1based"]=={"english_attribution":452,"english_order":550}
assert rows[13240]["source_url"]==rows[38031]["source_url"]=="671"
assert "attributes in Qurtubi's text to Anas" in d["finding"]["voice_boundary"]
assert "supplies no isnad" in d["finding"]["route_boundary"]
assert "explicitly begins this sentence with 'Anas said'" in d["finding"]["translation_alignment"]
assert d["status_ledger"]["claim_hold"]=="active"
assert d["status_ledger"]["independent_review"]=="pending"
assert d["status_ledger"]["scholarly_approval"]=="pending"
assert d["status_ledger"]["publication_status"]=="not_published"
assert d["status_ledger"]["live_write"] is False and d["status_ledger"]["chapter_complete"] is False
assert d["live_read_only"]["database_write_performed"] is False
print("PASS: Q05 Anas report attribution/order and bilingual alignment; held, no live write.")
