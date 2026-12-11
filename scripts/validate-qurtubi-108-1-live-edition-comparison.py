#!/usr/bin/env python3
import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48 and d["preflight"]["holds_cleared"]==0
assert d["status"]["claim_hold"]=="active" and d["status"]["live_change"] is False
assert d["live_read_only"]["rows"][0]["sha256"]=="e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert d["live_read_only"]["rows"][1]["sha256"]=="60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert d["live_read_only"]["rows"][0]["positions_1based"]["opening_muqatil"]==34
assert d["live_read_only"]["rows"][1]["positions_1based"]["opening_mujahid"]==57
assert "separate Medinan-opinion clause absent from the stored Arabic" in d["finding"]["edition_boundary"]
assert d["status"]["publication"]=="not_published" and d["status"]["chapter_complete"] is False
print("PASS: exact Qurtubi opening mismatch and separate-edition clause held; no live write.")
