"""List-experiment field graph, gap pass LE1 (2026-12-13): cards and rejections for every lead in build/leads.json.

Run from the repository root after `python fields/list_experiments/build.py`:
    python fields/list_experiments/cards_le1.py && python fields/list_experiments/cards_check.py

Writes fields/list_experiments/gapcards/cards.json in the broad graph's card schema (kg/gapcards/cards.json), with
field ids: anchors are field records (le-W...) and their R/Q/L ids, setup terms are LQ/LA/LD/LX ids from
profile.json, leads are field lead keys (F1-F5). Formulas on the cards were checked numerically; the check scripts
are named in each card's verification note and kept in fields/list_experiments/checks/.

Holdout: the design-effect + liars pair (F1 ...|design_effect+liars) is the blind test of rule F1 and is parked
here without a card, so no card states or sketches the held-out joint result.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "gapcards", "cards.json")
leads = {l["key"]: l for l in json.load(open(os.path.join(HERE, "build", "leads.json")))}
used = set()


def K(key):
    assert key in leads, key
    used.add(key)
    return key


def card(id, title, result, anchors, lead_keys, setup, route, verif, lemmas, scope, novelty, kinds, value):
    return dict(id=id, title=title, result=result, contribution="theory",
                anchors=[dict(paper=p, ref=r) for p, r in anchors], leads=[K(k) for k in lead_keys], setup=setup,
                proof_route=[dict(technique=t, ref=r) for t, r in route], verification=verif,
                size=dict(open_lemmas=lemmas, scope=scope), novelty=novelty, kinds=kinds, value=value, batch="LE1")


def S(est, ass, rel=(), tr=()):
    return dict(estimand=est, assumptions=list(ass), relaxes=list(rel), transfers=list(tr))


def V(c, f, d, u, k=0, note=None):
    v = dict(consequence=c, formal_core=f, demonstrable=d, usable_output=u, corrective=k)
    if note:
        v["corrective_note"] = note
    return v


def R(reason, note, keys, reopen):
    return dict(reason=reason, note=note, leads=[K(k) for k in keys], reopen=reopen)


cards = [
    card("LE-C1",
         "How much design effect the list-experiment meta-analysis can absorb before its sensitivity-bias findings flip",
         "If each list in the Blair-Coppock-Moor meta-analysis may carry a design effect up to Delta, the pooled "
         "sensitivity bias is identified only within mu_hat +/- Delta, its sign survives iff "
         "Delta < |mu_hat| - 1.96 se, and a constant effect e leaves 95% coverage "
         "Phi(1.96 - e/se) - Phi(-1.96 - e/se)",
         [("le-W3047349512", "R5"), ("le-W3047349512", "R1"), ("le-W3047349512", "Q1"),
          ("le-W4414058531", "Q1"), ("le-W4327605330", "Q1"), ("le-W3025393907", "R5")],
         ["F4|LA.no_design_effect"],
         S("LQ.sensitivity_bias", ["LA.randomization", "LA.no_liars", "LA.iid_sampling"],
           rel=["LA.no_design_effect"]),
         [("Each study's list-minus-direct difference estimates delta_i - e_i, so the weighted pooled mean shifts by "
           "the weighted mean of e_i, at most Delta in absolute value", "linearity of the random-effects mean"),
          ("Breakdown value Delta* = |mu_hat| - 1.96 se for each topic subgroup, as in sensitivity analysis for "
           "unmeasured bias", "Rosenbaum 2002; Cinelli and Hazlett 2020 robustness value"),
          ("Coverage of muhat +/- 1.96 se when the estimator is shifted by e: normal shift formula",
           "standard")],
         dict(mode="reanalysis_public", access="ISPS Data Archive D157 (Blair, Coppock and Moor 2020 replication: "
              "per-study list and direct estimates and SEs)",
              also="coverage formula checked by a DerSimonian-Laird simulation (checks/le_c1_coverage.py): at 100 "
                   "studies and a 1.5-point constant design effect, simulated 0.580 vs formula 0.584, at 264 studies "
                   "and 1 point 0.534 vs 0.527; at 30 studies DL itself under-covers (0.819 vs 0.839)",
              needs_new_data=False),
         0, "short note with a breakdown table by topic",
         dict(status="open",
              refs=["Blair, Coppock and Moor 2020 APSR (the meta-analysis; treats lists as unbiased)",
                    "arXiv 2409.17195 (2024): sensitivity bias that varies in sign across subgroups"],
              gap="No reanalysis of the meta-analysis that bounds per-study design effects or reports breakdown "
                  "values was found in a quick web search (2026-12-13); the same direction was reached independently "
                  "by an idea agent run on this graph the same day"),
         ["bounds", "audit"],
         V(2, 1, 2, 2, 1, "Qualifies the meta-analysis's domain-level conclusions where Delta* is below the design "
                          "effects implied by placebo or negative-estimate lists (25 lists in the graph reject no design "
                          "effect)")),

    card("LE-C2",
         "Top-biased response error lowers only the lower Blair-Imai bound for lists with ceiling and floor liars",
         "Under ceiling and floor liars plus top-biased error, where a share p at most p_bar answers the maximum "
         "regardless of truth, the sharp set for prevalence is [(DiM - m)/(1 - m), U_BI] truncated to [0,1], with "
         "m = min(p_bar, P(Y=J|T=0), P(Y=J+1|T=1)) and U_BI the Blair-Imai upper bound",
         [("le-W2092564267", "R8"), ("le-W2946312248", "R1"), ("le-W2946312248", "Q1"), ("le-W2781040951", "Q2"),
          ("le-W2781040951", "R5"), ("le-W4407558319", "R2")],
         ["F1|LQ.prevalence|liars+response_error", "F1|LQ.subgroup_prevalence|liars+response_error"],
         S("LQ.prevalence", ["LA.randomization", "LA.no_design_effect", "LA.ceiling_floor_liars_only",
                             "LA.error_model_known_form"],
           rel=["LA.no_response_error"]),
         [("For fixed p the observed arm distributions map one-to-one to error-free ones: "
           "P*(y|t) = (P(y|t) - p 1{y = J+t})/(1-p); admissible iff p <= min(P(Y=J|T=0), P(Y=J+1|T=1))",
           "Blair, Chou and Imai 2019 top-biased error model"),
          ("Apply the sharp ceiling/floor bounds (Blair and Imai 2012, eq. A19) to the corrected laws: both ends "
           "become g_p(x) = (x - p)/(1 - p), decreasing in p for x < 1; the middle terms and the A19 consistency "
           "constraints scale by 1/(1-p), so admissibility does not depend on them",
           "Blair and Imai 2012 Appendix A.3"),
          ("The union over admissible p of sharp sets for each p is sharp and, by continuity in p, an interval",
           "Manski 2003 partial identification")],
         dict(mode="proof",
              also="closed form checked against a linear program over latent types, liar masses and p on 300 random "
                   "populations with J=3 (checks/le_c2_lp.py): largest gap 0.00074, the grid step on p, and the true "
                   "prevalence inside the bounds every time; can be applied to the public Ahlquist lists, where 2.4-3.3% of "
                   "treated respondents answer the maximum, which caps m without any prior p_bar",
              needs_new_data=False),
         0, "short note",
         dict(status="open",
              refs=["Blair and Imai 2012 (sharp bounds with liars, no error)",
                    "Blair, Chou and Imai 2019 (bias and estimators under top-biased error, no liar bounds)",
                    "Li 2019 (bounds under a weaker no-liars assumption, no response error)",
                    "Ahlquist 2018 (top-biased error by simulation)"],
              gap="No source deriving bounds under liars and nonstrategic error together was found in a quick web "
                  "search (2026-12-13); Blair, Chou and Imai list such bounds as future work (Q1)"),
         ["bounds", "closed_form"],
         V(1, 2, 2, 2, 0)),
]

L = [k for k in leads]
f1 = [k for k in L if k.startswith("F1|")]
rejected = [
    R("holdout", "design effect and liars relaxed together is the blind test of rule F1 (README, Holdout); the graph "
      "found it from Blair and Imai 2012 R8 and R9; no card is written so none states or sketches the held-out result",
      [k for k in f1 if k.endswith("|design_effect+liars")],
      dict(kind="statement", when="the holdout test is scored and the user's own joint result is added as a statement",
           anchors=[dict(paper="le-W2092564267", ref="R8"), dict(paper="le-W2092564267", ref="R9")])),
    R("textbook", "relaxing iid sampling to a known design replaces sample means by Horvitz-Thompson means in any "
      "moment-based list result (le-W4294691826 R2, le-W4363676797 R1), so pairing it with another relaxation "
      "composes without a new argument",
      [k for k in f1 if "sampling" in k.split("|")[2].split("+")],
      dict(kind="refutation", when="a statement shows a list bound or estimator whose sharpness fails under unequal "
           "inclusion probabilities")),
    R("textbook", "relaxing randomization to randomization given covariates composes with any other relaxation by "
      "applying the result within covariate cells and averaging",
      [k for k in f1 if "randomization" in k.split("|")[2].split("+") and "sampling" not in k.split("|")[2]],
      dict(kind="refutation", when="a statement shows a list result that does not survive cell-wise averaging")),
    R("no narrow result found", "design effect with nonstrategic error: the natural result (sharp bounds under a "
      "bounded or monotone design effect plus top-biased error) sits next to the held-out design-effect work, so it "
      "is parked until the holdout is scored",
      [k for k in f1 if k.endswith("|design_effect+response_error")],
      dict(kind="statement", when="the holdout is scored; then the LE-C2 argument (correct the laws for p, apply the "
           "bounds) can be tried with the design-effect bounds",
           target="sharp prevalence bounds under a monotone design effect plus top-biased error")),
    R("no narrow result found", "liars with response error for regression coefficients or the misreport rate: "
      "LE-C2 gives prevalence (and subgroup prevalence cell by cell); bounds on logit coefficients need a "
      "different argument",
      [k for k in f1 if k.endswith("|liars+response_error") and k.split("|")[1] in ("LQ.coefficients", "LQ.misreport_rate")],
      dict(kind="new_card", when="a card gives coefficient bounds from the LE-C2 cell bounds",
           target="bounds on the logit coefficients of the sensitive item under liars and top-biased error")),
    R("no narrow result found", "control-count model with conditional randomization: the NLS estimator "
      "(le-W2094397907 R2) already needs only the control mean given X, so the pair adds no new identification "
      "question",
      [k for k in f1 if k.endswith("|control_model+randomization")],
      dict(kind="statement", when="a statement shows NLS fails without a control-count model under some conditional "
           "design")),
    R("solved", "no liars rejected but assumed: Li 2019 (Political Analysis 27(4)) bounds prevalence under a weaker "
      "truthfulness assumption and applies the bounds to a broad set of published list experiments; Blair and Imai "
      "2012 R8 gives the sharp ceiling/floor bounds; le-W4407558319 already applies Li's bounds",
      ["F4|LA.no_liars"],
      dict(kind="refutation", when="Li 2019 is read (no legal copy yet) and its reanalysis turns out not to cover "
           "the 24 lists that reject no liars here")),
    R("no narrow result found", "direct admitters answer the list truthfully (Aronow et al. 2015) is rejected in 3 "
      "lists; the combined estimator's dependence on it is not spelled out in the records",
      ["F4|LA.dq_list_consistency"],
      dict(kind="statement", when="a statement gives the bias of the combined list-direct estimator when a share of "
           "direct admitters answer the list inconsistently",
           target="bias of the Aronow et al. combined estimator under a share s of inconsistent admitters",
           anchors=[dict(paper="le-W2020103480", ref="R1")])),
    R("method-transfer artifact", "design and estimand transfers come from co-occurrence of a design and an estimand "
      "in the catalog, not from a stated limitation; none of the 161 is anchored to a question or limitation that "
      "asks for the transfer",
      [k for k in L if k.startswith("F2|")],
      dict(kind="rule_change", when="F2 is rebuilt so a transfer needs a record question or limitation naming the "
           "target design or estimand")),
    R("not a gap", "checkable claims are estimators or conditions the paper asserts without proof; checking them is "
      "a reproduction of the paper's own method, not a new result (le-W4417478273 R3 was checked by hand: under "
      "top-biased or uniform error a difference in means cannot exceed 1)",
      [k for k in L if k.startswith("F5|")],
      dict(kind="public_data", when="a public dataset lets a reproduction show one of the asserted estimators fails")),
]

left = [k for k in L if k not in used]
assert not left, f"leads not covered: {left}"
for c in cards:
    assert len(c["result"].split()) <= 60 and ". " not in c["result"], c["id"]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(dict(schema="kg/gapcards/cards.json card schema, field ids (see cards_le1.py)", created="2026-12-13",
               notes="List-experiment field graph gap pass LE1. Value rubric and closability checks as in PROCESS.md "
                     "Step 5; reach is computed by cards_check.py from the field records.",
               cards=cards, rejected_leads=rejected),
          open(OUT, "w"), indent=1, ensure_ascii=False)
print(f"{len(cards)} cards, {len(rejected)} rejection groups, {len(used)} of {len(L)} leads covered")
