# List-experiment field graph

Corpus: 861 works (catalog 70, claimed 29, done 11, duplicate 30, open 659, skipped 53, unscreened 9). Records: 40 (37 full, 3 light).

Read so far: core 8 of 20, methods 29 of 82, applied 3 of 650.

Results: 168. Lists: 63; with public microdata or count tables: 15.

## Leads by rule

- F1 untried relaxation pair: 19
- F2 design transfer: 76
- F2 estimand transfer: 38
- F4 rejected but assumed: 3
- F5 checkable claim: 24

## Top leads

- 25.4 `F4|LA.no_design_effect` No design effect is rejected in 13 lists but still assumed by the estimators used (28 papers; open)
- 23.4 `F4|LA.no_liars` No liars is rejected in 11 lists but still assumed by the estimators used (28 papers; open)
- 6.0 `F1|LQ.prevalence|liars+response_error` Population prevalence of the sensitive trait: relax strategic misreporting of the sensitive item under the list and nonstrategic error in the reported count together (6 papers; open)
- 6.0 `F1|LQ.prevalence|liars+sampling` Population prevalence of the sensitive trait: relax strategic misreporting of the sensitive item under the list and sampling and dependence together (6 papers; open)
- 5.0 `F1|LQ.prevalence|liars+randomization` Population prevalence of the sensitive trait: relax strategic misreporting of the sensitive item under the list and arm assignment together (5 papers; open)
- 5.0 `F1|LQ.prevalence|response_error+sampling` Population prevalence of the sensitive trait: relax nonstrategic error in the reported count and sampling and dependence together (5 papers; open)
- 4.0 `F1|LQ.prevalence|design_effect+liars` Population prevalence of the sensitive trait: relax design effect (adding the sensitive item changes control answers) and strategic misreporting of the sensitive item under the list together (4 papers; open)
- 4.0 `F1|LQ.prevalence|design_effect+sampling` Population prevalence of the sensitive trait: relax design effect (adding the sensitive item changes control answers) and sampling and dependence together (4 papers; open)
- 4.0 `F1|LQ.prevalence|randomization+sampling` Population prevalence of the sensitive trait: relax arm assignment and sampling and dependence together (4 papers; open)
- 3.0 `F1|LQ.misreport_rate|liars+response_error` Share of liars or size of the design effect: relax strategic misreporting of the sensitive item under the list and nonstrategic error in the reported count together (3 papers; open)
- 3.0 `F1|LQ.misreport_rate|liars+sampling` Share of liars or size of the design effect: relax strategic misreporting of the sensitive item under the list and sampling and dependence together (3 papers; open)
- 3.0 `F1|LQ.prevalence|design_effect+response_error` Population prevalence of the sensitive trait: relax design effect (adding the sensitive item changes control answers) and nonstrategic error in the reported count together (3 papers; open)
- 3.0 `F1|LQ.prevalence|randomization+response_error` Population prevalence of the sensitive trait: relax arm assignment and nonstrategic error in the reported count together (3 papers; open)
- 3.0 `F4|LA.dq_list_consistency` Direct admitters answer the list truthfully is rejected in 3 lists but still assumed by the estimators used (2 papers; open)
- 2.0 `F1|LQ.coefficients|design_effect+response_error` Coefficients of a model for the sensitive trait given covariates: relax design effect (adding the sensitive item changes control answers) and nonstrategic error in the reported count together (2 papers; open)
- 2.0 `F1|LQ.coefficients|liars+response_error` Coefficients of a model for the sensitive trait given covariates: relax strategic misreporting of the sensitive item under the list and nonstrategic error in the reported count together (2 papers; open)
- 2.0 `F1|LQ.misreport_rate|response_error+sampling` Share of liars or size of the design effect: relax nonstrategic error in the reported count and sampling and dependence together (2 papers; open)
- 2.0 `F1|LQ.prevalence|design_effect+randomization` Population prevalence of the sensitive trait: relax design effect (adding the sensitive item changes control answers) and arm assignment together (2 papers; open)
- 2.0 `F1|LQ.subgroup_prevalence|design_effect+response_error` Prevalence in subgroups or small areas: relax design effect (adding the sensitive item changes control answers) and nonstrategic error in the reported count together (2 papers; open)
- 2.0 `F1|LQ.subgroup_prevalence|liars+response_error` Prevalence in subgroups or small areas: relax strategic misreporting of the sensitive item under the list and nonstrategic error in the reported count together (2 papers; open)
- 1.6 `F2|design|LD.combined_indirect|LQ.coefficients|control_model=none` Coefficients of a model for the sensitive trait given covariates for list combined with another indirect method under model for the control count at dropped (2 papers; open)
- 1.6 `F2|design|LD.repeated|LQ.coefficients|control_model=none` Coefficients of a model for the sensitive trait given covariates for repeated or panel list under model for the control count at dropped (2 papers; open)
- 1.6 `F2|estimand|LD.standard|LQ.joint_prevalence|control_model=none` Joint distribution of several sensitive traits for standard (single) list under model for the control count at dropped (2 papers; open)
- 1.6 `F2|estimand|LD.standard|LQ.trait_as_predictor|control_model=none` Effect of the latent sensitive trait on another outcome for standard (single) list under model for the control count at dropped (2 papers; open)
- 1.6 `F2|estimand|LD.standard|LQ.treatment_effect|control_model=none` Effect of an outer randomized treatment on the sensitive trait for standard (single) list under model for the control count at dropped (2 papers; open)

## Practice in the catalog

Estimators used: LX.dim 43, LX.double_pooled 17, LX.combined_direct 12, LX.ols_interaction 12, LX.ml 10, LX.item_sum 6, LX.ml_flexible 5, LX.bounds 5, LX.bayes 4, LX.dim_weighted 2, LX.nls 2, LX.ml_ceiling_floor 1, LX.listit 1, LX.auxiliary 1

Diagnostics reported (run, either result): LT.design_effect_test 31, LT.ceiling_floor_check 19, LT.balance 18, LT.placebo_split 13, LT.validation 8, LT.power 2

## Grain check against the broad vocabulary

Distinct assumption sets over results: 57 with field terms, 50 after projection to broad terms.

## Record warnings

- le-W2092564267 L2: estimator LX.ml_ceiling_floor is not listed for design LD.multi_sensitive in the profile
- le-W2092564267 L3: estimator LX.ml is not listed for design LD.paired_direct in the profile
- le-W2294293221 L1: estimator LX.dim_weighted is not listed for design LD.listit in the profile
- le-W2294293221 L2: estimator LX.dim_weighted is not listed for design LD.paired_direct in the profile
- le-W2910397683 L1: estimator LX.dim is not listed for design LD.repeated in the profile
- le-W2910397683 L1: estimator LX.double_pooled is not listed for design LD.repeated in the profile
- le-W2910397683 L2: estimator LX.dim is not listed for design LD.repeated in the profile
- le-W2910397683 L2: estimator LX.double_pooled is not listed for design LD.repeated in the profile
- le-W2910397683 L3: estimator LX.dim is not listed for design LD.repeated in the profile
- le-W2910397683 L3: estimator LX.double_pooled is not listed for design LD.repeated in the profile
- le-W2913316735 L1: estimator LX.dim is not listed for design LD.double_list in the profile
- le-W2913316735 L1: estimator LX.bounds is not listed for design LD.double_list in the profile
- le-W3082335168 L1: estimator LX.dim is not listed for design LD.double_list in the profile
- le-W3082335168 L1: estimator LX.ols_interaction is not listed for design LD.double_list in the profile
- le-W3082335168 L2: estimator LX.dim is not listed for design LD.double_list in the profile
- le-W3082335168 L2: estimator LX.ols_interaction is not listed for design LD.double_list in the profile
- le-W3215582806 L1: estimator LX.dim is not listed for design LD.combined_indirect in the profile
- le-W3215582806 L2: estimator LX.dim is not listed for design LD.combined_indirect in the profile
- le-W4386833686 L1: estimator LX.dim is not listed for design LD.double_list in the profile
- le-W4386833686 L2: estimator LX.dim is not listed for design LD.double_list in the profile
- le-W4394916715 L1: estimator LX.dim is not listed for design LD.double_list in the profile
- le-W4394916715 L1: estimator LX.ols_interaction is not listed for design LD.double_list in the profile
- le-W4394916715 L2: estimator LX.dim is not listed for design LD.double_list in the profile
- le-W4394916715 L2: estimator LX.ols_interaction is not listed for design LD.double_list in the profile
- le-W4395674487 L1: estimator LX.bayes is not listed for design LD.item_sum in the profile
- le-W4407558319 L1: estimator LX.ols_interaction is not listed for design LD.double_list in the profile
- le-W4407558319 L1: estimator LX.bounds is not listed for design LD.double_list in the profile
- le-W4407558319 L1: estimator LX.ml_flexible is not listed for design LD.double_list in the profile
- le-W4407558319 L2: estimator LX.ols_interaction is not listed for design LD.double_list in the profile
- le-W4407558319 L2: estimator LX.bounds is not listed for design LD.double_list in the profile
- le-W4407558319 L2: estimator LX.ml_flexible is not listed for design LD.double_list in the profile
- le-W4407558319 L3: estimator LX.ols_interaction is not listed for design LD.double_list in the profile
- le-W4407558319 L3: estimator LX.bounds is not listed for design LD.double_list in the profile
- le-W4407558319 L3: estimator LX.ml_flexible is not listed for design LD.double_list in the profile
- le-W4407558319 L4: estimator LX.ols_interaction is not listed for design LD.double_list in the profile
- le-W4407558319 L4: estimator LX.bounds is not listed for design LD.double_list in the profile
- le-W4407558319 L4: estimator LX.ml_flexible is not listed for design LD.double_list in the profile
- le-W654777745 L1: estimator LX.dim is not listed for design LD.double_list in the profile
- le-W654777745 L2: estimator LX.dim is not listed for design LD.double_list in the profile
- le-W654777745 L3: estimator LX.ols_interaction is not listed for design LD.item_sum in the profile
- le-W654777745 L4: estimator LX.ols_interaction is not listed for design LD.item_sum in the profile
- le-W7124448000 L1: estimator LX.bayes is not listed for design LD.paired_direct in the profile
- le-W7124448000 L1: estimator LX.auxiliary is not listed for design LD.paired_direct in the profile
- le-W7216671835 L1: estimator LX.nls is not listed for design LD.double_list in the profile
- le-W7241984361 L1: estimator LX.bayes is not listed for design LD.double_list in the profile
