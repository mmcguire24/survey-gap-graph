# Refuter report: "Two crossed list experiments identify the joint prevalence of two sensitive traits"

Scope: paper.md (the master). I re-derived Theorem 1, the generating-function view and Propositions 2 to 4, and ran a Python check of Proposition 2. I checked every number in Sections 3 to 8 against the saved results and checked the reference list against OpenAlex. I edited no existing file. The {{...}} placeholders in Section 6.4 were ignored.

**Overall.** The core mathematics is correct. Theorem 1, the moment and centred forms, the Kronecker map, the s = u formula with its factor 1/2, all four rows of Proposition 2, Proposition 3 and Proposition 4 all check out. The bound "at most J_A J_B times the share who shift on both" is valid even when counts shift by more than one item, because |dY_A| ≤ J_A and |dY_B| ≤ J_B. Almost every number matches its file. The problems are mostly about wording, missing disclosures and the bibliography. I found no error that changes a main result.

---

## MAJOR

**M1. Section 7, "Control-list variance is the main lever (simulate_lowvar.py) … With control counts held near J/2 (variance about 0.2 instead of 1.2 …)"**
- *Problem:* The low-variance run changes more than the variance. simulate_lowvar.py draws each control count as 2 + e, independently across lists and independently of the traits. The main DGP instead has a shared factor that is correlated 0.3 with both traits. So the comparison mixes lower variance with the removal of control-trait and cross-list dependence. The low-variance run also uses 1,000 replications rather than 2,000, and the paper does not say so. The claim that the noise "scales roughly with the product of the two control-count variances" is stated without a derivation. It is exact only for centred counts that are independent of each other and of the traits.
- *Evidence:* simulate_lowvar.py, lines 1–3 and 16–17 (`ya = 2 + rng.choice(...)`, "independent across lists"); simulate_lowvar_results.json shows reps = 1000.
- *Fix:* Describe the run accurately: "control counts 2 + e with e in {−1, 0, 1} at probabilities (0.1, 0.8, 0.1), independent of each other and of the traits (1,000 replications)". Weaken "is the main lever" to "lower control-count variance (and, in this run, no control–trait dependence) reduces the SD to 0.013". Either label the scaling sentence as a heuristic or give Var((Y_A−μ_A)(Y_B−μ_B)) = Var Y_A · Var Y_B under independence. A cleaner alternative is to rerun with the main DGP's shared factor kept and only the item probabilities changed.

**M2. Section 8, Checks, "Cross-list spillover: of 40 tests per wave … None survives a Bonferroni correction, and the hits do not repeat across waves."**
- *Problem:* The paper reports the pooled sample as a headline result (abstract, table, p = 0.25) but leaves out the pooled spillover tests. In the pooled data, 5 of 40 tests have p < 0.05, and the smallest (p = 0.001, chi-square) survives Bonferroni at 0.04. NOTES describes it as a change in distribution shape with a mean shift of only −0.02, carried by the original-wave list-3 hits. Leaving it out overstates how clean A4 looks for the pooled estimate.
- *Evidence:* real-2x2/NOTES.md, section "Replication wave and pooled waves": "Pooled: 5 of 40, smallest p 0.001 (chi-square; Bonferroni 0.04, a distribution-shape difference with a mean shift of only -0.02)".
- *Fix:* Add: "In the pooled sample, 5 of 40 tests have p < 0.05; the smallest (p = 0.001, chi-square on the distribution; Bonferroni 0.04) reflects a change in shape with a mean shift of −0.02 and is driven by the original-wave hits involving the Spanish-speaking list."

---

## MINOR: mathematics and statements

**m1. Section 4, below the bounds table, "All sign identifications by S, O and M come from the two extreme couplings; at the three moderate couplings they sign 1, 0 and 0 of 270 pairs."**
- *Problem:* The sentence contradicts itself and miscounts. S signs one population at r = +0.5, so not all identifications come from the extreme couplings. "270" is 2 × 135, the two moderate couplings with non-zero association (r = ±0.5). It is not three couplings; at r = 0 the association is zero.
- *Evidence:* Recomputed from round3/a1/results/20261213T175003155791Z-618b8203/factorial_results.json. Sign identified by coupling: S {−1: 8, +1: 28, +0.5: 1}; O {−1: 23, +1: 39}; M {−1: 65, +1: 55}. Totals 37, 62 and 120 match the table.
- *Fix:* "All but one of the sign identifications by S, O and M come from the two extreme couplings; at the two moderate couplings with non-zero association (r = ±0.5) S, O and M sign 1, 0 and 0 of 270 populations."

**m2. Section 4, "17 published single lists … (135 pairs)".**
- *Problem:* 17 lists give C(17,2) = 136 pairs. One pair, AALL1–AALL2 (same study), is excluded without explanation.
- *Fix:* Add "(pairs from the same study excluded, leaving 135)", or whatever the actual rule is. Also label the "Width as share of Fréchet" column as the median of the per-population ratios.

**m3. Section 3, "A compact view", "It is invertible over finite power series".**
- *Problem:* The determinant is (s−1)²(u−1)², which is not a unit in the polynomial ring. The map is injective on polynomial tables, and the inverse exists only over formal power series or rational functions.
- *Fix:* "It is injective on finite tables (its inverse exists over formal power series), and the inverse gives …".

**m4. Section 4, Proposition 2 proof, "each row is a column of the inverse of the Kronecker map, multiplied by (1 − s)(1 − u)".**
- *Problem:* Correct only up to sign and the monomial s^a u^b. The CC and TT rows carry a sign flip. My Python check confirms that each row is invisible in the three other cells, visible in the omitted cell, adds zero to both (Y, Z) margins and adds +e to P11.
- *Fix:* "… multiplied by ±s^a u^b (1 − s)(1 − u)".

**m5. Section 4, Proposition 3, "they are narrower when the control counts are informative about the traits".**
- *Problem:* This is not an "if". The upper bound equals min(π_A, π_B) whenever r ≥ c, or r ≤ c, at every (a, b). The lower bound is unchanged when r + c − n has the same sign everywhere. Both can hold while the control counts are informative.
- *Fix:* "… and strictly narrower unless r − c, and r + c − n, each keep one sign across (a, b)."

**m6. Section 5, Proposition 4, "Under A1 to A3 without A4".**
- *Problem:* A1 is stated for (Y_A, Z_A, Y_B, Z_B). Without A4 the proof needs randomization to hold for the potential outcomes (Y_A(0), Y_A(1), Y_B(0), Y_B(1), Z_A, Z_B).
- *Fix:* Add "where A1 is read with (Y_A(0), Y_A(1), Y_B(0), Y_B(1)) in place of (Y_A, Y_B)".

Point 1, that the layer P(Y_A = a, Z_A = 1, Z_B = 1) is identified under one-way spillover, is correct. I re-derived it: summing the CDF contrast over b gives the interaction contrast of 1{R_A ≤ a}(J_B + 1 − R_B), and the Y_B(t_A) terms cancel within each arm of A. A one-line proof would help.

**m7. Section 6.1, "Under the model the interaction contrasts of mean R_A and of mean R_B are zero, also under the spillover of Section 5. So [cv estimator] is unbiased for any fixed beta".**
- *Problem:* The zero contrasts do hold under spillover (checked). The result is that the control-variate estimator has the same expectation as the plug-in, which is P11 + E[dY_A dY_B]. Read quickly, the sentence suggests it is unbiased for P11 under spillover. Unbiasedness also holds only for fixed beta and fixed cell sizes; with a data-chosen beta it is approximate.
- *Fix:* "… is unbiased for the contrast of Theorem 1 (P11 under A4, P11 + E[dY_A dY_B] under spillover) for any fixed beta, conditional on the cell sizes."

**m8. Section 6.1, "the variance is the HC2 variance of that coefficient".**
- *Problem:* True for the saturated regression only if σ̂²_c is the within-cell variance with divisor n_c − 1.
- *Fix:* State the divisor.

**m9. Section 6.3, "The estimator is consistent".**
- *Problem:* Stated but not proved or cited. It follows from identification (Theorem 1), the linear injective map from p to the cell probabilities, and a compact parameter set (Wald-type argument).
- *Fix:* Add that one-line justification, or "consistency follows from …".

**m10. Section 6.4, "for fixed pi_A = s".**
- *Problem:* s is already the generating-function argument in Section 3.
- *Fix:* Use another symbol, for example q.

**m11. Section 8, "Identification on fitted populations … For the pooled prejudice pair the identified intervals … against Fréchet bounds [0, 0.149]".**
- *Problem:* These "fitted populations" are weighted-L1 projections onto the model. They are not the NPMLE fits in the results table. The pooled projection has π_A = 0.152, π_B = 0.149 and P11 = 0.0489, while the NPMLE has π_A = 0.121 and π_B = 0.158. A reader who takes min(0.121, 0.158) gets Fréchet [0, 0.121] and will see a mismatch.
- *Evidence:* results/20261213T203530032309Z-7fbdbd42/acg15_results.json, pair 3-4, "fitted": piA 0.1517, piB 0.1494.
- *Fix:* "Treating the weighted-L1 projection of the four cell tables onto the model as the truth …"

**m12. Section 6.3, "biased upward by 0.03 to 0.05 at n = 1,014".**
- *Problem:* The observed range at n = 1,014 is 0.044 to 0.053 across T0, T1 and T2 and both marginals. At n = 2,026 it is 0.027 to 0.035, so "0.03" is fine there.
- *Evidence:* inference/coverage_results.json, summary: piA/piB bias T1 0.046/0.053, T2 0.048/0.045, T0 0.049/0.044.
- *Fix:* "by 0.04 to 0.05 at n = 1,014 and by about 0.03 at n = 2,026".

**m13. Replication files paragraph, "The synthetic bound comparisons and the per-pair checks in Section 8 come from separate scripts, acg15_factorial.py and amj13_designs.py."**
- *Problem:* The Section 4 table and Section 5 point 3 come from round3/a1/factorial_id.py (factorial_results.json). acg15_factorial.py produces the per-pair Aronow checks and imports factorial_id.py.
- *Fix:* "The synthetic bound comparisons (Section 4, Section 5 point 3) come from factorial_id.py; the per-pair checks in Section 8 from acg15_factorial.py and amj13_designs.py."

**m14. Section 9 table, "Javaid et al. 2017 … one treatment assignment per respondent".**
- *Problem:* The working notes record one assignment per household for Javaid et al.
- *Fix:* "per respondent (per household in Javaid et al.)".

**m15. Section 1, "Four decades of applications (Blair, Coppock and Moor 2020)".**
- *Problem:* The cited meta-analysis covers "30 years of list experiments" (its title).
- *Fix:* "Three decades of applications (Blair, Coppock and Moor 2020)", or keep "four decades" and cite Raghavarao and Federer and Miller for the start date.

**m16. Section 5 and Section 9, Diaz (2023) "carryover between lists".**
- *Problem:* Diaz's abstract describes tests for strategic misreporting caused by violations of the identification assumptions. I could not confirm from the abstract that carryover between lists is discussed.
- *Fix:* Check the full text (open access, doi:10.1017/xps.2023.24) and drop "carryover" if it is not there.

---

## NUMBERS CHECKED AND CORRECT (no action)

- **Section 3 to 5 identity checks.** 9e-15 (8.5e-15 saved); 6e-16; 1e-15 (9.99e-16). Section 4 table: median widths 0.134 / 0.159 / 0.163 / 0.204; ratios 71% / 77% / 84%; signs 120 / 37 / 62 of 540.
- **Section 5.** Point 3: median 0.0116 → 0.012, range 0.0007 to 0.069, 56 populations, ratio 0.296 → 0.30, minimum 0.111 = 1/9. Point 2: one-way bias 0.0007 → 0.001; two-way bias 0.063 vs 0.077; MC SE 0.012.
- **Section 7.** All SDs in the table (direct-question SD 0.00455 → 0.005 is fine). Bias below 0.013 (max 0.0122). Coverage 0.937 to 0.9585 → "0.94 to 0.96". Power: 829,897 / 93,482 / 40,342 / 3,755 / 4,642. P11 = 0.115, association 0.055.
- **Section 6.3.** Every table cell (T1 n = 2,026 bias −0.0035014 → −0.004 is correct). P11 coverage 0.22–0.23 and 0.81–0.85. Large-n bias 0.024 / 0.016 / 0.0087. Section 6.4 SD 0.0195 / 0.0123 / 0.0068.
- **Section 8.** Results table (estimates, profile CIs, p = 0.156 / 0.109 / 0.253, chi-square p 0.165 / 0.168 / 0.173, centred moments, direct questions); B = 999; plug-in SE 0.25–0.37. Spanish-gap paragraph (0.089 (0.057), −0.009 / −0.001, 0.108, 0.112, LR 0.13, p = 0.72, CI 0.026–0.215, 0.177 / 0.129 / 0.140 / 0.194, replication wave 0.071 / 0.105). GOF 0.06–0.98, 0.98, 0.09, 0.47. Blair-Imai p ≥ 0.85 (the minimum is list 4 in the replication wave). Spillover counts and smallest p (0.005, 0.008). Balance p = 0.007 / 0.07. S/O/M intervals and 1.4%. 219 to 278 per cell. AMJ: 0.062 (0.036), 0.017 (0.003 to 0.023), GOF 0.54.
- **Karlan-Zinman.** 58 / 77 / 59 / 66 = 260; N = 750 with 364/386 and 392/358; marginals 0.340 and 0.228. All match the working notes. Thirteen abstract-only works plus eight read in full = 21, matching the notes.

---

## CITATIONS (verified with OpenAlex)

| Entry | Problem | Correct form |
|---|---|---|
| Agüero and Frisancho (2021) | No pages. Volume 70 is the 2022 volume; the article was online in Feb 2021 | Economic Development and Cultural Change 70(4): 1565–1590, doi:10.1086/714008. Either cite as 2022 (online 2021) and change the in-text year, or keep 2021 and add "(online)". |
| Aksoy, Carpenter and Sansone (2024) | No volume or pages | Management Science, doi:10.1287/mnsc.2023.02567. OpenAlex gives no volume or issue; take them from the publisher page. |
| **An, W. and Liu, J. (2020)** | Wrong initials, no title | **An, Y. and Liu, P. (2020). Eliciting information from sensitive survey questions. Working paper, SSRN 3685581, doi:10.2139/ssrn.3685581; arXiv:2009.01430.** (Yonghong An, Texas A&M; Pengfei Liu, U. Rhode Island. Cites Karlan and Zinman, OpenAlex W3124530039; no journal version found in OpenAlex.) |
| Bertelli et al. (2025) | No volume or article number | Journal of Development Economics 176: 103479, doi:10.1016/j.jdeveco.2025.103479 |
| **Chou, Imai and Rosenfeld (2017)** | The year is the online date | Sociological Methods & Research 49(2): 418–454 (2020; online 2017), doi:10.1177/0049124117729711. Use 2020 in the list and in Section 9. |
| Christofides (2005) | No issue | Metrika 62(1): 53–63, doi:10.1007/s001840400355 |
| Chuang et al. (2021) | Correct (online Nov 2020, vol. 148 dated 2021) | 148: 102582, doi:10.1016/j.jdeveco.2020.102582 |
| Diaz (2023) | No volume or pages | Journal of Experimental Political Science 11(2): 162–174 (online 2023), doi:10.1017/xps.2023.24 |
| **Gutiérrez, I. and Rubli, A. (2023)** | Wrong first initial, no title | **Gutiérrez, E. and Rubli, A. (2023). Challenges for measuring the LGBT+ population and homophobia in Mexico. Inter-American Development Bank, doi:10.18235/0004747** (Emilio Gutiérrez Fernández, ITAM; cites Karlan and Zinman, OpenAlex W4321615830). The same authors' Labour Economics article (2023, doi:10.1016/j.labeco.2023.102500) also cites Karlan and Zinman; make sure the IDB report is the one that was read. |
| Listo, Muñoz and Sansone (2026) | No volume or article number | Journal of Economic Behavior & Organization 249: 107692, doi:10.1016/j.jebo.2026.107692 |
| **Naatjes, M., Sedory and Singh (2023)** | Wrong first initial, no volume or pages | **Naatjes, D.** (Daryan), Sedory, S. A. and Singh, S. (2023). International Statistical Review 91(3): 511–534, doi:10.1111/insr.12555 |
| Xu, Sedory and Singh (2021) | No volume or pages | Biometrical Journal 63(8): 1688–1705, doi:10.1002/bimj.202000395 |
| Ahlquist (2018) | Correct: print 26(1): 34–53 (2018), online Dec 2017 | doi:10.1017/pan.2017.31. The Dataverse archive (doi:10.7910/DVN/ELHTWJ) is dated 2017 in NOTES; cite the dataset separately as a data reference. |
| Glynn (2013) | Correct | 77(S1): 159–172, doi:10.1093/poq/nfs070 |
| Karlan and Zinman (2012) | Correct (online 2011) | 98(1): 71–75, doi:10.1016/j.jdeveco.2011.08.006 |
| Lee, Sedory and Singh (2013) | Correct (online 2012) | 83(1): 399–409, doi:10.1016/j.spl.2012.10.004 |
| Aronow et al. 2015; Blair, Coppock and Moor 2020; Blair and Imai 2012; Fox and Tracy 1984; Imai 2011; Imai, Park and Greene 2015; Javaid et al. 2017 (WPS 8044, doi:10.1596/1813-9450-8044); Lépine et al. 2020; Li 2019; Lin 2013; Raghavarao and Federer 1979; Tamhane 1981 | Volume, issue and pages correct | Adding DOIs is recommended |
| Droitcour et al. (1991) | Correct (OpenAlex holds the 2004 Wiley Online reprint, doi:10.1002/9781118150382.ch11) | No change |
| Miller (1984) | Not in OpenAlex (a dissertation); the standard citation as given | No change |

All in-text citations appear in the reference list, and every list entry is cited in the text.

---

## Memory candidates for the main session

None. Everything here comes from the project files and OpenAlex.
