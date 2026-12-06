import json, pathlib, sys

d=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["resolved_holds"]==0 and d["preflight"]["publication_ready_rows"]==0
assert d["inspected_database_records"]["tables"]["public.books"]["editor"] is None
assert d["inspected_database_records"]["tables"]["public.books"]["publisher"] is None
assert d["inspected_database_records"]["tables"]["public.sources"]["url"] is None
assert d["inspected_database_records"]["tables"]["public.qh_external_sources"]["rows_returned"]==0
assert d["inspected_database_records"]["tables"]["public.source_references"]["rows_returned"]==0
assert d["historical_workflow_audit"]["run_id"]==38292202096
assert "no URL/provider/edition crosswalk" in d["historical_workflow_audit"]["conclusion"]
assert d["repository_review"]["original_importer_or_edition_crosswalk_found"] is False
ar,en=d["live_read_only"]["rows"]
assert (ar["id"],ar["source_url"],ar["md5"])==(36287,"1376","82dfdf1f36f96975777e996b6b0417b8")
assert (en["id"],en["source_url"],en["md5"])==(48104,"1376","df76dabb80dba94c8a1aac60a34c9152")
assert d["live_read_only"]["table_counts"]["tafsir_entries_total"]==54992
assert d["live_read_only"]["table_counts"]["tafsir_accuracy_analysis_s108"]==0
assert d["lifecycle"]["holds_cleared"]==0 and d["lifecycle"]["publication"]=="not published"
assert d["inspected_database_records"]["writes"]==0
print("PASS: bounded database/audit source mapping probe and preserved live lifecycle")
