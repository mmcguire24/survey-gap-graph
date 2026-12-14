"""Assemble ideas.json from the result files written by d1-d4 (run those first)."""
import json
d1 = json.load(open("d1_results.json")); d2 = json.load(open("d2_results.json"))
d3 = json.load(open("d3_results.json")); d3b = json.load(open("d3b_results.json")); d4 = json.load(open("d4_results.json"))
V = d1["verdict"]
cdir = {r["key"]: round(r["Cdir"]["RV_any"], 4) for r in d1["rows"] if "Cdir" in r and r["key"] != "RIS16_yes"}

ideas = [
 {
  "id": "DX1", "title": "Fragility (robustness value) of every published list claim, and a field-wide verdict table",
  "angle": "diagnostics: robustness values", "tag": "import",
  "statement": "For a claim 'prevalence > c', the fragility RV_c is the smallest share of respondents who must break a standard assumption (their control answer moves when the sensitive item is added, OR they falsely confess) for some model consistent with the counts to have prevalence <= c. Liars are left free because they can only raise prevalence. One LP per claim. Applied to three claim types on 31 lists: existence (c = 0, on the 25 lists with DiM/se > 1.96), 'at least half the point estimate is real' (c = DiM/2) and 'list beats direct question' (c = direct-question rate, 6 lists). Benchmarked against fixed levels, against each list's own eps_min upper 95% limit, and with a bootstrap 5th percentile.",
  "formal": "Types t = (y0, y1, z, w) as in listlp. RV_c = min sum_t x_t 1{y1 != y0 or (z = 0, w = 1)} s.t. control and treated margins, sum_t x_t z <= c, x >= 0. Single-violation versions: RV_eps (movers only, no false confessions; equals the M15 bd_c column) and RV_gam (false confessors only, no design effect). Estimand: RV_c in [0, 1]; claim survives at level k if RV_c > k. Sampling: B = 200 multinomial bootstrap draws of both arms, c held fixed.",
  "test": "d1_robustness.py (B = 200, 26 s). Real lists only (population plug-in plus bootstrap).",
  "numbers": {
   "existence_claims": V["C0"], "half_estimate_claims": V["Chalf"], "direct_question_claims": V["Cdir"],
   "direct_claim_RV_any_by_list": cdir, "field_eps_min_hi95": d1["field_eps_hi95"],
   "headline": "Existence claims are robust (median RV 0.152; design effects alone can never erase them because the J+1 cell is positive). Half-estimate claims: median RV 0.049; 14 of 29 survive 5% plug-in, 4 of 29 at the bootstrap 5th percentile. List-beats-direct claims: median RV 0.022; ACCG15_2, ACCG15_5, ACCG15_4 fall with 0.24%, 0.47%, 0.87% of respondents misbehaving; 0 of 6 survive 5% at the bootstrap 5th percentile."
  },
  "prior_work": "Closest: Cinelli and Hazlett 2020 (robustness value, regression omitted-variable bias); Masten and Poirier 2020 (breakdown frontiers); in-house M15 bd_c (design-effect breakdown for c = 0.05, 0.1, 0.2) and gamma_star; Li 2019 (bounds under liars, Political Analysis); Blair, Coppock and Moor 2020 (field-wide sensitivity bias, but point estimates, no fragility). Searches (OpenAlex semantic x2, web x1) found no list-experiment robustness value or field-wide fragility table. Status: partly done in-house (single-violation breakdown); the union-of-violations LP, the direct-question claim and the bootstrap field table not found.",
  "paper_claim": "Published list-experiment findings that a behaviour exists survive any plausible violation, but the claims applied researchers usually headline, 'the list reveals more than direct questioning', fall when fewer than 1% of respondents misbehave in 3 of 6 cases, and half of 'magnitude' claims fall below a 5% violation.",
  "risk": "Claims c = DiM/2 and 'direct rate' are generic stand-ins, not each paper's own headline; direct-question rates are treated as fixed (their own sampling error ignored); a fragility in respondent-share units still needs a plausibility anchor, and DX3 shows eps_min CIs are poor anchors (lower bounds only).",
  "verdict": "survives", "verdict_reason": "Cheap, one LP per claim, changes the verdict for a common class of claims (list > direct), and gives a field table; but say clearly that single-violation breakdown is already in M15."
 },
 {
  "id": "DX2", "title": "Which assumption the data reject and where: every rejection is a design effect, its direction is identified, its location and carriers are not",
  "angle": "diagnostics: decomposing rejections", "tag": "extend",
  "statement": "Three results. (i) Liar and false-confession assumptions are untestable from one list: the no-design-effect model is feasible iff the full Blair-Imai model is (checked on all 31 lists), so every rejection is a rejection of 'no design effect'. (ii) eps_min has the closed form max_y (F1(y) - F0(y))_+ + max_{y>=1} (F0(y-1) - F1(y))_+, two one-sided Kolmogorov-Smirnov dominance gaps (LP agrees on 930 bootstrap draws). (iii) Structured design-effect alternatives (direction, origin count, holders vs non-holders) tested with the engine on the 14 lists with eps_min > 0.",
  "formal": "Structures zero out moves (y0 -> y1) outside an allowed set: adjacent |y1 - y0| <= 1; deflation y1 <= y0 / inflation y1 >= y0 (sensitive-aligned coding); origin y0 = J, y0 = 0, or both; movers holders only (z = 1) or non-holders only; ceiling deflation among holders. eps_min(S) = min P(y1 != y0) under S (inf if S cannot fit). Sharp range of mover mass by origin y0 at eps_min. Bootstrap (B = 200): share of draws in which S fits.",
  "test": "d2_localize.py (23 s); _check_closed.py for the closed form.",
  "numbers": {
   "lemma_holds_all_31": d2["lemma_holds_all"],
   "structure_summary_14_lists": d2["structure_summary"],
   "violated_cell": "13 of 14 lists violate only or mainly pi(0,1) (excess treated respondents at the sensitive-aligned floor); MPY14_1 violates pi(3,0)",
   "mississippi_boot_feasible_share": d2["bootstrap_feasible_share"]["RIS16"],
   "headline": "Deflation in sensitive-aligned coding (M15's 'inflation' for NO-coded Mississippi) fits 13 of 14 at eps_min cost, inflation 1 of 14; ceiling-origin moves fit 11 of 14; holders-only and non-holders-only movers both fit all 14 at the same cost, so who moves is never identified; mover origin is unidentified (range [0, eps_min] for every y0 >= 1) except AMJ14_1 and GLYNN13. Mississippi: inflation fits in 0 of 200 bootstrap draws, deflation in 200, ceiling-origin in 186."
  },
  "prior_work": "Blair and Imai 2012 (the inequalities and ict.test); Aronow et al. 2015 (joint placebo test cannot say which assumption failed); Hatz and Randahl 2024 arXiv 2409.17195 (joint test confounds assumptions under non-uniform polarity); Barrett and Donald 2003 (stochastic dominance tests). The KS form of eps_min is likely equivalent to the M15 closed form (engine README says M15 used closed forms); not checked against the M15 text. Decomposition by structure not found in searches.",
  "paper_claim": "A failed design-effect test tells you the direction of the design effect (in 13 of 14 cases respondents shift away from the sensitive answer) but never who changed their answers or, usually, from which count.",
  "risk": "The direction result is partly mechanical: with few negative cells the floor cell is the one nearest zero, and DX3's least-favourable field test finds no excess beyond noise; most structures are only 'not refuted', not supported.",
  "verdict": "weak", "verdict_reason": "The untestability lemma and the KS closed form are clean but probably known in substance; the structural decomposition mostly returns 'not identified', which is honest but thin as a stand-alone paper. Best as a section of the joint-bound paper."
 },
 {
  "id": "DX3", "title": "Design-effect tests are blind to the design effects people worry about: population detectability, power, and a field-level test",
  "angle": "diagnostics: power and size", "tag": "extend",
  "statement": "Using the closed form from DX2, compute for structured design effects of true size eps_true (share of respondents whose control answer moves) the detectable part eps_min(population), then the power at n = 500 to 2000 per arm of a Bonferroni test over the 2J Blair-Imai inequalities (an ict.test stand-in) and of an eps_min statistic with a GMS bootstrap critical value. Then ask at the field level whether 14 of 31 lists with eps_min > 0 is more than noise.",
  "formal": "DGP: trait independent of control count, pi = 0.3, control distribution from GKMON12 (J = 4) or KCG97 (J = 3). Design effects: floor-seeking (y0 >= 1 -> 0), ceiling-holder deflation (z = 1, y0 = J -> J - 1), uniform deflation by one, holder deflation by one, non-holder inflation by one, random redraw from q0; e in {0.02, 0.05, 0.10}. Tests at 5%, 1000 replications, 199 GMS bootstrap draws (kappa = sqrt(log n)). Field level: Poisson-binomial count of lists with eps_min > 0 under an independence null; Stouffer combination of studentized floor cells pi(0,1), valid at the least-favourable null pi(0,1) = 0 (independent subset of 28 lists too).",
  "test": "d3_power.py (6 s), d3b_field_floor.py.",
  "numbers": {
   "population": "Holder deflation, non-holder inflation, uniform deflation (J = 4) and ceiling-holder deflation at 10% of respondents give eps_min = 0 exactly while biasing DiM by 0.10 (a third of pi = 0.3). Only floor-seeking is partly visible: eps_min / eps_true = 0.16 at 5% (J = 4) and 0.62 (J = 3, little control mass at 0).",
   "power": {"holder_defl1_10pct_n2000": "Bonferroni 0.000, eps-GMS 0.004 (J = 3)", "ceiling_holder_defl_5pct": "<= 0.005 both",
             "floor_seek_5pct_J3": "n = 500: Bonferroni 0.72, eps-GMS 0.13; n = 2000: 1.00 vs 0.97",
             "boundary_null_size_n2000": "Bonferroni 0.006 to 0.008, eps-GMS 0.049"},
   "field_independence_null": {k: v for k, v in d3["C"].items() if k != "per_list"},
   "field_least_favourable_stouffer": d3b["all31"]["pi(0,1)"], "field_lf_indep28": d3b["indep28"]["pi(0,1)"],
   "headline": "Zero population power against design effects that bias DiM by a third; the apparent field excess (14 positive eps_min vs 6.9 expected, p = 0.0007) vanishes under the least-favourable null (Stouffer z = +2.18, p = 0.985), so neither '17 of 31 pass' nor '14 of 31 fail' says anything about design effects across the field."
  },
  "prior_work": "Blair and Imai 2012 note their test checks necessary conditions only; Ahlquist 2018 (Political Analysis, non-strategic respondent error, simulations of estimator bias, not of test power); Riambau and Ostwald 2020 (placebo statements); Andrews and Soares 2010 (GMS); Barrett and Donald 2003, Donald and Hsu 2014 (dominance tests). No paper found quantifying the population detectability of named design-effect patterns or the power of ict.test against them. Status: not found (2 semantic OpenAlex searches, 1 web search).",
  "paper_claim": "A non-significant ict.test is not evidence against design effects: common hypothesised design effects that bias the estimate by a third leave no trace in the counts, so sensitivity analysis must replace testing.",
  "risk": "Results depend on the DGP (trait independent of control count); the GMS test is a stand-in, not the M15 CLR interval or the real ict.test; the population-detectability point is a direct consequence of partial identification and reviewers may call it obvious.",
  "verdict": "survives", "verdict_reason": "A clear, quantified negative result that changes how applied researchers read a passed design-effect test, plus a corrected field-level reading of the 17 of 31 statistic."
 },
 {
  "id": "DX4", "title": "Pre-registration diagnostic: predict bounds and fragility from a pilot control arm, and the privacy-robustness trade-off in list design",
  "angle": "diagnostics: design before fielding", "tag": "extend",
  "statement": "From a pilot control distribution q0, J and an anticipated prevalence, predict the treated distribution under no design effect, no liars and trait independent of the control count, then run the engine to predict the lower bound at eps = 0.05, the upper bound at eps = 0.05 with liar cap 0.1, the width, and the fragility of 'pi > pi/2'. Validated on 29 real lists (using their control arm), then used to compare designs: J = 3 to 6, low, mid, high-prevalence independent control items, and a negatively correlated design.",
  "formal": "q1_pred = (1 - pi) q0 + pi shift(q0). Outputs L(eps), U(eps, delta), U - L, RV_{pi/2} (DX1 LP) on (q0, q1_pred). Privacy exposure = q1_pred[0] + q1_pred[J+1] (treated answers that reveal the sensitive status). Validation: pi = DiM (oracle) and DiM +/- 0.05.",
  "test": "d4_prereg.py (3 s).",
  "numbers": {
   "validation_oracle": {k: d4["summary"][k]["oracle"] for k in d4["summary"]},
   "validation_misguess_minus05": {k: d4["summary"][k]["minus05"] for k in d4["summary"]},
   "designs": "mid-prevalence independent items, pi = 0.2: RV falls 0.025 -> 0.019 and width rises 0.31 -> 0.50 as J goes 3 -> 6. Negatively correlated (middle-heavy) control lists beat independent mid items on exposure, RV and width at J = 3, 4, 5 (J = 4: exposure 0.023 vs 0.062, RV 0.030 vs 0.025, width 0.335 vs 0.407). Only high-prevalence items make existence claims immune to design effects (RV_eps = inf at J = 3, p = 0.8), at the price of revealing 10 to 20% of treated respondents as holders.",
   "headline": "Before fielding, the lower bound at a 5% design effect is predicted with correlation 0.975 (MAE 0.027) and the upper bound with 0.996 (MAE 0.010); predictions are conservative (mean L 0.159 predicted vs 0.185 realised). Adding control items buys privacy at a measurable cost in robustness."
  },
  "prior_work": "Glynn 2013 (negatively correlated control items for variance and ceiling effects); Blair and Imai 2012 and Blair, Coppock and Moor 2020 (power/variance guidance); Ahlquist 2018 (design and non-strategic error); Tannenberg 2021 replication data on choosing control list design (measurement error); Kramon and Weghorst 2019. Variance-based design advice exists; no pre-fielding prediction of partial-identification bounds or fragility, and no privacy-robustness frontier, found (2 OpenAlex semantic searches).",
  "paper_claim": "A pilot control arm is enough to forecast how robust a list experiment's conclusions will be, and negatively correlated control lists dominate standard designs on privacy, robustness and bound width at J = 3 to 5.",
  "risk": "The independence assumption drives the forecasts (realised lower bounds are higher, so real traits correlate with control counts); validation uses oracle prevalence; exposure is a crude privacy metric.",
  "verdict": "survives", "verdict_reason": "Practical, validated on real control arms, and gives a new design axis (robustness) beside the known variance and privacy axes."
 }
]
json.dump(ideas, open("ideas.json", "w"), indent=1, default=lambda x: None if x == float("inf") else x)
print(len(ideas), "ideas written")
