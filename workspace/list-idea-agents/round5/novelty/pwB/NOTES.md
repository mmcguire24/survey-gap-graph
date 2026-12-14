# Prior-work agent B (blind), round 5: notes

Date: 2026-12-14. Inputs read: `novelty/restatements.json` (14 ideas) and `sandbox/fields/list_experiments/pipeline/briefs/prior_work_agent.md`.
Ideas processed in reverse order (C6-2 first, c1-SPILL last). Verdicts are in `verdicts.json`, and every source opened is in `new_works.json`.

## Deviations
- **mechanisms.json is missing.** The brief's folder has only idea_agent.md, prior_work_agent.md and refuter.md, so the must_search entries could not be followed. Mechanism names came from my own knowledge of the list-experiment, randomized-response, IV-testing, NSUM and crossover-trial literatures. I did not look for mechanisms.json anywhere else, as instructed.
- `prior_work/registry.json` and `make_prior_work.py` (brief step 5) were not touched, because I may write only to pwB/. `new_works.json` stands in for the registry.
- The idea agents' own prior-work notes were not opened. Li (2019, relaxing no-liars) came up in one search result and is not used. Following the instruction, I did not search for relaxing the design-effect and no-liars assumptions together.

## Budget
Roughly 3-4 searches per idea, with several searches shared across related ideas (c4-x, c1-SPILL, c1-ADM, c1-DIR). Each idea's queries are listed in its record. About half went to "which paper does this copy" searches: OpenAlex semantic queries written as a description of the mechanism, plus cross-field queries (IV validity, crossover carryover, pretest power, RR for two characteristics, NSUM visibility).

## Overall result
None of the 14 ideas is `known`, and all 14 are `partly_known`. In every case the mechanism is in a named paper, and what differs is the estimand, the design, or a formal test or identity. The closest matches, by idea:
- **C5-ADM:** Aronow et al. 2015, Sec. 4.1, already states the distributional implication and says a distributional test is appropriate. Only the implementation (an exact permutation test), the power study and the reanalysis are added. This is the idea closest to `known`.
- **c2-2:** Ahlquist 2018 already reports the same alien-abduction 2.4% at the maximum count. Blair, Chou & Imai 2019 report the ~6 pp DiM. What is added is the framing as an exact test of the shift-only model and the second-survey analysis.
- **c4-2:** Diaz 2024 has "carryover design effects" in double list experiments. The crossover-trial literature (Grizzle 1965) has first-period-only identification.
- **c2-1:** Riambau & Ostwald (always-false item) plus Kiewiet de Jonge & Nickerson 2014 (near-always-true item) supply both anchors. The three-group ratio estimator, the gap parameter and the allocation result were not found.
- **c3-2:** Blair, Chou & Imai 2019 and Ahlquist 2018 define top-biased and uniform error. Neither identifies error rates by count, and Ahlquist says tools for this are lacking.
- **C6-1 and C6-2:** Feehan & Salganik 2016 has the estimand and the degree-ratio × visibility limit. The randomized self-inclusion design was not found in NSUM/ARD sources, including a 2026 review of 301 studies.
- **c4-3, c4-1, c1-SPILL:** a joint-prevalence estimator from the interaction contrast of the product of two list counts was not found in the list-experiment literature. The analogues are RR for two characteristics (Bourke 1982; Christofides 2005) and centring/regression adjustment (Lin 2013).
- **C5-HYB:** no study puts a list experiment and an RR/crosswise device on the same respondent to test design effects by latent status. Closest are Aronow et al. 2015 (a direct question as the second measure) and Bourke 1982 (inversion).
- **c1-DIR:** Blair & Imai 2012, Sec. 3.1.1, gives only a qualitative power asymmetry. It has no exact per-family conditions and no recoding swap.
- **c3-1:** Chou, Imai & Rosenfeld 2020 use only aggregate truth (A). Individual records of innocuous answers (C) were not found.

## Read-level caveats
- Glynn 2013 (POQ) could not be fetched (publisher error), and its second-moment/covariance content is not verified.
- Kiewiet de Jonge & Nickerson 2014 is known only through Riambau & Ostwald's description.
- Several cross-field anchors (Grizzle, Freeman, Lin, Balke-Pearl, Lipsitch, Borusyak, Christofides) are metadata or abstract only.
