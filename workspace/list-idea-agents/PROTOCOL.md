# Idea-agent loop for list experiments (2026-12-13)

Goal: novel, meaningful contributions to list-experiment methodology that expand the field, not only fill
combinations of known assumptions. Each idea is proposed, stated precisely, tested computationally with the LP
engine (or an extension of it), checked against prior work, and tagged:
- fill    : a new combination inside the existing frame (known assumptions, known estimand, known design)
- extend  : a new design, estimand, assumption or test that the frame lacks
- import  : a method from another field (econometrics, randomized response, differential privacy, psychometrics...)

## Engine
`engine/listlp.py` (read its docstring first). Latent types (y0, y1, z, w); observed control y0, treated y1 + (z XOR w).
Assumption classes add linear constraints; `bounds(data, assumptions)` gives sharp [lower, upper] or refuted.
Validated against the M15 joint-bound replication on 32 lists (`engine/validate.py`, all agree to 4 places).
`engine/data/lists.json` has the counts of 32 real lists (keys, J, affirmative, n0, n1; RIS16 has official truth
0.653 NO share; RIS16_yes the YES framing, truth 0.347). Control groups shared within pairs: KCG97_1/KCG97_2,
MPY14_1/MPY14_2, AALL1/AALL2 have identical control counts (same control arm). `engine/data/m15_summary.csv` has
eps_min, bounds etc.

To test an idea that needs more structure (two treatment arms, two lists, a direct question, covariates, waves),
write your own LP extension in your own folder, following the same pattern (latent types, observed margins as
equalities, assumptions as linear constraints, scipy.optimize.linprog method="highs"). Do not edit engine/.

## Every idea must have
1. id, title, angle, tag (fill / extend / import), one-paragraph statement.
2. Precise formal statement: the design or data, the latent types, the constraints, the estimand.
3. Test: a script in your folder that runs it on the real lists where it applies and on simulated data
   (state the data-generating process). Report numbers: does it narrow bounds (by how much), change a conclusion
   (which list, which claim), or get rejected by the data (where)? Negative results count; report them.
4. Prior-work check: 2 to 5 searches (OpenAlex / web), name the closest papers you found and say whether the idea
   is already done, partly done, or not found. Do not claim novelty you did not check.
5. What a paper would claim (one or two sentences), and the main risk.
6. Verdict: survives / weak / dead, with the reason.

## Output
Write `<your folder>/ideas.json` (list of ideas with the fields above, plus "numbers": {...}) and
`<your folder>/NOTES.md`, plus the scripts. Keep everything under /mnt/project-files/list-idea-agents/<your folder>/.
Never write outside it. No git, no repo changes, no pushes. Python with numpy/scipy only.
