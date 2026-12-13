# Run: python3 f4_recount.py [--boot]   (field dir at ../../.., engine at ../../../../../bounds; or set FIELD_DIR, LISTLP_DIR). 2026-12-13 printed: "graph F4: no_design_effect 25 lists, no_liars 24 lists"; "no DE: counts alone 11 (10 datasets), joint via validation only 9 (10 entries), placebo split only 2, not significant 2"; "no liars: singled out 0; DE test or ceiling check only 9; validation, liars-or-DE joint 11 (10 datasets); validation over-report (liars cannot explain) 1; not significant 3"; --boot: KCG97_1 eps_min 0.0169 boot q05 0.0023 share zero 0.03, RIS16 eps_min 0.0306 q05 0.0148 share zero 0.00 (B=200).
"""Recount the field graph's two top F4 leads by what each diagnostic can implicate (round-2 VAL5 / F5-1 argument).

Step 1 reproduces build.py's F4 count from the records' `diagnostics` fields and profile.json's `tests` mapping.
Step 2 applies the reading below, list by list:
  - LT.design_effect_test rejects no design effect ALONE: under any trait-agnostic design-effect model a liar is
    observationally a truthful non-holder and a false confessor a truthful holder, so liars and false confessions
    cannot create or remove a negative Blair-Imai type share (VAL1, F5-1). A difference in means outside [0, 1] is
    the same test on means. Caveat: arm-differential nonstrategic error also produces it (refute-error A3).
  - LT.ceiling_floor_check rejects nothing: it measures exposure to ceiling/floor liars.
  - LT.validation rejects the conjunction {no design effect, no liars, no false confessions} (plus sampling when the
    truth is a population aggregate, plus the direct question's own truthfulness when the 'truth' is a direct answer).
    An over-report (list above truth) cannot be explained by liars; an under-report can be explained by liars OR a
    downward design effect, so it never singles out liars.
  - LT.placebo_split rejects {no design effect among admitters, admitters answer the list truthfully} jointly.
The reading column is our judgement from each record's printed numbers; significance is as printed in the record or
the paper (95% level), except KCG97_1 and RIS16, which --boot re-checks with a multinomial bootstrap of eps_min.
"""
import json, glob, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
FIELD = os.environ.get("FIELD_DIR", os.path.join(HERE, "..", "..", ".."))

# key: (dataset id, reading for no design effect, reading for no liars, note)
#   DE readings:  alone | joint_validation | joint_placebo | not_significant
#   liar readings: de_test_only | joint_under | over_report | not_significant | (absent: not in the liar lead)
READ = {
 "le-W1935171624 L1": ("MS2011", "alone", "joint_under", "Mississippi 2011 (=RIS16): BI refuted, eps_min 0.031; list NO share 0.438 vs truth 0.653: liars alone infeasible, DE-only eps 0.059"),
 "le-W2773298992 L1": ("MS2011", "joint_validation", "joint_under", "same Mississippi survey as le-W1935171624 L1 (precinct predictions vs truth)"),
 "le-W2020103480 L2": ("ACCG_A2", "joint_placebo", None, "Placebo Test I among admitters p=0.021: DE among admitters or admitters omit the item"),
 "le-W2020103480 L5": ("ACCG_A5", "joint_placebo", None, "Placebo Test I p=0.034"),
 "le-W2092564267 L1": ("NRPS1991", "alone", "de_test_only", "KCG97_1: pi_01 = -1.7% (SE 0.8); Tsai GMS p=0.022"),
 "le-W2954474928 L1": ("NRPS1991", "alone", "de_test_only", "same 1991 NRPS list as le-W2092564267 L1 (Tsai kict replication)"),
 "le-W2294293221 L1": ("AUT08_turn", "alone", "not_significant", "DE test rejected as reported (means only); validation gap z=-0.74 not significant"),
 "le-W2294293221 L2": ("AUT13_turn", "joint_validation", "joint_under", "vs official population: sample turnout (direct 0.928) far above 0.749, so sampling is confounded"),
 "le-W2294293221 L3": ("AUT13_FPOe", "joint_validation", "joint_under", "under-report 0.133 (z=-2.9); liars alone need 65% of FPOe voters"),
 "le-W2913316735 L1": ("RAJ17", "alone", "joint_under", "BI rejected (DiM B -1.4%); vs direct-question lower bound 3.5% liars alone need >100% of holders"),
 "le-W2946312248 L4": ("LBI13_Taliban", None, "de_test_only", "ceiling/floor check 'rejected' as an exposure reading; it tests nothing"),
 "le-W3014448506 L1": ("GH2018_abort", "not_significant", "not_significant", "double-list estimates 14 vs 57 per 1000, CIs overlap and reach 0; informal"),
 "le-W3014448506 L2": ("GH2018_koose", "joint_validation", "joint_under", "practice item 29% vs direct 43%, CIs do not overlap; direct answer is not a known truth"),
 "le-W3156234285 L1": ("KV_NZ", "joint_validation", "joint_under", "partition validation: list false negatives 0.393 [0.06, 0.726] (liars or DE among nonvoters, assuming KV's no DE), false positives 0.075 [0.023, 0.128]; aggregate: over-report vs sample truth, under-report vs population truth"),
 "le-W3156234285 L2": ("KV_LON", "joint_validation", "joint_under", "partition: false negatives 0.429 [0.204, 0.652], false positives 0.079 [0.002, 0.157]; aggregate prevalence gap vs sample truth not significant (round 2: eps 0.003, boot q05 0)"),
 "le-W3215582806 L2": ("CH19_organ", "joint_validation", "over_report", "zero-prevalence item at 9.6%: over-report, liars cannot explain it; FC or upward DE"),
 "le-W4327605330 L5": ("RU15_Castro", "not_significant", "not_significant", "placebo figure list vs direct: -9 (-19, 2)"),
 "le-W4327605330 L13": ("RU21_Castro", "joint_validation", "joint_under", "placebo figure list vs direct: -22 (-32, -12); direct answer is not a known truth"),
 "le-W4327605330 L14": ("RU21_Brezhnev", "joint_validation", "joint_under", "-22 (-31, -13)"),
 "le-W4327605330 L15": ("RU21_Grudinin", "joint_validation", "joint_under", "-12 (-20, -4)"),
 "le-W4414058531 L1": ("NO21_list1", "alone", "de_test_only", "DiM -0.078 (SE 0.0097): negative, z about -8"),
 "le-W4414058531 L2": ("NO21_list2", "alone", "de_test_only", "DiM -0.039 (SE 0.0088), z about -4.4"),
 "le-W4417478273 L1": ("EG_bribe", "alone", "de_test_only", "DiM 1.472 (SE 0.109) above the maximum 1, z about 4.3"),
 "le-W7216671835 L3": ("LK_WTP", "alone", "de_test_only", "as reported (Table 2.5)"),
 "le-W7223667245 L1": ("UA_bribe", "alone", "de_test_only", "as reported (negative treatment coefficient -0.093)"),
 "le-W7223705709 L1": ("ES_paysex", "alone", "de_test_only", "BI as reported; placebo split also rejected (DE or liars among admitters)"),
}


def graph_f4():
    prof = json.load(open(os.path.join(FIELD, "profile.json")))
    tests = {t["id"]: t["tests"] for t in prof["diagnostics"]}
    rej, diag = {}, {}
    for f in sorted(glob.glob(os.path.join(FIELD, "records", "*.json"))):
        r = json.load(open(f))
        for Ls in r.get("lists", []):
            k = f"{r['paper_id']} {Ls['id']}"
            for t, v in (Ls.get("diagnostics") or {}).items():
                if v == "rejected":
                    diag.setdefault(k, []).append(t)
                    for a in tests[t]:
                        rej.setdefault(a, set()).add(k)
    return rej, diag


def boot(B=200, seed=7):
    import numpy as np
    sys.path.insert(0, os.environ.get("LISTLP_DIR", os.path.join(HERE, "..", "..", "..", "..", "..", "bounds")))
    import listlp as L
    lists = {d["key"]: d for d in json.load(open(os.path.join(os.path.dirname(L.__file__), "data", "lists.json")))["lists"]}
    rng = np.random.default_rng(seed)
    for key in ("KCG97_1", "RIS16"):
        x = lists[key]; n0, n1 = np.array(x["n0"]), np.array(x["n1"])
        e0 = L.min_design_effect(L.ListData(x["J"], n0, n1, x["affirmative"]), [L.NoLiars(), L.NoFalseConfessions()])
        es = []
        for _ in range(B):
            m0 = rng.multinomial(n0.sum(), n0 / n0.sum()); m1 = rng.multinomial(n1.sum(), n1 / n1.sum())
            es.append(max(0.0, L.min_design_effect(L.ListData(x["J"], m0, m1, x["affirmative"]), [L.NoLiars(), L.NoFalseConfessions()])))
        es = np.array(es)
        print(f"{key}: eps_min {e0:.4f}  boot q05 {np.quantile(es, .05):.4f}  q50 {np.median(es):.4f}  share zero {np.mean(es < 1e-6):.2f}")


if __name__ == "__main__":
    rej, diag = graph_f4()
    de, li = rej.get("LA.no_design_effect", set()), rej.get("LA.no_liars", set())
    print(f"graph F4: no_design_effect {len(de)} lists, no_liars {len(li)} lists")
    missing = (de | li) - set(READ)
    assert not missing, f"lists without a reading: {sorted(missing)}"
    print(f"{'list':20s} {'dataset':14s} {'diagnostics rejected':45s} {'no DE':17s} {'no liars':16s} note")
    for k in sorted(de | li):
        ds, rd, rl, note = READ[k]
        print(f"{k:20s} {ds:14s} {','.join(t.replace('LT.', '') for t in diag[k]):45s} {(rd if k in de else '-'):17s} "
              f"{(rl if k in li else '-'):16s} {note}")
    cd = Counter(READ[k][1] for k in de); cl = Counter(READ[k][2] for k in li)
    ds_alone = {READ[k][0] for k in de if READ[k][1] == "alone"}
    ds_jl = {READ[k][0] for k in li if READ[k][2] == "joint_under"}
    jv_new = {READ[k][0] for k in de if READ[k][1] == "joint_validation"} - ds_alone
    print(f"no DE: counts alone {cd['alone']} ({len(ds_alone)} datasets), joint via validation only "
          f"{len(jv_new)} (entries {cd['joint_validation']}, one is a dataset already rejected by counts), "
          f"placebo split only {cd['joint_placebo']}, not significant {cd['not_significant']}")
    print(f"no liars: singled out 0; DE test or ceiling check only {cl['de_test_only']}; validation, liars-or-DE joint "
          f"{cl['joint_under']} ({len(ds_jl)} datasets); validation over-report (liars cannot explain) {cl['over_report']}; "
          f"not significant {cl['not_significant']}")
    if "--boot" in sys.argv:
        boot()
