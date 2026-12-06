import json, pathlib, sys, urllib.parse

d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["preflight"]["blocker_matrix"]["claims"] == 74
assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
assert d["preflight"]["blocker_matrix"]["publication_ready_rows"] == 0
assert d["preflight"]["closure_readiness"]["incomplete_scholars"] == 6
risala, jawzi, catalog = d["sources"]
assert risala["edition"]["date"] == "1420 AH / 2000 CE"
assert "وتنقلها" in risala["reading"]
assert "وتنتقله" in jawzi["main_text_reading"]
assert "في (ب)" in jawzi["apparatus"]
assert jawzi["url"].endswith(".pdf#page=513")
assert urllib.parse.unquote(jawzi["url"].split("/")[-1].split("#")[0]).endswith("ط-ابن-الجوزي.pdf")
assert "not established as the exact PDF edition" in catalog["kind"]
ar, en = d["live_read_only"]["rows"]
assert (ar["id"], ar["source_url"], ar["md5"]) == (36287, "1376", "82dfdf1f36f96975777e996b6b0417b8")
assert (en["id"], en["source_url"], en["md5"]) == (48104, "1376", "df76dabb80dba94c8a1aac60a34c9152")
assert d["lifecycle"]["holds_cleared"] == 0
assert d["lifecycle"]["publication"] == "not published"
assert d["live_read_only"]["writes"] == 0
print("PASS: edition comparison, source boundaries, live fingerprints and held status")
