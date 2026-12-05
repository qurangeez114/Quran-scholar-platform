import json, pathlib, sys
d=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"]=="quranhikma-tabari-108-t01-generic-attribution-boundary-v1"
assert d["claim"]["id"]=="108-T01" and d["claim"]["verse"]=="108:1"
assert d["preflight"]["baseline_source_claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["publication_ready_rows"]==0
assert d["preflight"]["main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert d["live_read_only"]["mode"]=="SELECT-only" and d["live_read_only"]["writes"]==0
r=d["live_read_only"]["row"]
assert r["id"]==5261 and r["source_url"]=="310" and r["language"]=="ar"
assert r["md5"]=="c7008e66655d6b5138a26da25e2744d3"
assert "فقال بعضهم:" in d["live_read_only"]["exact_live_snippet"]
assert "عن ابن عمر" in d["live_read_only"]["exact_live_snippet"]
assert d["assessment"]["attribution_boundary"].find("generic report framing")>=0
assert d["assessment"]["route_limit"].find("do not authenticate")>=0
assert d["lifecycle"]["independent_scholarly_review"]=="pending"
assert d["lifecycle"]["published"] is False and d["lifecycle"]["deployed"] is False
assert d["lifecycle"]["holds_cleared"]==0 and d["lifecycle"]["surah108_complete"] is False
assert d["live_read_only"]["english_witness"].startswith("absent")
print("PASS: T01 generic attribution boundary, live row, and held lifecycle")
