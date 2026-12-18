# Round 6 index (2026-12-14 to 2026-12-18): bigger ideas

Asked for (Marcus, 2026-12-14 18:31): "another round investigating bigger ideas", after rounds 1-5 gave only modest
propositions. Brief: BRIEF.md (round 5 rules plus a goal of theorem-sized results: general characterization,
impossibility or optimality over a whole class, new estimand or design with an identification theorem; written
proof, computational check, honest `size_claim`, home-field search first). Paused 18:33-18:59 Dec 14 for the GitHub
push and handoff guides; then stopped by the weekly usage limit until 18:00 UTC Dec 18. At most 2 agents at a time.

- seed/: known_results.json (341; 1 left out by the guard), prior_work.json (267), records/ (51), profile.json,
  earlier_ideas.json (76 titles, rounds 1-5), mechanisms_map.json (round6_angles d1-d4), data/ (ACCG15, AMJ13).
- sandbox/: copy of round 5's (engine + pipeline).
- d1/ (privacy-information frontier), d2/ (counts over random subsets of K sensitive items), d3/ (strategic
  respondents), d4/ (sensitive outcomes in randomized trials): ideas.json, NOTES.md (proofs; d1 also proof.md),
  scripts/, results/. Lint 0 errors for all four.
- novelty/: restatements.json (blind), restatements_with_known_check.json; pwA/ and pwB/ (verdicts, new_works, NOTES).
- refute/r1 (d1, d2), refute/r2 (d3, d4): verdicts.json, NOTES.md, verdict_numbers.json, work/.
- rerun/: claims.json (12 verdict-changing numbers); A/ (C1-C6) and B/ (C7-C12), own code.
- claims/make_r6.py: writes the LE.r6.* and PM.round6_vs_round5 statements and adds 19 prior works.

| Idea | Agent size | Refuter | Judged size | Prior work A / B | Statement |
|---|---|---|---|---|---|
| d1-1 one-sided extremal channel; known-law list on the frontier iff geometric | proposition | survives | proposition (known in kind) | partly / partly | LE.r6.one_sided_extremal_channel |
| d1-2 unknown masking law learned from a calibration arm keeps 1/4 to 1 of the information, sharp | theorem | survives_cut (2 comparators corrected) | proposition | partly / not found | LE.r6.calibration_quarter_bound |
| D2-1 identification over subset arms; Hamming-ball rule; >= M(K,J) arms; chain-top conjecture | theorem | survives_cut (iff for every law) | proposition + open conjecture | partly / partly | LE.r6.random_subset_identification |
| D3-IC1 truthful answering needs Var(C) >= pi(1-pi)(1-theta)/theta; binomial count law optimal | theorem | survives_cut (equality = count law; corollary 3 restricted) | proposition (borderline) | partly / partly | LE.r6.truthful_variance_frontier |
| d4-1 control-list arms carry zero information on a trial effect; 3.5x sample; bias-aware rule | proposition | survives (one wording corrected) | proposition | partly / partly | LE.r6.trial_control_arms_no_information |

Verdicts: 5/5 survive (2 whole, 3 with cuts); 0 refuted. Re-run: 12 of 12 confirmed. Novelty: 0 outright known.
Size: agents called 3 theorems; refuters and both prior-work agents judged all 5 propositions (each core is a known
tool from another field). Open theorem-sized question: the J > 0 chain-top conjecture (verified to K = 12).
Holdout guard: 0 hits in round 6 files. D3 dropped one early model (control shading in the treatment arm) before
computing, as the held-out rule requires.
Claims: branch claude/project-thread-89j9iv (off claude/project-thread-c6x9cc, which contains round 5's 104001d).
Doc: see the round 6 handoff row in docs/handoff/idea-agents.md.
