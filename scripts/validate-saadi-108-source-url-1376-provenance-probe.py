import json, pathlib, sys

d=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["preflight"]["claims"] == 74
assert d["preflight"]["active_holds"] == 48
assert d["preflight"]["resolved_holds"] == 0
assert d["repository_search"]["reported_result_count"] == 6
assert len(d["repository_search"]["matching_paths"]) == 6
assert "do not provide a URL/provider/edition mapping" in d["repository_search"]["finding"]
assert "negative search result is not evidence" in d["assessment"]["limitation"]
ar,en=d["live_read_only"]["rows"]
assert (ar["id"],ar["source_url"],ar["md5"]) == (36287,"1376","82dfdf1f36f96975777e996b6b0417b8")
assert (en["id"],en["source_url"],en["md5"]) == (48104,"1376","df76dabb80dba94c8a1aac60a34c9152")
assert d["live_read_only"]["writes"] == 0
assert d["lifecycle"]["publication"] == "not published"
assert d["lifecycle"]["holds_cleared"] == 0
print("PASS: bounded provenance search, live fingerprints, and lifecycle hold")
