import json, pathlib, sys
p = pathlib.Path(sys.argv[1])
d = json.loads(p.read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-saadi-108-s02-river-basin-fidelity-v1"
assert d["claim"]["id"] == "108-S02" and d["claim"]["verse"] == "108:1"
assert d["preflight"]["baseline_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["publication_ready_rows"] == 0
assert len(d["live_read_only"]["rows"]) == 2
ar, en = d["live_read_only"]["rows"]
assert ar["id"] == 36286 and en["id"] == 48103
assert ar["language"] == "ar" and en["language"] == "en"
assert ar["source_url"] == en["source_url"] == "1376"
assert "من النهر الذي يقال له { الكوثر } ومن الحوض" in ar["anchor"]
assert "river which is called" in en["anchor"] and "Basin" in en["anchor"]
assert d["lifecycle"]["independent_scholarly_review"] == "pending"
assert d["lifecycle"]["publication"] == "not published"
assert d["lifecycle"]["ui_validation"] == "not performed"
assert d["lifecycle"]["holds_cleared"] == 0
assert d["live_read_only"]["writes"] == 0
print("PASS: S02 source-boundary checkpoint, paired-witness hashes, and held lifecycle")
