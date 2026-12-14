# f1-pairs: F1 relaxation pairs (liars x response error, x randomization, x sampling; design effect x error)

The engine extension is `xlp.py`. It imports `../../engine/listlp.py` and does not edit it. It adds two kinds of response type. Error types are top-biased, uniform and flat, and their trait is free or independent of the error. A stayer flag s marks people who break off when given the sensitive item, with breakoff monotone. `test_xlp.py` checks that it reduces to listlp: no mismatches on 32 lists across 3 assumption sets, and eps_min agrees. Top-biased error is defined on the raw count, so in NO-coded (mirrored) lists it becomes a report of 0 in both arms.

All numbers are population plug-in values with no sampling noise, except in `e1b_sim.py` and `e4_cluster.py`.

## FP1 (extend, survives): symmetric nonstrategic error cannot cause a Blair-Imai rejection, only hide one
- **Proposition.** Suppose every maintained assumption is linear and homogeneous in the type shares, and the error's own (control, treated) report pair is consistent with those assumptions and needs no movers. Then eps_min((1-a)q*+a h) <= (1-a) eps_min(q*), because the LP value is convex in its right-hand side. Top-biased and uniform error (BCI forms, same rate in both arms) meet the condition for Blair-Imai. Uniform error adds positive amounts to every Blair-Imai cell: b(y+1)/((J+1)(J+2)) and b(J+1-y)/((J+1)(J+2)). The condition fails for MIV-type assumptions, which explains the round 1 refute-EI1 finding.
- **32 lists** (`e1_error_no_rescue.py`). There are 15 Blair-Imai rejections. In 0 cases does allowing top error up to 0.10, uniform up to 0.20, or both, lower eps_min (with liars off or free). A fixed share raises it: KCG97_1 goes from 0.0169 to 0.0194 at uniform 0.05.
- **Simulation** (`e1b_sim.py`, n=1000 per arm). A 10% deflation design effect gives population eps_min 0.0055 and a 3.2% rejection rate. Adding 10% uniform error cuts these to 0.0016 and 0.9%, so the error masks the design effect. Top-biased error in the treated arm only gives eps_min 0.016 and 17% rejection at a 5% share, and 0.065 and 99.9% at 10%. So "error" rejections need error that differs by arm, which is a design effect.

## FP2 (fill, survives): liars plus top-biased or uniform error
- **Exact equivalence** (`e5_equivalence.py`, max difference 1e-9). Top-biased error with share at most a and free trait is the same model as:
  - false confessions only at raw ceiling J, share at most a, in YES-coded lists;
  - liars only at the mirrored floor in NO-coded lists.
- **Widths** (`e2_liars_error.py`, at eps_min, median width increase):
  - 10% liars: +0.029;
  - top error up to 3%, free trait: +0.030; independent trait: +0.015;
  - uniform error up to 5%: +0.005;
  - liars and top error together: +0.059. The joint widening equals the sum of the two separate widenings: interaction median 0, max 0.0016.
- **Ceiling liars.** Uncapped ceiling liars widen the interval by 0.039; top error adds exactly a on top.
- **AMJ14.** The lower bounds for the AMJ14 voter-impersonation lists fall from 0.038 and 0.030 to 0.014 and 0.004.
- **Data caps on error.** The top-biased share cannot exceed min(q0[J], q1[J+1]); for GLYNN13 that is 0.1%.
- **Mississippi** (`e2b_ris16.py`). At eps_min, reaching the official NO share of 0.653 needs a liar share of 0.112 of everyone. That falls to 0.102 and 0.091 when top error is allowed up to 0.01 and 0.021. Top error and lying substitute one for one, so a validated misreport rate is liars plus top error.

## FP3 (import, survives): treated-arm breakoff (Lee 2009 sharpened by the LP)
- **Breakoff cannot plausibly explain the rejections** (`e3_attrition.py`).
  - The breakoff share needed to rescue Blair-Imai, r_min, is a median 19 times eps_min. The smallest values are MGJ15_1 at 0.016, AMJ14_2 at 0.064 and AMJ14_1 at 0.071.
  - No list is rescued by r no larger than its arm deficit. AMJ14_1 comes closest: r_min 0.071 against a deficit of 0.049 (z = 0.8).
  - Holder-only breakoff needs the same r.
- **Widening.** Population-prevalence bounds widen by a median:
  - 0.076 at 2% breakoff with free leaver types;
  - 0.058 at 2% with holder-only leavers;
  - 0.123 at 5% with holder-only leavers.
  Liars add almost nothing on top (interaction 0.005).
- **LP against Lee** (`e3b_lee.py`, always-responder prevalence, 17 Blair-Imai-consistent lists). The LP to Lee width ratio is 0.85, 0.75 and 0.70 at r = .02, .05 and .10, and Lee's interval contains the LP's in every case. Lee's lower bound is negative in 2, 5 and 10 of the 32 lists.
- **Simulations** (`e3c_sim.py`).
  - 8% holder breakoff gives a DiM of 0.283 against a population truth of 0.300, with eps_min 0, so the bias is silent. The LP covers the truth.
  - Count-driven breakoff also leaves the truth covered.
  - With non-monotone breakoff (control loses non-holders), the arm sizes reverse and the method reports 0.289 against 0.300, a miss.

## FP4 (fill, weak): liars plus sampling
Identification is just the weighted LP. In a clustered simulation with randomization inside clusters (`e4_cluster.py`, R=150), one-sided 95% percentile coverage is:

| Bootstrap | Lower bound | Upper bound |
|---|---|---|
| iid | 0.90 | 0.93 |
| cluster | 0.89 | 0.93 |

The shortfall is plug-in bias of the LP bounds, not clustering.

## Prior work checked
- Ahlquist 2018 (full text via escholarship): the error rate is not identified, diagnostics miss the error, and top-biased error and ceiling effects push in opposite directions. Its open question asks for bounds of this kind.
- Blair, Chou and Imai 2019: abstract only. NLS is robust, and they propose an ML-vs-NLS misspecification test and ML error models.
- Kuhn and Vivyan 2021: no bounds; they call joint list and direct-question bounds an open problem.
- Diaz 2023: sets error aside.
- Li 2019: abstract only.
- Lee 2009, Kline-Santos 2013, Huber 2012 and Peytchev 2009 are general results; none applies them to list experiments.

None of FP1 to FP3 was found in a short search, but the BCI 2019 full text was not read and should be checked before writing.

## Files
- Engine: `xlp.py`, `test_xlp.py`
- Experiments: `e1_*`, `e1b_*`, `e2_*`, `e2b_*`, `e3_*`, `e3b_*`, `e3c_*`, `e4_*`, `e5_*` (.py and _results.json)
- `make_ideas.py` writes `ideas.json`
