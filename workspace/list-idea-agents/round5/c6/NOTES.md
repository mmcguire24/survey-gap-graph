# c6 (round 5, angle: out of the box) - notes

This run picked up an earlier run of c6 that stopped at a usage limit. That run left `scripts/selfinc_sim.py` and
five run stamps. I kept its line of work: randomized self-inclusion in a network scale-up question. One final,
self-contained run per idea supplies every number in ideas.json:
- C6-1: `scripts/selfinc_v2.py`, run `20261214T022803291368Z-717a8ceb`
- C6-2: `scripts/selfinc_mixing.py`, run `20261214T022933476126Z-30c3cf53`
- `scripts/make_ideas.py` writes ideas.json. Lint: 0 errors, 0 warnings.

## What I tried (including dropped lines)
1. Earlier runs (selfinc_sim.py):
   - `f272f924`: delta-method CI for tau = E[A]/E[dZ]. It under-covered (0.80-0.85) because the ratio's
     denominator is often near zero. That null DGM was also wrong: concealer visibility stayed at 0.4 when tau_holder
     was 1, so the true tau was 0.76.
   - `2468c4a9`: fixed both problems and switched to a Fieller interval, which covers 0.97-0.98 (conservative).
   - `6f4e9713` (failed with a broken pipe, then rerun): added Lin adjustment on d and d^2.
   - `5baf7c4a`: added a closed-form RSE, which matches the simulation (0.74 simulated vs 0.75 closed form at n = 2000).
2. Final C6-1 run: adds the "ratio method" comparator (scale-up / indirect prevalence). It converges to tau*delta,
   not tau. The run also adds a privacy check: with homophily the contacts are positively associated "control items",
   and the largest likelihood ratio is 19-21, against 4.9 with no homophily.
3. C6-2: the second factorial moment identifies E[AZ], which gives a homophily index for a hidden trait. Things found
   in the run, reported as headlines rather than dropped:
   - The index does not depend on visibility only when an alter's visibility is unrelated to that alter's own share of
     holder ties. Network-tied concealment breaks this.
   - Ego-dependent transmission biases the index.
   - The direct-report comparator is a valid test under random concealment and about 6 times more precise. Its weak
     points are attenuation of the magnitude and network-tied concealment.
4. Considered and dropped (not simulated):
   - An LLM or agent elicitation analogue. It cannot be shown computationally without a model to query.
   - Learning-from-label-proportions and additive-noise data releases. These relabel known mechanisms or overlap
     B3-1 and PRIV3/PRIV4.
   - Group testing. Already in the imported mechanisms and B3-1.
   - An audit of a sensitive attribute in an organisation's reported totals. No specific result beyond the list
     difference in means.

## Held-out question
Both ideas keep "no design effect" (self-inclusion does not change the reported alter count) and truthful ego
inclusion. The only misreporting modelled is of other people's traits: transmission of alters' status, and
concealment in the comparator's direct question. Neither is combined with a design effect. No DGM or test allows an
aggregation-induced shift together with misreporting, so I did not stop any line for this reason.

A possible next step: check the no-design-effect assumption of the self-inclusion wording with a placebo trait of
known prevalence, holding no liars. I list it only as a lead.

## Closest known work I saw
- Feehan and Salganik 2016, generalized scale-up: visibility comes from a sample of the hidden population.
- Salganik et al. 2011, game of contacts.
- The review of visibility-factor methods (PMC6280069). Its "comparison with crosswise/proxy/multiplier" ratio is
  my ratio-method comparator.
- Jing et al. 2018 (randomized response combined with scale-up). Seen only as a citation in the Lubbers, Volker and
  Bojanowski 2026 special-issue introduction; not read.
- For mixing:
  - DiPrete et al. 2011 and McCormick, Salganik and Zheng 2010 (non-random mixing from aggregated relational data,
    with ego groups observed).
  - Krivitsky and Morris 2017 (egocentric mixing).
- On the list side, the joint law of trait and control count is identified (LE.ei1.r_identified_under_bi), so the
  factorial-moment identity is not new for lists.

## Limits and what I could not check
- No real data. The seed respondent files are standard lists, not network questions.
- No published number was reproduced. The estimators are a difference in means, Fieller and a delta method, checked
  against exact finite-population estimands (handshake check = 0 in each DGM).
- Assumptions taken as given: degree measured without error, a symmetric tie definition shared by d and the count
  question, and a sampling frame equal to the population.
- Lin adjustment improves the RSE but its test size reached 0.07 at n = 20000 (C6-1, 400 reps). The unadjusted
  statistics are the primary ones.
