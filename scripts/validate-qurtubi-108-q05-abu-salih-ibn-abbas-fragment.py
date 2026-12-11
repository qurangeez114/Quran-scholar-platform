#!/usr/bin/env python3
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["subclaim_id"]=="108-Q05-Abu-Salih-from-Ibn-Abbas-attribution-fragment"
assert d["repository_state"]["main_sha"]=="b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48 and d["preflight"]["holds_cleared"]==0
assert d["live_read_only"]["counts"]=={"tafsir_entries":{"total":54992,"surah_108":27},"tafsir_accuracy_analysis":{"total":331,"surah_108":0}}
rows={r["id"]:r for r in d["live_read_only"]["rows"]}
assert rows[13240]["sha256"]=="0c5c2323d19824e53fcf8821838df214033284a8ea65d94a3ff5e1aecea45857"
assert rows[38031]["sha256"]=="a96d7aed0bccc235c2ab86c0eed60651d677ce70d41b89b26f196dbaeda59894"
assert rows[13240]["anchors_1based"]["route_fragment"]==1674
assert rows[38031]["anchors_1based"]["route_fragment"]==2966
assert d["finding"]["chain_boundary"].startswith("The local text names Abu Salih and Ibn Abbas only")
assert d["status"]["claim_hold"]=="active" and d["status"]["publication"]=="not_published"
assert d["status"]["live_write"] is False and d["status"]["chapter_complete"] is False
print("PASS: explicit partial-route boundary; no live write.")
