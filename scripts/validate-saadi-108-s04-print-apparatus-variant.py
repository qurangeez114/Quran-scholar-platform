import json, pathlib, sys

d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-saadi-108-s04-print-apparatus-variant-v1"
assert d["preflight"]["baseline_claims"] == 74
assert d["preflight"]["active_holds"] == 48
assert d["preflight"]["publication_ready_rows"] == 0
assert [r["id"] for r in d["live_read_only"]["rows"]] == [36287, 48104]
ar, en = d["live_read_only"]["rows"]
assert (ar["language"], ar["source_url"], ar["md5"]) == ("ar", "1376", "82dfdf1f36f96975777e996b6b0417b8")
assert (en["language"], en["source_url"], en["md5"]) == ("en", "1376", "df76dabb80dba94c8a1aac60a34c9152")
assert ar["reading"] == "وتنقلها في أنواع العبودية"
assert "moves them through types of servitude" in en["reading"]
assert d["sources"][2]["apparatus"] == "(4) في (ب): «وتنقلها»."
assert "وتنتقله" in d["sources"][2]["main_text_reading"]
assert d["assessment"]["action"].startswith("Preserve both live rows")
assert d["lifecycle"]["independent_scholarly_review"] == "pending"
assert d["lifecycle"]["publication"] == "not published"
assert d["lifecycle"]["holds_cleared"] == 0
assert d["lifecycle"]["ui_validation"] == "not performed"
assert d["live_read_only"]["writes"] == 0
print("PASS: S04 print-apparatus variant is recorded; live rows and held review state are preserved.")
