#!/usr/bin/env python3
"""Validate the bounded J01 river/pool fidelity checkpoint."""
import copy, json, sys
from pathlib import Path
def validate(d):
    assert d["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1"
    assert d["checkpoint_id"] == "S108-J01-2026-12-02"
    assert d["surah"] == 108 and d["scholar_key"] == "jalalayn"
    assert d["chapter_baseline"]["source_level_claims"] == 74
    assert d["chapter_baseline"]["active_holds"] == 48
    assert d["chapter_baseline"]["holds_cleared_by_this_checkpoint"] == 0
    s = d["scholar_baseline"]
    assert (s["claim_count"], s["active_holds"], s["resolved_holds"], s["waived_holds"]) == (5, 8, 0, 0)
    assert s["incomplete_claims"] == 5 and s["publication_ready_claims"] == 0
    c = d["claim"]
    assert c["id"] == "108-J01" and c["verse"] == 1
    assert c["voice"]["originating_voice_type"] == "exegete_own_view"
    assert c["voice"]["transmission_route_action"] == "none"
    assert c["arabic_anchor"] == "هو نهر في الجنة هو حوضه ترد عليه أمته"
    live = c["paired_live_english_entry"]
    assert (live["id"], live["sura"], live["verse"], live["scholar_key"], live["language"]) == (23671,108,1,"jalalayn","en")
    assert live["source_url"] == "864"
    assert live["source_url_interpretation"] == "numeric legacy identifier in stored row; not treated as a navigable URL"
    assert live["md5"] == "9e979577977673cbd978c01aeacc83ef"
    assert live["sha256"] == "cbcef7915018869e68c64deb57a9ebb6fd18e1d2b417437b0e4a0ea1463823e0"
    assert len(c["source_anchors"]) == 2
    assert c["source_anchors"][0]["url"] == "https://quran.com/ar/al-kawthar/1/tafsirs/ar-tafsir-jalalayn"
    assert c["source_anchors"][1]["locator"] == "PDF viewer p.782; printed p.764; [108:1]"
    assert "J02" in c["source_comparison"]["distinction_preserved"]
    assert c["status"] == "source_pair_checked_staged_not_published"
    assert c["independent_review"] == "pending"
    a = d["actions"]
    assert a["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
    assert a["pr_470"]["state"] == "open" and a["pr_470"]["draft"] is True and a["pr_470"]["merged"] is False
    assert a["pr_470"]["mergeable"] is True
    assert a["database_write_count"] == 0 and a["sql_executed"] is False and a["deployment_performed"] is False
    assert a["live_inventory"] == {"tafsir_entries_total":54992,"tafsir_entries_sura_108":27,"tafsir_accuracy_analysis_total":331,"tafsir_accuracy_analysis_sura_108":0}
    assert d["review_gates"]["independent_scholarly_review"] == "pending"
    assert d["review_gates"]["human_approval"] == "pending"
    assert d["review_gates"]["public_ui_validation"] == "pending"
    assert len(d["unresolved_holds"]) == 5
    assert "J02" in d["next_bounded_target"]
def mutations(d):
    cases=[]
    def setv(path,value):
        x=copy.deepcopy(d);cur=x
        for k in path[:-1]: cur=cur[k]
        cur[path[-1]]=value;cases.append(x)
    setv(["chapter_baseline","source_level_claims"],73)
    setv(["chapter_baseline","active_holds"],47)
    setv(["chapter_baseline","holds_cleared_by_this_checkpoint"],1)
    setv(["scholar_baseline","resolved_holds"],1)
    setv(["scholar_baseline","publication_ready_claims"],1)
    setv(["claim","status"],"published")
    setv(["claim","independent_review"],"complete")
    setv(["claim","voice","transmission_route_action"],"create")
    setv(["actions","pr_470","merged"],True)
    setv(["actions","database_write_count"],1)
    setv(["actions","sql_executed"],True)
    setv(["actions","deployment_performed"],True)
    setv(["review_gates","human_approval"],"approved")
    setv(["review_gates","public_ui_validation"],"passed")
    setv(["claim","paired_live_english_entry","sha256"],"0"*64)
    setv(["claim","source_anchors"],[])
    return cases
def main():
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path("data/tafsir/staging/jalalayn-108-j01-river-pool-fidelity-2026-12-02.json")
    d=json.loads(p.read_text(encoding="utf-8"));validate(d);rejected=0
    for case in mutations(d):
        try: validate(case)
        except (AssertionError,KeyError): rejected+=1
    assert rejected==16
    print("PASS J01: paired Arabic/English river-pool scope, live row hashes, 74/48 and Jalalayn 5/8 holds preserved; 16 unsafe status/hash mutations rejected.")
if __name__=="__main__": main()
