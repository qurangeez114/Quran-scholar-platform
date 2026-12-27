#!/usr/bin/env python3
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["subclaim_id"]=="108-Q05-al-Farra-Kalbi-Abu-al-Ahwas-said-same-reference"
assert d["repository_state"]["main_sha"]=="b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48 and d["preflight"]["holds_cleared"]==0
assert d["live_read_only"]["counts"]=={"tafsir_entries":{"total":54992,"surah_108":27},"tafsir_accuracy_analysis":{"total":331,"surah_108":0}}
r={x["id"]:x for x in d["live_read_only"]["rows"]}
assert r[13240]["sha256"]=="0c5c2323d19824e53fcf8821838df214033284a8ea65d94a3ff5e1aecea45857"
assert r[38031]["sha256"]=="a96d7aed0bccc235c2ab86c0eed60651d677ce70d41b89b26f196dbaeda59894"
assert r[13240]["anchor_positions_1based"]["al_farra_al_kalbi_abu_al_ahwas_group"]==1733
assert r[38031]["anchor_positions_1based"]["said_same"]==3089
assert "not an isnad extension" in d["finding"]["route_boundary"]
assert d["status"]["claim_hold"]=="active" and d["status"]["live_write"] is False
assert d["status"]["publication"]=="not_published" and d["status"]["chapter_complete"] is False
print("PASS: agreement attribution kept distinct from preceding route; no live write.")
