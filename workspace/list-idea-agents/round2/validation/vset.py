"""Validation set: list experiments with a known (or one-sided) truth.
Counts: engine/data/lists.json, Kuhn and Vivyan 2022 Table C.4 (Political Analysis supplement), Wolter and Laier 2014
Table 8 (Survey Research Methods). Means-only lists are kept separately (MEANS) for crude mean-based analysis.
Coordinates: as in listlp, the target trait is the sensitive answer; affirmative=False lists are mirrored."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ENG = os.path.join(HERE, "..", "..", "engine")
_lists = {x["key"]: x for x in json.load(open(os.path.join(ENG, "data", "lists.json")))["lists"]}

def _e(key):
    x = _lists[key]
    return dict(J=x["J"], n0=x["n0"], n1=x["n1"], affirmative=x["affirmative"])

# truth: (lo, hi) on the share holding the sensitive answer (target trait in engine coordinates)
VSET = [
 dict(key="RIS16", **_e("RIS16"), truth=(0.653, 0.653), truth_kind="aggregate, sampled counties (official referendum NO share)",
      trait="voted NO on Mississippi personhood amendment (sensitive answer: no)", source="engine lists.json; Rosenfeld, Imai and Shapiro 2016",
      graph=None, direction="list under truth"),
 dict(key="AMJ14_1", **_e("AMJ14_1"), truth=(0.0, 0.001), truth_kind="near-zero by external evidence (documented impersonation cases)",
      trait="voter impersonation 2012", source="engine lists.json; Ahlquist, Mayer and Jackman 2014", graph="le-W2781040951 L1"),
 dict(key="AMJ14_2", **_e("AMJ14_2"), truth=(0.0, 0.001), truth_kind="near-zero by external evidence",
      trait="voter impersonation 2013 wave", source="engine lists.json; Ahlquist, Mayer and Jackman 2014", graph="le-W2781040951 L2"),
 # Kuhn and Vivyan 2022 (PA 30(3)), supplement Table C.4. Sensitive item: having voted; trait = nonvoting (sensitive
 # answer 'no' to the voted item), so affirmative=False. Sample truth derived from the paper's statements that the list
 # overstates sample nonvoting by 4.1 (NZ) and 1.1 (London) points, cross-checked with direct-question FN/FP rates
 # (gives 0.051 and 0.152); interval spans both. Population truth = list + 10.2 / 10.7 points.
 dict(key="KV17_NZ", J=4, n0=[20, 101, 460, 1030, 105], n1=[14, 48, 129, 393, 1036, 73], affirmative=False,
      truth=(0.050, 0.062), truth_kind="sample, validated individual records (derived from reported gaps)",
      trait="nonvoting NZ 2017", source="Kuhn and Vivyan 2022 supp. Table C.4", graph="le-W3156234285 L1"),
 dict(key="KV17_LON", J=4, n0=[145, 562, 575, 237, 44], n1=[59, 170, 585, 523, 198, 36], affirmative=False,
      truth=(0.150, 0.182), truth_kind="sample, validated individual records (derived from reported gaps)",
      trait="nonvoting London 2017", source="Kuhn and Vivyan 2022 supp. Table C.4", graph="le-W3156234285 L2"),
 # Wolter and Laier 2014, Table 8: sample of people with a conviction; court records give only a minimum prevalence.
 # Short list (J=4) arm also answered the direct questions first.
 dict(key="WL14_fare", J=4, n0=[3, 18, 180, 13, 4], n1=[0, 12, 92, 190, 34, 5], affirmative=True,
      truth=(0.051, 1.0), truth_kind="lower bound (court records)", trait="fare dodging, convicted sample",
      source="Wolter and Laier 2014 Table 8", graph=None),
 dict(key="WL14_licence", J=4, n0=[10, 61, 98, 48, 1], n1=[10, 53, 121, 113, 31, 5], affirmative=True,
      truth=(0.108, 1.0), truth_kind="lower bound (court records)", trait="driving without licence, convicted sample",
      source="Wolter and Laier 2014 Table 8", graph=None),
 dict(key="WL14_dui", J=4, n0=[3, 22, 150, 41, 2], n1=[3, 15, 98, 169, 40, 8], affirmative=True,
      truth=(0.213, 1.0), truth_kind="lower bound (court records)", trait="drunk driving, convicted sample",
      source="Wolter and Laier 2014 Table 8", graph=None),
]
# Population-truth versions of the Kuhn-Vivyan lists (what an aggregate validation would compare with): filled in run.

# Means-only validation lists (no count table available here): DiM estimate on the trait scale, truth, J, n.
MEANS = [
 dict(key="AUT08_turnout", graph="le-W2294293221 L1", J=4, est=0.854, se=0.089, truth=0.788, truth_kind="official population",
      direct=0.808, trait="turnout (socially desirable; sensitive trait = nonvoting)", sens_scale="turnout"),
 dict(key="AUT13_turnout", graph="le-W2294293221 L2", J=4, est=0.979, se=0.063, truth=0.749, truth_kind="official population",
      direct=0.928, trait="turnout", sens_scale="turnout"),
 dict(key="AUT13_FPOe", graph="le-W2294293221 L3", J=4, est=0.072, se=0.046, truth=0.205, truth_kind="official population",
      direct=0.233, trait="FPOe vote", sens_scale="trait"),
 dict(key="CH19_organ", graph="le-W3215582806 L2", J=4, est=0.096, se=None, truth=0.0, truth_kind="zero prevalence by design",
      direct=None, trait="received donated organ (zero-prevalence)", sens_scale="trait"),
 dict(key="ES22_paysex", graph="le-W7223705709 L1", J=3, est=0.0, se=0.04, truth=0.10, truth_kind="lower bound (direct question, more-is-better)",
      direct=0.10, trait="paid for sex", sens_scale="trait", one_sided=True),
 dict(key="RAJ17_abortion", graph="le-W2913316735 L1", J=4, est=-0.0062, se=0.008, truth=0.035, truth_kind="lower bound (direct question, more-is-better)",
      direct=0.035, trait="lifetime induced abortion", sens_scale="trait", one_sided=True),
]
