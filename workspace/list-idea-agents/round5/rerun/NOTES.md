# Round 5 second-agent re-run of verdict-changing refuter numbers

Read only round5/ (BRIEF.md, seed/data, sandbox pipeline, c1/c2/c4/c6 ideas and scripts, refute/r1-r4 NOTES,
verdicts, scripts and stored outputs). Nothing else under /mnt/project-files or /home/user was opened.

All code is my own (scripts/), run with `python3 -I` inside runstamp.Run (root = rerun/results); every manifest
verifies clean. I did not re-run the refuters' scripts: they write into their own refute/ folders, which are outside
my write scope. I compared against their stored outputs instead (r1 spill_check.json, r3 r3_indep.json and
amj_ident_full.json, r4 equal_se.json, r2 indep_checks.json). Their stored values match what their NOTES report.

Held-out rule: no model relaxes the design effect and no liars together. Items 1, 3, 4 and 5 vary only cross-list
spillover and keep no design effect within a list, no liars and no false confessions. Item 2 reproduces c2's
reading-A quantity (DE allowed, truthful direct answers) plus a randomization balance check of the direct answer;
it adds no misreporting model. Item 6 keeps self-inclusion truthful and without a design effect; concealment enters
only the direct question, as in C6-2's DGP.

| n | idea | refuter | re-run | verdict |
|---|------|---------|--------|---------|
| 1 | c1-SPILL H1 | int: pooled 0.304 vs interaction 0.306; two-way: 0.80 vs 0.05 | exact z 1.430 vs 1.446 (power 0.299 vs 0.304); MC 0.307 vs 0.311; two-way 0.811 vs 0.048 | confirmed |
| 2 | c2-2 H4 | main list 5 balance z 3.03; direct-first 1 of 6 Holm | z 3.03 (Holm 0.015, Fisher 0.0028); balance 1 of 6 after Holm; gamma 3 of 6 pooled, 1 of 6 direct-first | confirmed |
| 3 | c4-1 H3 | D2 bias -0.094; checks 0.049, 0.052, 0.068 | exact bias -0.0947; exact power 0.050, 0.059, 0.059; MC 0.046, 0.061, 0.060 | confirmed |
| 4 | c4-2 H2 | 11 of 13 identified from all means | 11 of 13 under c4's written model (order-invariant baselines); 3 of 13 once an arm-independent order shift per list is allowed | partly |
| 5 | c4-3 H4 | joint 0.195 > 0.089; logical max 0.077 / 0.063 vs CI tops 0.40 / 0.25 | 0.195 > 0.0888; 0.0768 / 0.0626; my bootstrap tops 0.41 / 0.27 | confirmed |
| 6 | C6-2 H3 | equal SE 0.18 vs 0.10 (n=5000), 0.50 vs 0.17 (n=20000) | normal approx 0.18 vs 0.09, 0.54 vs 0.20; direct simulated at matched SE 0.12, 0.53 | confirmed |

## Caveats worth carrying into the verdicts
- Item 1: under two-way additive spillover, list 1's data have the same law as under one-way additive (harmless)
  spillover. So "only the pooled check works" means it rejects in both cases. One list cannot tell the harmful case
  from the harmless one; you need checks on both lists. The r1 point (the interaction test has no advantage) stands.
- Item 2: the direct-first gamma estimates keep their sign (main list 5 -0.46, replication list 2 -0.27). Going from
  3 of 6 to 1 of 6 is partly lost power (half the sample). The finding that cuts c2's headline is the post-treatment
  direct answer (main list 5, Holm 0.015), not "gamma is zero".
- Item 3: the refuter's pooled vs interaction gap (0.052 vs 0.068) is Monte Carlo noise. In D2 the two checks have
  identical noncentrality.
- Item 4: the extra identification comes entirely from comparing control-count levels across the two block orders.
  It is valid under c4's model as written, where c_k0 is not indexed by order. But it fails if being asked after the
  other block shifts control counts by itself, a pure order effect that DiMs remove. Then the count is c4's 3 of 13.
  Under R2 the counts are 1 (DiMs), 9 (levels) and 1 (levels plus order shift) of 13.
- Item 5: the logical limits are plug-in, because p3 and p4 are estimated. The replication joint (0.065) is inside
  min(p3, p4) = 0.071. Only the main-wave point estimate is out of range, as the refuter stated.
- Item 6: my network is a fresh draw of the same DGP, not c6's network. When I simulate the direct test at the
  sample size that matches the self-inclusion SE (n_d 195), I get 0.12 at n=5000, below the normal approximation
  (0.18). At n=20000 the direct test is still about 2.5 times as oversized (0.53 vs 0.22).

## Files
scripts/common.py, item1_spill.py, item2_accg_gamma.py, item3_c4_d2.py, item4_amj_ident.py, item5_accg_joint.py,
item6_c6_equal_se.py; results/<stamp>/item*.json; results.json.
