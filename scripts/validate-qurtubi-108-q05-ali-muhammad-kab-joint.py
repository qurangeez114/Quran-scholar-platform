#!/usr/bin/env python3
"""Read-only checkpoint assertions for a Qurtubi Q05 joint attribution."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["subclaim_id"]=="108-Q05-Ali-Muhammad-Kab-joint-hand-position"
assert d["repository_state"]["main_sha"]=="b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["preflight"]["baseline_claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["holds_cleared"]==0
assert d["live_read_only"]["counts"]=={"tafsir_entries":{"total":54992,"surah_108":27},"tafsir_accuracy_analysis":{"total":331,"surah_108":0}}
rows={r["id"]:r for r in d["live_read_only"]["rows"]}
assert rows[13240]["sha256"]=="0c5c2323d19824e53fcf8821838df214033284a8ea65d94a3ff5e1aecea45857"
assert rows[38031]["sha256"]=="a96d7aed0bccc235c2ab86c0eed60651d677ce70d41b89b26f196dbaeda59894"
assert rows[13240]["anchor_positions_1based"]=={"joint_names":1032,"interpretation_gloss":1073}
assert rows[38031]["anchor_positions_1based"]=={"joint_names":1852,"interpretation_gloss":1916}
assert d["finding"]["chain_boundary"].startswith("No isnad")
assert d["status_ledger"]["claim_hold"]=="active"
assert d["status_ledger"]["independent_review"]=="pending"
assert d["status_ledger"]["scholarly_approval"]=="pending"
assert d["status_ledger"]["publication_status"]=="not_published"
assert d["status_ledger"]["live_write"] is False
print("PASS: joint Ali/Muhammad ibn Ka'b attribution; no live write.")
