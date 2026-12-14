import json
S = '/mnt/project-files/list-idea-agents/round5/c1/scripts/'
ST = dict(sim_adm='20261213T213647491738Z-429d042d', real_adm='20261213T213653436104Z-e8f3bcca',
          repro='20261213T213234286080Z-de95d4e5', fdir='20261213T213631727892Z-77562b02',
          sim_spill='20261213T213911883932Z-8c611d7f', real_spill='20261213T214433089912Z-62149508',
          spill_theory='20261214T022702357373Z-42b16a89', direction='20261214T022759284195Z-30060e43')
ACCG_SCOPE = ("ACCG 2015 respondent files (seed/data/accg15_main.csv and accg15_replication.csv, loaded with pandas; not in "
              "listdata), both waves, 5 lists each; chosen before looking at results because ACCG is the only seed study with "
              "independent arm draws per list (AMJ uses one draw for all lists)")

def H(**k):
    base = dict(source_reproduced='n/a: computed here', search_bounds='n/a', sided='n/a', closed_form_attempt='n/a', dgp_builds_in=[], tested_assumption=[])
    base.update(k); return base

spill = dict(
 id='c1-SPILL',
 title=('Which cross-list spillover biases the factorial joint-prevalence estimator, and can a valid test see it: only spillover '
        'that needs both lists shown (or hits both lists of the same respondent) biases it; the usual check targets the harmless '
        'one-way form; the exact interaction test has noncentrality rho x (bias in the estimator\'s own SEs), rho 1.03-2.53 on 40 ACCG pairs'),
 tag='extend',
 statement=('Two lists asked of the same respondents with independently randomized arms identify the joint prevalence of the two '
            'traits by the double difference DD of the product of the two counts (LE.r3.factorial_joint_identified). Holding, '
            'within each list, no design effect, no liars and no false confessions when the other list is not shown, write '
            'cross-list spillover as Y_j(a,b) = W_j + a Z_j + b A_j + a b B_j (a own arm, b other arm). Then exactly '
            'E[DD] - P(Z_j=1,Z_k=1) = E[A_j A_k] + E[(W_j+Z_j+A_j) B_k] + E[B_j (W_k+Z_k+A_k)] + E[B_j B_k]. So one-way additive '
            'spillover (A_j only) leaves DD unbiased however large, while it is exactly what the usual check (effect of the other '
            'list\'s arm on this list\'s count) detects; DD is biased only by arm-interaction spillover B or by two-way additive '
            'spillover on the same respondents. Each harmful form has a matching exact randomization test (permute the other '
            'list\'s arm within this list\'s arm): the interaction contrast for B, the pooled contrast for two-way A. When B_j is '
            'independent of the other list\'s count, the interaction test\'s noncentrality equals rho times the bias of DD measured '
            'in DD\'s own standard errors, with rho = SE(DD) / (E[Y_k|T_k=1] SE(int)) >= E[W_k]/E[W_k+Z_k] if the two counts are '
            'independent within assignment cells; for two-way additive spillover the ratio is SE(DD)/SE(pool) (4.2-8.8 on ACCG). '
            'So spillover that matters on the scale of DD\'s own precision is detectable with comparable power, and spillover the '
            'test cannot see moves DD by less than about one of its SEs; the worst case, spillover loading on respondents with '
            'high counts on the other list, lowers rho by E[Y_k|T_k=1]/(J_k+1) (0.53-0.98 on ACCG).'),
 formal=('Proof of the decomposition: Y_jY_k in cell (a,b) is a polynomial in binary a,b; DD = f(1,1)-f(1,0)-f(0,1)+f(0,0) '
         'picks the coefficient of ab after a^2=a, b^2=b, which is Z_jZ_k + A_jA_k + (W_j+Z_j+A_j)B_k + B_j(W_k+Z_k+A_k) + B_jB_k; '
         'randomization of (T_j,T_k) independent of potentials gives the expectation. Ratio lemma: with A=0, B_k=0, B_j independent '
         'of Y_k: bias = E[B_j] E[W_k+Z_k]; the interaction contrast of Y_j has mean E[B_j] and variance sum_ab Var_ab(Y_j)/n_ab; '
         'DD has variance sum_ab Var_ab(Y_jY_k)/n_ab. Hence z_int/(bias/SE_DD) = rho. If Y_j, Y_k are independent within cell ab, '
         'Var(Y_jY_k) = Var Y_j Var Y_k + Var Y_j (E Y_k)^2 + Var Y_k (E Y_j)^2 >= Var_ab(Y_j) E_ab[Y_k]^2 >= Var_ab(Y_j) E[W_k]^2, '
         'so rho >= E[W_k]/E[W_k+Z_k]. For two-way additive A_j,A_k in {0,1}: bias E[A_jA_k] <= E[A_j], and the pooled contrast '
         'has mean E[A_j], so z_pool/(bias/SE_DD) >= SE_DD/SE_pool. Exactness of the permutation tests: under the sharp null '
         'that Y_j does not depend on T_k, T_k is exchangeable within T_j strata because arms are drawn independently.'),
 restatement=('Two binary randomized factors are applied to each unit, each adding a hidden binary trait to its own count '
              'outcome. The joint frequency of the two hidden traits is estimated by the 2x2 interaction contrast of the product '
              'of the two outcomes. We derive the exact bias of this contrast when one factor can also shift the other outcome '
              '(additively, or only when both factors are on), show that the purely additive cross-effect causes no bias while '
              'the conventional cross-effect check is designed to find it, and show that the randomization test of the '
              'interaction-type cross-effect has a standardized signal equal to a computable ratio (1.03 to 2.53 in a real '
              'two-wave survey with five independently randomized factors) times the bias expressed in the estimator\'s own '
              'standard errors. Simulated rejection rates match the normal-theory prediction within 0.03.'),
 headlines=[
  H(value='bias of DD = 0 exactly under one-way additive spillover (closed form, whatever its size), while the usual pooled check rejects with power 0.814 (MC SE 0.012) at s = 0.20 (n = 1000); interaction spillover of s = 0.20 biases DD by 0.384 (9.6 times the true joint prevalence 0.04, 1.0 DD standard errors)',
    estimand='bias of the factorial double-difference estimator of LQ.joint_prevalence under three spillover forms; rejection rate of the usual spillover check',
    denominator='respondents', comparator_at_equal_slack='none: absolute value (bias is exact; power is of the published-practice check at the same alpha 0.05)',
    conditional_on=['LA.randomization (independent draws for the two lists)', 'LA.no_design_effect within each list absent cross exposure', 'LA.no_liars', 'NoFalseConfessions'],
    dgp_builds_in=['LA.randomization', 'LA.no_design_effect within each list absent cross exposure', 'LA.no_liars', 'NoFalseConfessions'],
    tested_assumption=['no cross-list spillover'], search_bounds='s in {0, 0.02, 0.05, 0.10, 0.20}; three spillover forms',
    estimator='identification (closed form, checked by exact enumeration) and exact within-stratum permutation test (B = 499, R = 1000)',
    sampling='with uncertainty', sided='two-sided', scope='simulation, J = 4 both lists, n = 1000, 13 cells (no real lists)',
    closed_form_attempt='closed form E[DD] - E[Z_jZ_k] = E[A_jA_k] + E[(W_j+Z_j+A_j)B_k] + E[B_j(W_k+Z_k+A_k)] + E[B_jB_k]; exact enumeration agrees to 4e-5',
    script=S + 'sim_spill.py (stamp ' + ST['sim_spill'] + '); ' + S + 'spill_theory.py (stamp ' + ST['spill_theory'] + ')'),
  H(value='rho = 1.03 to 2.53 (median 1.45) over 40 of 40 ordered list pairs in ACCG; worst case (spillover loading on high counts of the other list) 0.53 to 0.98; ratio for two-way additive spillover SE(DD)/SE(pool) = 4.2 to 8.8',
    estimand='detectability ratio rho = SE(DD)/(E[Y_k|T_k=1] SE(interaction contrast)): noncentrality of the exact interaction test per unit of DD bias measured in DD standard errors',
    denominator='none', comparator_at_equal_slack='lower bound E[W_k]/E[W_k+Z_k] from the lemma (plug-in 0.72 to 0.97; rho is above it in 40 of 40 pairs)',
    conditional_on=['LA.randomization', 'B_j independent of the other list\'s count (worst case reported without it)'],
    estimator='plug-in from cell sample variances', sampling='point estimate', scope=ACCG_SCOPE + '; 40 of 40 ordered pairs (20 per wave)',
    closed_form_attempt='rho >= E[W_k]/E[W_k+Z_k] under within-cell independence (proved, see formal)',
    script=S + 'spill_theory.py (stamp ' + ST['spill_theory'] + ')'),
  H(value='normal-theory power from the closed form matches the simulated rejection rate within 0.028 in 39 of 39 (cell x test) comparisons; size 0.0525, 0.050, 0.0465 (add, int, pool; R = 2000, MC SE 0.005)',
    estimand='rejection rate of the three exact spillover tests', denominator='none', comparator_at_equal_slack='none: absolute value',
    conditional_on=['LA.randomization', 'LA.no_liars', 'NoFalseConfessions'], dgp_builds_in=['LA.randomization', 'LA.no_liars', 'NoFalseConfessions'],
    tested_assumption=['no cross-list spillover'], search_bounds='13 DGP cells', estimator='exact within-stratum permutation test', sampling='with uncertainty',
    sided='two-sided', scope='simulation only, 13 of 13 cells', closed_form_attempt='noncentralities from exact enumerated cell moments',
    script=S + 'spill_theory.py (stamp ' + ST['spill_theory'] + ')'),
  H(value='0 of 10 receiving lists show spillover after Holm over 10 for each of the three statistics; the interaction statistic is nominal in 2 of 10 (main wave nuclear p 0.028, replication wave Muslim teachers p 0.0088, Holm 0.088)',
    estimand='p-values of the exact max-over-senders permutation tests of no spillover into each list', denominator='none',
    comparator_at_equal_slack='usual pooled check on the same lists and level (0 of 10 nominal)', conditional_on=['LA.randomization'],
    estimator='exact within-stratum permutation test, max |z| over the 4 other lists, B = 4999', sampling='with uncertainty', sided='two-sided',
    scope=ACCG_SCOPE + '; 10 of 10 receiving lists', closed_form_attempt='n/a: test on data',
    script=S + 'real_spill.py (stamp ' + ST['real_spill'] + ')')],
 known_check=('Closest: LE.r3.factorial_joint_identified and earlier idea A1-FACT (round 3: factorial identification; association sign lost at '
              'about 1% spillover, a population statement under one spillover form) and LE.f2t_d.pooled_bias_decomposition (double list, '
              'carry-over bias vs its test). Not found here: the exact decomposition of the double-difference bias by spillover form, the '
              'point that the one-way additive form is harmless yet is what the standard check measures, and the rho detectability ratio. '
              'Literature search (OpenAlex semantic: multiple list experiments spillover) returned general list papers only (Glynn 2013, '
              'Corstange 2009, Ahlquist 2018); none analyses cross-list spillover tests.'),
 ademp=dict(
  aims=('Can a valid test detect cross-list spillover of the size that biases the factorial joint-prevalence estimator? Against the idea: '
        'the interaction test has no power at a spillover that already biases DD by as much as the joint prevalence.'),
  data_generating_mechanisms=('n = 1000, two lists J = 4, W ~ Bin(4, 0.45) each, P(Z_j)=P(Z_k)=0.2, P(both)=0.04, independent 50/50 arms. '
        'S0 null; S-add (other list shown -> share s of W_j<J add 1); S-int (only when both shown); S-bi (other list shown -> same '
        'respondents add 1 on both lists). s in {0.02,0.05,0.10,0.20}. Build in randomization, no within-list design effect absent cross exposure, '
        'no liars, no false confessions.'),
  estimands='exact bias of DD by the closed form and exact enumeration; exact noncentralities; rejection rates.',
  methods=('T_add (other-arm effect among own controls), T_int (interaction contrast), T_pool (usual check), each an exact within-stratum '
           'permutation test (B = 499). Hypotheses tried: (1) original plan, a Le Cam/Neyman-Pearson power ceiling over all tests (dropped before '
           'running: the closed form made the comparison with DD precision more informative); (2) T_pool as the only check (kept as comparator); '
           '(3) rho ratio (added after the simulation, closed form, then checked against simulation and ACCG). Real data: max-|z| over 4 senders, '
           'B = 4999, Holm over 10.'),
  performance_measures='rejection rate with MC SE (R = 1000; 2000 under the null), bias with MC SE vs exact; predicted vs simulated power.'),
 leads=['bias-aware confidence interval for joint prevalence: DD +- z SE + (J_k+1) x upper bound on |E B_j| from the interaction contrast (not computed)',
        'design: randomize list order too, so B can be separated from order effects'],
 builds_on=['LE.r3.factorial_joint_identified', 'LE.r3.factorial_designs_compared', 'A1-FACT'])

dirn = dict(
 id='c1-DIR',
 title=('A single list can reveal an upward design effect, not only a downward one: exact identities for the two Blair-Imai inequality '
        'families, the exchange symmetry between them, and how much movement each direction needs on 31 fielded lists'),
 tag='fill',
 statement=('Holding no liars and no false confessions (design effect relaxed alone), V(0)=W(0), V(1)=W(1)+X. Exactly, '
            'F1(v)-F0(v) = [P(W1<=v)-P(W0<=v)] - P(W1=v, X=1) and F0(v)-F1(v+1) = [P(W0<=v)-P(W1<=v)] - P(W1=v+1, X=0). '
            'A violation of the first family proves net downward crossing of v larger than the treated-potential holders at v; a '
            'violation of the second proves net upward crossing of v larger than the non-holders at v+1. Recoding the item '
            '(X -> 1-X, counts mirrored) exchanges the two families, so neither direction is privileged in the data; what makes '
            'upward effects hard to see is that non-holders are usually the majority. This contradicts the plain wording of '
            'LE.exp2.single_list_detects_deflation_only (which rules out seeing upward movement): an exact J = 2 example has an up-family '
            'violation of 0.10. Each family gives a one-sided directional test (exact Fisher per v, Bonferroni over J). On the 31 '
            'fielded datasets, a uniform one-step shift becomes visible in the population at a median share of 0.63 of respondents '
            'moving up vs 0.09 moving down.'),
 formal=('F1(v) = P(W1+X <= v) = P(W1 <= v-1) + P(W1 = v, X = 0) = P(W1 <= v) - P(W1 = v, X = 1); F0(v) = P(W0 <= v). Subtract for the '
         'first identity; replace v by v+1 for the second: F1(v+1) = P(W1 <= v) + P(W1 = v+1, X = 0). Both bracketed terms are net '
         'crossings (P(W1<=v)-P(W0<=v) is the share crossing down past v minus the share crossing up). Mirror: with V\' = J+1-V, '
         'W\' = J-W, X\' = 1-X the model is preserved and F\'_1(v) - F\'_0(v) maps to F_0(J-1-v) - F_1(J-v), the up family at J-1-v. '
         'Uniform shift by one of a share delta with X independent of W: up visible at v iff delta pi P0(v) > (1-pi)(1-delta_{v+1}) P0(v+1), '
         'down visible iff delta (1-pi) P0(v+1) > pi (1-delta_v) P0(v), symmetric under pi <-> 1-pi.'),
 restatement=('A count outcome is observed in two randomized groups; in one group a hidden binary trait is added to the count, and the '
              'baseline count itself may shift because of the group. We give exact identities showing what each of two families of '
              'stochastic-ordering inequalities between the two groups\' distributions reveals about the direction of the baseline '
              'shift: one family detects downward shifts larger than the trait-holders at a level, the other upward shifts larger than '
              'the non-holders at the next level, and recoding the trait swaps them. In 31 real two-group datasets, a uniform upward '
              'shift must involve a median 63% of units to violate the inequalities, against 9% for a downward shift.'),
 headlines=[
  H(value='an up-family violation of 0.10 in an exact J = 2 example (W(0) = 1 and X = 1 for everyone, 10% move to W(1) = 2); the identities hold to 3e-16 on 2000 random latent laws',
    estimand='population value of max_v [F0(v) - F1(v+1)] (up family) under an upward design effect', denominator='respondents',
    comparator_at_equal_slack='LE.exp2.single_list_detects_deflation_only (states this is impossible)', conditional_on=['LA.no_liars', 'NoFalseConfessions', 'LA.randomization'],
    tested_assumption=['LA.no_design_effect'], estimator='identification', sampling='population', scope='constructed example; identity check on 2000 random latent laws, J = 2..6',
    closed_form_attempt='exact identities proved (see formal)', script=S + 'direction.py (stamp ' + ST['direction'] + ')'),
  H(value='median minimal share for a uniform one-step shift to violate the inequalities: 0.632 moving up vs 0.091 moving down; up needs more in 23 of 31 datasets; of the 8 where up needs less, 7 have counted-item share above 0.5 (mostly NO-coded lists)',
    estimand='smallest share delta of respondents shifted by one (X independent of W) at which the population inequalities fail, per direction',
    denominator='respondents', comparator_at_equal_slack='the same quantity for the opposite direction, same list, same assumptions',
    conditional_on=['LA.no_liars', 'NoFalseConfessions', 'X independent of W', 'control-arm law as W(0) law, difference in means as prevalence (plug-in)'],
    tested_assumption=['LA.no_design_effect'], search_bounds='delta on a grid of step 0.0001 in (0, 1]', estimator='plug-in from aggregate counts (raw coordinates)',
    sampling='point estimate', scope='31 of 31 datasets in listdata.datasets(), raw coordinates', closed_form_attempt='closed-form thresholds in formal; grid search used and agrees',
    script=S + 'direction.py (stamp ' + ST['direction'] + ')'),
  H(value='directional one-sided tests: 0 of 31 down and 0 of 31 up after Holm over 62; nominally 0 down and 1 up (RIS16, NO-coded, p 0.008, Holm 0.50)',
    estimand='p-values of the down-family and up-family tests (exact one-sided Fisher per v, Bonferroni over J)', denominator='none',
    comparator_at_equal_slack='none: absolute value', conditional_on=['LA.no_liars', 'NoFalseConfessions', 'LA.randomization'], tested_assumption=['LA.no_design_effect'],
    estimator='exact one-sided Fisher tests, Bonferroni over J, Holm over 62', sampling='with uncertainty', sided='one-sided',
    scope='31 of 31 datasets in listdata.datasets(), raw coordinates', script=S + 'field_direction.py (stamp ' + ST['fdir'] + ')')],
 known_check=('Blair and Imai 2012 derive the two inequality families and note the test cannot detect all design effects; they do not map '
              'each family to a direction. The stored LE.exp2.single_list_detects_deflation_only says a single list never shows upward '
              'movement; its model is not visible here (it may use mirrored engine coordinates or a restricted shift model). The '
              'identities here show both directions are detectable and the asymmetry is quantitative (prevalence-driven), not structural.'),
 ademp=dict(aims='No simulation: closed-form identities, an exact example, and a population plug-in threshold on fielded lists.',
  data_generating_mechanisms='none simulated; 2000 random Dirichlet latent laws (J = 2..6) only to check the identities numerically; uniform one-step shift model for thresholds',
  estimands='population inequality values; minimal shift share per direction', methods=('identities; grid search for thresholds; exact one-sided Fisher tests on 31 datasets. '
  'Hypotheses: (1) inequality families are directional (kept); (2) up detection impossible (rejected by example); (3) asymmetry driven by prevalence (kept, field plug-in).'),
  performance_measures='numerical identity error; agreement of closed-form and grid thresholds'),
 leads=['directional confidence bounds on the share of respondents moving up or down (one-sided, from the same Fisher tests)'],
 builds_on=['LE.exp2.single_list_detects_deflation_only', 'LT.design_effect_test'])

adm = dict(
 id='c1-ADM',
 title=('Full testable content of a list plus a prior direct question: shift equality among admitters and the Blair-Imai inequalities '
        'among deniers; the denier part adds almost no power, and the distributional admitter test sees mean-preserving design effects '
        'that the published mean test cannot (0.444 vs 0.058)'),
 tag='extend',
 statement=('With the direct question asked before the list, hold no liars, no false confessions, no false admission on the direct question '
            '(D=1 implies X=1) and randomization; relax only the design effect. The sharp testable content of no design effect is then: '
            'law(V-1 | T=1, D=1) = law(V | T=0, D=1) (an equality in the admitter stratum) and the 2J Blair-Imai inequalities within the '
            'denier stratum (plus D independent of T when the direct question follows the list). Aronow et al. 2015 test only the mean of '
            'the first part. A test using the full content has valid size (0.019-0.025), but the denier inequalities add at most 0.186 power '
            'across the 48 simulated alternative cells; the distributional admitter test detects a mean-preserving design effect among admitters (power 0.444 at '
            'n = 1000, P(D) = 0.5, 40% spread) where the mean test has power equal to its size (0.058), while the mean test is stronger against '
            'uniform inflation (0.536 vs 0.410). On ACCG (20 tests), the distributional test rejects once after Holm (main wave, directs first, '
            'nuclear power: p 0.0012, Holm 0.024; mean test p 0.568), not replicated in the other wave (p 0.17).'),
 formal=('Types (W(0), W(1), X, D) with D <= X; observed (V, T, D) with V = W(T) + T X. In D=1, X=1 so V | T=1, D=1 ~ W(1)+1 and V | T=0, D=1 ~ W(0); '
         'no design effect implies the shift equality, and any pair of laws meeting it is reproduced by W(1)=W(0). In D=0, X is free, so the '
         'restrictions are those of a single list, which the Blair-Imai inequalities characterize sharply (any pair of laws meeting them has '
         'a type distribution). The strata share no parameters, so the content is the conjunction. Test sizes: the permutation test is exact '
         'under the equality; each Fisher test is valid for its one-sided composite null; Bonferroni across parts.'),
 restatement=('Units first answer a yes/no question; then a randomized half answer a count that adds the hidden trait. Assuming those who '
              'answered yes truly have the trait and report it in the count, and that the count is otherwise unaffected by the group, '
              'the testable implications are an exact shift between the two groups\' count distributions among yes-answerers and '
              'stochastic-ordering inequalities among no-answerers. A permutation test of the shift and exact tests of the inequalities '
              'are combined; simulation shows the inequality part contributes little power and a distribution-level shift test detects '
              'spread changes a mean comparison misses. Applied to 20 real comparisons, one survives multiplicity correction.'),
 headlines=[
  H(value='power 0.444 (MC SE 0.016) for the admitter-stratum shift-equality permutation test vs 0.058 (MC SE 0.007) for the published mean test, against a mean-preserving spread of 40% of admitters (n = 1000, P(D) = 0.5); against inflation of 20%, 0.410 vs 0.536',
    estimand='rejection rate of tests of LA.no_design_effect', denominator='none', comparator_at_equal_slack='Aronow et al. 2015 Placebo Test I (difference in means among admitters, null 1), same data, same held assumptions, alpha 0.05',
    conditional_on=['LA.no_liars', 'NoFalseConfessions', 'LA.dq_no_false_admission', 'LA.randomization', 'direct question before the list'],
    dgp_builds_in=['LA.no_liars', 'NoFalseConfessions', 'LA.dq_no_false_admission', 'LA.randomization'], tested_assumption=['LA.no_design_effect'],
    search_bounds='n in {500, 1000}; P(D) in {0.1, 0.5}; four alternatives x three sizes', estimator='exact permutation test (B = 999) vs normal two-sided z',
    sampling='with uncertainty', sided='two-sided', scope='simulation only, 52 cells, R = 1000 (2000 under the null)', closed_form_attempt='sharp content derived in closed form; power has no closed form (permutation statistic)',
    script=S + 'sim_adm.py (stamp ' + ST['sim_adm'] + ')'),
  H(value='denier-stratum inequalities reach at most 0.186 power across 48 of 48 alternative cells; size of the full-content test 0.019 to 0.025',
    estimand='rejection rate of the denier-stratum inequality component and of the combined test', denominator='none',
    comparator_at_equal_slack='the pooled Blair-Imai inequality test (ignores the direct answer), same alpha: at most 0.197',
    conditional_on=['LA.no_liars', 'NoFalseConfessions', 'LA.dq_no_false_admission', 'LA.randomization'],
    dgp_builds_in=['LA.no_liars', 'NoFalseConfessions', 'LA.dq_no_false_admission', 'LA.randomization'], tested_assumption=['LA.no_design_effect'],
    search_bounds='48 alternative cells, 4 null cells', estimator='exact one-sided Fisher tests, Bonferroni over 2J, Bonferroni across parts',
    sampling='with uncertainty', sided='one-sided', scope='simulation only, 48 of 48 alternative cells plus 4 null cells', script=S + 'sim_adm.py (stamp ' + ST['sim_adm'] + ')'),
  H(value='1 of 20 ACCG tests rejects after Holm over 20 with the shift test (main wave, directs first, nuclear power: p 0.0012, Holm 0.024; mean test p 0.568); mean test 6 of 20 nominal, 0 of 20 after Holm; not replicated in the other wave (p 0.17)',
    estimand='p-values of tests of LA.no_design_effect with a prior or later direct question', denominator='none',
    comparator_at_equal_slack='Aronow et al. Placebo Test I on the same 20 cells and level', conditional_on=['LA.no_liars', 'NoFalseConfessions', 'LA.dq_no_false_admission', 'LA.randomization'],
    tested_assumption=['LA.no_design_effect'], estimator='exact permutation test (B = 9999), Holm over 20', sampling='with uncertainty', sided='two-sided',
    scope=ACCG_SCOPE.replace('independent arm draws per list (AMJ uses one draw for all lists)', 'direct questions (AMJ has none)') + '; 20 of 20 cells (2 waves x 2 block orders x 5 lists)',
    script=S + 'real_adm.py (stamp ' + ST['real_adm'] + ')'),
  H(value='Aronow et al. 2015 Appendix C Placebo Test I reproduced in 10 of 10 cells within 0.0025 (the replication-wave file)',
    estimand='published estimates, SEs and p-values of Placebo Test I', denominator='none', comparator_at_equal_slack='none: absolute value',
    conditional_on=['as published'], estimator='difference in means among direct admitters, normal p', sampling='with uncertainty', sided='two-sided',
    scope='ACCG replication-wave file, 10 of 10 published cells', source_reproduced='yes, with script',
    script=S + 'reproduce_aronow.py (stamp ' + ST['repro'] + ')')],
 known_check=('Aronow, Coppock, Crawford and Green 2015 (Placebo Test I, mean among admitters; they mention "any valid test of distributional '
              'equality" in words). LE.est3.admitter_calibration_point and LE.lead.dq_consistency_not_needed use the admitter stratum for '
              'estimation, not testing. Not found: the sharp characterization of the full content, the finding that the denier part is nearly '
              'powerless, and the real-data rejection by the distributional test.'),
 ademp=dict(aims=('Does a test using the full testable content have valid size, and where does it gain power over the mean test and the pooled inequality test? '
                  'Against: oversized, or never better than both.'),
  data_generating_mechanisms=('J = 4; admitters all hold; deniers hold with prob 0.2; W ~ Bin(4, p_type), p = 0.55/0.45/0.35. n in {500,1000}, P(D) in {0.1,0.5}. '
        'N0 null; deflation among deniers; inflation of all; mean-preserving spread among admitters; deflation of all. Build in no liars, no false confessions, '
        'no false direct admission, randomization, direct question first.'),
  estimands='rejection probability; exact TV distance of the admitter control-count laws',
  methods=('M1 Aronow mean test; M2 shift-equality permutation; M3 pooled inequalities; M4 full content; M5 denier inequalities; M6 Bonferroni of M1 and M2 '
           '(added after the first run). Dropped: denier part as headline (too weak); reading treated admitters at 0 as a liar bound (stopped, held-out question).'),
  performance_measures='rejection rate with MC SE; R = 1000 (2000 null)'),
 leads=['combine mean and distributional statistics optimally (M6 is a Bonferroni stand-in)'],
 builds_on=['LE.est3.admitter_calibration_point', 'LE.f2t_b.aronow_placebo'])

json.dump(dict(agent='c1', round=5, ideas=[spill, dirn, adm]), open('/mnt/project-files/list-idea-agents/round5/c1/ideas.json', 'w'), indent=1)
