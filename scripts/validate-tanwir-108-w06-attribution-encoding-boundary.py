#!/usr/bin/env python3
"""Validate the bounded Tanwir W06 source and attribution checkpoint."""
import copy,json,sys
from pathlib import Path
def validate(d):
    assert d["schema_version"]=="quranhikma-tafsir-source-fidelity-checkpoint-v1"
    assert d["checkpoint_id"]=="S108-W06-2026-12-02" and d["surah"]==108
    assert d["scholar_key"]=="tanwir_disputed_attribution"
    assert d["chapter_baseline"]["source_level_claims"]==74
    assert d["chapter_baseline"]["active_holds"]==48
    assert d["chapter_baseline"]["holds_cleared_by_this_checkpoint"]==0
    s=d["scholar_baseline"]
    assert (s["claim_count"],s["active_holds"],s["resolved_holds"],s["waived_holds"],s["incomplete_claims"],s["publication_ready_claims"])==(7,8,0,0,7,0)
    w=d["work_identity"]
    assert w["traditional_attribution"]=="Ibn Abbas" and w["attribution_status"]=="disputed"
    c=d["claim"]
    assert c["id"]=="108-W06" and c["verse"]==3
    assert c["voice"]["position"]=="reported_only"
    assert c["voice"]["transmission_route_action"]=="none"
    assert c["voice"]["claim_specific_chain"]=="not stated in this W06 clause"
    live=c["live_english_entry"]
    assert (live["id"],live["sura"],live["verse"],live["scholar_key"],live["language"])==(29982,108,3,"ibn_abbas","en")
    assert live["source_url"]=="68"
    assert live["md5"]=="8b649c9f739059ea6ef498d0549435df"
    assert live["sha256"]=="6122617e7838708a2b33368485668b9f3ec7e6aca695fb552c62196978f59e42"
    assert len(c["source_witnesses"])==2
    assert c["source_witnesses"][0]["locator"]=="108:3 commentary block, page line 11"
    assert c["source_witnesses"][1]["locator"]=="About the book, lines 41-45"
    assert "not a chain stated for W06" in c["source_witnesses"][1]["finding"]
    assert c["encoding_boundary"]["exact_missing_character"]=="unknown_not_reconstructed"
    assert c["encoding_boundary"]["repair_authorized"] is False
    assert c["status"]=="source_checked_staged_not_published"
    assert d["review_state"]["independent_scholarly_review"]=="pending"
    assert d["review_state"]["human_approval"]=="pending"
    assert d["review_state"]["publication"]=="not_performed"
    assert d["review_state"]["ui_validation"]=="pending"
    assert d["actions"]["main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02"
    assert d["actions"]["pr470"]["open"] is True and d["actions"]["pr470"]["merged"] is False
    assert d["actions"]["pr470"]["qurtubi_correction_applied"] is False
    assert d["actions"]["pr470"]["source_url_671_is_legacy_identifier"] is True
    assert d["actions"]["pr470"]["quranpedia_medinan_clause_imported"] is False
    assert d["actions"]["database_write_count"]==0
    assert d["actions"]["sql_executed"] is False and d["actions"]["deployment_performed"] is False
    assert d["actions"]["live_inventory"]=={"tafsir_entries_total":54992,"tafsir_entries_sura_108":27,"tafsir_accuracy_total":331,"tafsir_accuracy_sura_108":0}
    assert len(d["unresolved_holds"])==4
def mutations(d):
    cases=[]
    def put(path,value):
        x=copy.deepcopy(d);cur=x
        for k in path[:-1]:cur=cur[k]
        cur[path[-1]]=value;cases.append(x)
    put(["chapter_baseline","source_level_claims"],73)
    put(["chapter_baseline","active_holds"],47)
    put(["chapter_baseline","holds_cleared_by_this_checkpoint"],1)
    put(["scholar_baseline","resolved_holds"],1)
    put(["scholar_baseline","publication_ready_claims"],1)
    put(["work_identity","attribution_status"],"authenticated")
    put(["claim","voice","position"],"exegete_own_view")
    put(["claim","voice","transmission_route_action"],"create")
    put(["claim","voice","claim_specific_chain"],"attested direct chain")
    put(["claim","live_english_entry","sha256"],"0"*64)
    put(["claim","live_english_entry","source_url"],"https://invalid.example")
    put(["claim","encoding_boundary","exact_missing_character"],"quotation mark")
    put(["claim","encoding_boundary","repair_authorized"],True)
    put(["review_state","independent_scholarly_review"],"complete")
    put(["review_state","human_approval"],"approved")
    put(["review_state","publication"],"published")
    put(["actions","database_write_count"],1)
    put(["actions","pr470","qurtubi_correction_applied"],True)
    return cases
def main():
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path("data/tafsir/staging/tanwir-108-w06-attribution-encoding-boundary-2026-12-02.json")
    d=json.loads(p.read_text(encoding="utf-8"));validate(d);rejected=0
    for x in mutations(d):
        try:validate(x)
        except (AssertionError,KeyError):rejected+=1
    assert rejected==18
    print("PASS W06: lexical span, page-level attribution caveat, row hashes, disputed Ibn Abbas attribution and 74/48 holds preserved; 18 unsafe mutations rejected.")
if __name__=="__main__":main()
