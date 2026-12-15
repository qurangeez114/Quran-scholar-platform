import json, pathlib, sys
d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-saadi-108-s04-prayer-clause-variant-boundary-v1"
assert d["claim"]["id"] == "108-S04" and d["claim"]["verse"] == "108:2"
assert d["preflight"]["baseline_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["publication_ready_rows"] == 0
assert len(d["live_read_only"]["rows"]) == 2
ar, en = d["live_read_only"]["rows"]
assert (ar["id"], ar["language"], ar["source_url"]) == (36287, "ar", "1376")
assert (en["id"], en["language"], en["source_url"]) == (48104, "en", "1376")
assert ar["reading"] == "وتنقلها في أنواع العبودية"
assert en["reading"] == "and moves them through types of servitude"
assert d["sources"][0]["reading"] != d["sources"][1]["reading"]
assert d["sources"][2]["kind"].startswith("Secondary commentary")
assert d["lifecycle"]["independent_scholarly_review"] == "pending"
assert d["lifecycle"]["publication"] == "not published"
assert d["lifecycle"]["holds_cleared"] == 0
assert d["live_read_only"]["writes"] == 0
print("PASS: S04 source-form comparison, provenance boundary, and held lifecycle")
