# Neighbouring fields' toolkits for the list-experiment pipeline (2026-12-13)

Strand: what partial identification (PI), bias-aware/sensitivity meta-analysis, randomized response (RR) / differential
privacy (DP), causal sensitivity analysis and methods-simulation standards offer (1) for novelty checks and (2) as
imports into the pipeline. Local context read: claims-from-list-ideas/reports/findings.md, list-idea-agents/PROTOCOL.md,
econ-imports/NOTES.md, privacy/NOTES.md, refute-PRIV3/NOTES.md, round2/seed/known_extra.md. Holdout not opened.

Verification key: [A] abstract read (OpenAlex get_work / search abstract, or arXiv/alphaXiv page);
[M] metadata only (title/venue/DOI confirmed by OpenAlex resolve_references, abstract not available or not read);
[P] part of PDF/landing page read via WebFetch.

## 1. How neighbouring fields check novelty and robustness

- PI econometrics: the canonical "known-results catalogue" is a handbook chapter or Annual Review. Referees check a
  new bound against Manski's book, Molinari's Handbook chapter and Tamer / Kline-Tamer reviews, which organise results
  by *mechanism* (selection, contaminated/corrupted data, misclassification, interval data, data combination, IV,
  monotonicity), not by application. A list-experiment liar is a "corrupted/contaminated response"; a design effect
  is an "invalid instrument / exclusion violation"; nonstrategic error is "misclassification". Our misses (mirror arm,
  bias-aware meta) were all of this kind: the mechanism existed under another name.
- Inference standard in PI: a bound is not reported without a confidence set with uniform coverage (Imbens-Manski
  2004, Stoye 2009, Andrews-Soares 2010, Kaido-Molinari-Stoye 2019, Canay-Shaikh 2017 survey). Specification tests
  (empty identified set) are tests of LP feasibility with uniform size (Kitamura-Stoye 2018; Fang-Santos-Shaikh-
  Torgovitsky 2023). Plug-in min/max bounds are known to be biased narrow (Chernozhukov-Lee-Rosen 2013).
- Causal sensitivity analysis: one-number robustness summaries with a stated scale (E-value; robustness value;
  proportion of confounded units; breakdown frontier) and an explicit benchmark for "how big is big"
  (Cinelli-Hazlett calibrate against observed covariates). Our DX1 artefact (RV = gap/(J+1)) is the classic failure
  these papers warn about: a summary that is a deterministic function of the point estimate carries no new information.
- Bias-aware meta-analysis: Turner et al. 2009 (elicited bias priors), Mathur-VanderWeele 2019/2020 (proportion of
  meaningful effects, bias needed to explain away; uses the model's own heterogeneity estimate, not a plug-in DL),
  Armstrong-Kolesar 2021 (CI = estimate +/- cv(bias/se) * se), Manski 2020 (bounds-based meta-analysis),
  Andrews-Kasy 2019 (publication bias).
- RR literature: catalogues are books (Chaudhuri 1987/2011; Chaudhuri-Christofides 2013; Fox 2016; Tian-Tang 2014;
  Handbook of Statistics vol 34, 2016 - not found in OpenAlex) plus meta-analyses (Lensvelt-Mulders et al. 2005;
  Ehler-Wolter-Junkermann 2021 for ICT). Validation-against-truth studies are the empirical benchmark (Rosenfeld-Imai-
  Shapiro 2016; Wolter-Preisendoerfer 2013; Hoeglinger-Jann 2018; Hoeglinger-Diekmann 2017).
- Methods simulation studies: ADEMP (Morris-White-Crowther 2019), template + preregistration (Siepe et al. 2024),
  QRP catalogue (Pawel-Kook-Reeve 2023: "any method can be made to look superior"), neutral comparison studies
  (Boulesteix-Lauer-Eugster 2013), phases of methodological evidence I-IV (Heinze et al. 2023), real-data benchmarks
  (Boulesteix-Wilson-Hapfelmeier 2017), multiverse/specification curve (Steegen et al. 2016; Simonsohn et al. 2020).

## 2. Mechanism dictionary (search these synonyms before calling a list idea new)

| list-experiment term | neighbouring-field names | anchor papers |
|---|---|---|
| liars, ceiling/floor liars | self-protective responding, cheaters, non-compliance (RR); contaminated / corrupted data (PI); misclassification | Clark-Desharnais 1998; Boeckenholt-van der Heijden 2007; Cruyff et al. 2007; van den Hout et al. 2010; Horowitz-Manski 1995; Molinari 2008; Kreider-Pepper 2007 |
| two arms / mirror / complementary lists | two-sample RR with different p; cheater detection; dual design | Clark-Desharnais 1998; Chaudhuri-Christofides 2007; van den Hout et al. 2010; Mangat-Singh 1990 |
| design effect | exclusion violation, invalid instrument, partial independence | Masten-Poirier 2018 (conditional partial independence); Manski-Pepper MIV |
| nonstrategic / top-biased error | misclassification with prior restrictions; false positives in RR | Molinari 2008; Hoeglinger-Diekmann 2017; Wolter-Diekmann 2021; Blair-Chou-Imai 2019 |
| control-count distribution as privacy noise | unrelated-question RR with unknown innocuous prevalence; jeopardy; LDP; geometric mechanism | Greenberg et al. 1969; Leysieffer-Warner 1976; Kairouz-Oh-Viswanath 2014/16; Ghosh-Roughgarden-Sundararajan 2012; Holohan-Leith-Mason 2017; Evfimievski et al. 2003 |
| eps_min, "smallest violation that fits" | breakdown point / frontier; robustness value; proportion confounded | Masten-Poirier 2020; Kline-Santos 2013; Bonvini-Kennedy 2022; Cinelli-Hazlett 2020 |
| bias-aware pooled list estimate | bias modelling, sensitivity meta-analysis, bias-aware CI | Turner et al. 2009; Mathur-VanderWeele 2019/2020; Armstrong-Kolesar 2021; Manski 2020 |
| BI test, refutation counts | LP feasibility test; moment-inequality tests; post-selection inference | Fang et al. 2023; Kitamura-Stoye 2018; Andrews-Soares 2010; Han-McCloskey 2024 |
| subgroup polarity | heterogeneous sensitivity bias | Hatz-Randahl 2024 (arXiv 2409.17195) |

## 3. Must-search list (prior-work gate)

Handbooks / books / reviews (read the TOC + the mechanism section, not only search):
1. Molinari 2020, Microeconometrics with partial identification, Handbook of Econometrics 7A. https://doi.org/10.1016/bs.hoe.2020.05.002 (arXiv https://arxiv.org/abs/2004.11751) [P: TOC read; secs 2.4 measurement error/data combination, 4 inference, 5 misspecification]
2. Manski 2003, Partial Identification of Probability Distributions, Springer. https://doi.org/10.1007/b97478 [M]
3. Tamer 2010, Annu Rev Econ. https://doi.org/10.1146/annurev.economics.050708.143401 [A]
4. Kline-Tamer 2023, Recent developments in PI, Annu Rev Econ. https://doi.org/10.1146/annurev-economics-051520-021124 [A]
5. Canay-Shaikh 2017, Practical and theoretical advances in inference for PI models. https://doi.org/10.1017/9781108227223.009 [A]
6. Ho-Rosen 2017, PI in applied research. https://doi.org/10.1017/9781108227223.010 [A]
7. Chaudhuri-Christofides 2013, Indirect Questioning in Sample Surveys, Springer. https://doi.org/10.1007/978-3-642-36276-7 [M]
8. Chaudhuri 2016 (2nd ed.), Randomized Response and Indirect Questioning Techniques in Surveys, CRC. https://doi.org/10.1201/b10476 [M]
9. Fox 2016, Randomized Response and Related Methods, Sage. https://doi.org/10.4135/9781506300122 [M]
10. Tian-Tang 2013/14, Incomplete Categorical Data Design (non-randomized response), CRC. OpenAlex W3148317954 [M]
11. Handbook of Statistics vol 34 (Chaudhuri, Christofides, Rao eds., 2016), RR techniques - not found in OpenAlex; search by chapter. [not opened]
12. Gustafson 2015, Bayesian Inference for Partially Identified Models, CRC. https://doi.org/10.1201/b18308 [M]
13. Rosenbaum 2002, Observational Studies (sensitivity analysis). https://doi.org/10.1007/978-1-4757-3692-2 [M]
14. Dwork-Roth 2014, Algorithmic Foundations of DP. https://doi.org/10.1561/0400000042 [M]
Reviews / meta-analyses of the substantive area:
15. Tourangeau-Yan 2007, Psych Bull. https://doi.org/10.1037/0033-2909.133.5.859 [M]
16. Krumpal 2013 (online 2011), Quality & Quantity. https://doi.org/10.1007/s11135-011-9640-9 [M]
17. Lensvelt-Mulders et al. 2005, SMR. https://doi.org/10.1177/0049124104268664 [M]
18. Ehler-Wolter-Junkermann 2021, POQ (ICT meta-analysis, 124 samples). https://doi.org/10.1093/poq/nfab002 [A]
19. Blair-Coppock-Moor 2020, APSR. https://doi.org/10.1017/s0003055420000374 [A]
Key mechanism papers (search their citing works with the idea's mechanism words):
20. Horowitz-Manski 1995, Econometrica. https://doi.org/10.2307/2951627 [A]
21. Molinari 2008, J Econometrics. https://doi.org/10.1016/j.jeconom.2007.12.003 [P]
22. Kreider-Pepper 2007, JASA. https://doi.org/10.1198/016214506000000997 [M]
23. Clark-Desharnais 1998, Psych Methods. https://doi.org/10.1037/1082-989x.3.2.160 [A]
24. Boeckenholt-van der Heijden 2007, Psychometrika. https://doi.org/10.1007/s11336-005-1495-y [A]
25. van den Hout-Boeckenholt-van der Heijden 2010, JRSS C (dual DQ/RR design, cheating). https://doi.org/10.1111/j.1467-9876.2010.00720.x [A]
26. Leysieffer-Warner 1976, JASA. https://doi.org/10.1080/01621459.1976.10481541 [A]
27. Blair-Imai-Zhou 2015, JASA (RR design & analysis). https://doi.org/10.1080/01621459.2015.1050028 [M]
28. Chaudhuri-Christofides 2007, JSPI (ICT). https://doi.org/10.1016/j.jspi.2006.01.004 [M]
29. Raghavarao-Federer 1979, JRSS B (block total response, the list design's ancestor). https://doi.org/10.1111/j.2517-6161.1979.tb01055.x [M]
30. Kairouz-Oh-Viswanath 2014 (NeurIPS; JMLR 2016). https://arxiv.org/abs/1407.1338 [A]
31. Ghosh-Roughgarden-Sundararajan 2012, SIAM J Comput. https://doi.org/10.1137/09076828x [A]
32. Masten-Poirier 2020, Quant Econ. https://doi.org/10.3982/qe1288 [A]
33. Mathur-VanderWeele 2020, JASA. https://doi.org/10.1080/01621459.2018.1529598 [A]
34. Turner et al. 2009, JRSS A. https://doi.org/10.1111/j.1467-985x.2008.00547.x [A]
35. Armstrong-Kolesar 2021, Quant Econ. https://doi.org/10.3982/qe1609 [A]
Software is also prior work: CRAN list, rr, RRreg, EValue, sensemakr, lpinfer.

## 4. Imports into the pipeline (ranked)

1. Inference on every bound and every refutation (M). Replace plug-in bounds and ad hoc bootstraps with:
   LP-feasibility test with uniform size for "BI violated / eps_min > 0" (Fang et al. 2023, https://arxiv.org/abs/2009.08568 [A];
   Kitamura-Stoye 2018 https://doi.org/10.3982/ecta14478 [A]); CIs for bound endpoints by the perturbed-LP bootstrap
   (Cho-Russell 2023 https://doi.org/10.1080/07350015.2023.2203768 [A]) and Imbens-Manski/Stoye intervals for the
   parameter (https://doi.org/10.1111/j.1468-0262.2004.00555.x [A]); half-median-unbiased endpoints (Chernozhukov-Lee-Rosen
   2013 https://doi.org/10.3982/ecta8718 [A]). Fixes: plug-in numbers with no noise; overstated rejection counts; the
   "bias narrow" EI2 finding.
2. Breakdown point/frontier as a mandatory output of each claim (M). For each conclusion ("prevalence > 0",
   "list beats direct question") report the frontier over (eps design effect, delta liar share, error rate) where it
   flips, with a lower confidence band (Masten-Poirier 2020; Kline-Santos 2013 https://doi.org/10.3982/qe176 [A];
   Bonvini-Kennedy 2022 proportion-type parameter https://doi.org/10.1080/01621459.2020.1864382 [A]), in respondent-share
   units, benchmarked against a known calibration (Mississippi eps*). Fixes units artefacts and makes formula-driven
   headlines visible (if the frontier is a fixed function of the point estimate across all lists, it is structure).
3. Structural-artefact check for headline numbers (S): before a headline, compute it on placebo/null data and on
   permuted lists; if it equals a closed-form function of inputs (DX1: gap/(J+1)), say so. Source of the norm:
   Cinelli-Hazlett 2020 https://doi.org/10.1111/rssb.12348 [M] benchmark bounds; E-value critiques.
4. ADEMP protocol file per idea test + neutral-comparison rules (S): aims, DGMs not calibrated to the tested assumption,
   estimands, methods incl. the strongest published competitors (Li 2019, BI ML, Blair-Chou-Imai 2019), performance
   measures with Monte Carlo SE; fixed before running; QRP checklist. Morris et al. 2019 https://doi.org/10.1002/sim.8086 [A];
   Siepe et al. 2024 https://doi.org/10.1037/met0000695 [M]; Pawel et al. 2023 https://doi.org/10.1002/bimj.202200091 [A];
   Boulesteix et al. 2013 https://doi.org/10.1371/journal.pone.0061562 [M]; Heinze et al. 2023 phases
   https://doi.org/10.1002/bimj.202200222 [A] (tag each claim Phase I-IV).
5. Multiplicity and dependence registry (S): unit = distinct dataset/control arm (KCG97, MPY14, AALL pairs; duplicate
   NRPS/Mississippi rows); Holm/BH over lists; post-selection CIs when the headline list/assumption is picked by the
   search (Han-McCloskey 2024, https://arxiv.org/abs/2403.00422 [A]).
6. Meta-analysis module defaults (S-M): use the fitted model's own SE/posterior (never DerSimonian-Laird as plug-in);
   report proportion of meaningful effects and bias needed to explain away (Mathur-VanderWeele 2019
   https://doi.org/10.1002/sim.8057 [M], 2020), bias-aware CI (Armstrong-Kolesar 2021), robust-Bayes lower/upper
   posterior probabilities for set-identified prevalence (Giacomini-Kitagawa 2021 https://doi.org/10.3982/ecta16773 [A]),
   publication-bias check (Andrews-Kasy 2019 https://doi.org/10.1257/aer.20180310 [A]).
7. Refuter known-answer tests (S): refuters must first reproduce published numbers (BCM Table 4, Li 2019 bounds,
   BI test p-values, Ehler et al. pooled effect) and pass coding invariance (mirrored NO lists, units) before refuting.
   Real-data benchmark idea from Boulesteix-Wilson-Hapfelmeier 2017 https://doi.org/10.1186/s12874-017-0417-2 [M].
   Validation-truth lists (Rosenfeld-Imai-Shapiro 2016 https://doi.org/10.1111/ajps.12205 [M]) as the empirical benchmark.
8. Mechanism-dictionary novelty gate (S): the table in sec 2 as a required step; at least one search per synonym
   column, plus "citing works of anchor paper AND mechanism word".
9. Multiverse/specification curve over assumption sets (S): show every assumption combination's bound, not the chosen
   one (Steegen et al. 2016 https://doi.org/10.1177/1745691616658637 [M]; Simonsohn et al. 2020
   https://doi.org/10.1038/s41562-020-0912-z [M]).

## 5. Possible research contributions

a. Uniform inference on the list-experiment breakdown frontier: the joint (eps, delta) LP is an LP with known
   coefficients, so Fang et al. 2023 gives a uniformly valid test of each (eps, delta) point; inverting gives a
   confidence band for the frontier and an upper confidence bound on eps_min. Replaces Blair-Imai's Bonferroni test
   with a uniform test. Prior-work check: OpenAlex semantic search for breakdown/sensitivity in list experiments
   returned no such paper; Masten-Poirier do it for ATE. Caveat: the frontier LP itself is the holdout paper's object;
   this is an inference layer on top. Status: not found in 2 searches.
b. Clark-Desharnais transported to lists: two treatment arms with different control lists (different J or control
   pmf) identify a fixed-response (floor-seeking) cheater share, as two RR p's do. Check against double-list
   (Droitcour 1991, Glynn 2013), DES1 mirror arm, and Chaudhuri-Christofides 2007 first. Status: hypothesis only.
c. Reframing already found by refute-PRIV3 (privacy-optimal lists = one-sided RR with an unknown device, cost =
   learning the device, as in Greenberg 1969 unrelated question) is consistent with GRS/Kairouz; publishable as a note.

## 6. Where I looked / could not open
OpenAlex (resolve_references x3, semantic searches x6, get_work x20), WebSearch x1, WebFetch (arXiv Fang et al.;
Molinari 2020 PDF TOC; Molinari 2008 PDF; two alphaXiv pages), alphaXiv discover x1. SciSpace not used.
Abstract not available/not read: Molinari 2020 chapter (TOC read instead), Molinari 2008 (PDF summary read),
Chernozhukov-Hong-Tamer 2007, Andrews-Soares 2010, Kaido-Molinari-Stoye 2019, Stoye 2009, Kreider-Pepper 2007,
Blair-Imai-Zhou 2015, Warner 1965, Chaudhuri-Christofides 2007, all books, Siepe 2024, Boulesteix 2013/2017,
Steegen 2016, Simonsohn 2020, Cinelli-Hazlett 2020, Mathur-VanderWeele 2019, Tourangeau-Yan, Krumpal.
Handbook of Statistics vol 34 not found in OpenAlex. No full texts of books read.
