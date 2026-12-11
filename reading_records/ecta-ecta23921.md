---
paper_id: ecta-ecta23921
doi: 10.3982/ecta23921
title: Coalitions in Repeated Games
authors: ["S. Nageeb Ali", "Ce Liu"]
journal: Econometrica
date: 2026-11
source_url: https://arxiv.org/pdf/1906.00280
source_version: arXiv preprint v4 (submitted version, dated April 6, 2026, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 to 4 are not readable (embedded graphics); only captions seen", "Appendix proofs (Theorems 2, 3, 5, Propositions 1 to 5, Supplementary Appendix on coalition-proofness and distributive politics) were skimmed for structure and statements, not checked line by line", "Online supplementary appendix as a separate file was not retrieved (the text file appears to contain it appended)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
When can history-dependent promises and punishments in an infinitely repeated game deter blocking by coalitions, and when do coalitions defeat such schemes? Applied to repeated matching and wage transparency.

## Setup and estimand
Players choose an alternative each period from a compact set; any coalition can block and move to an alternative in its effectivity set. A plan gives a default alternative after every history. A plan is a perfect coalitional equilibrium (PCE) if no coalition can profitably block at any history, given continuation play. The objects characterised are the sets of PCE-supportable discounted payoffs, as a function of the discount factor, with or without publicly observed or secret transfers.

## Data
No data. Purely theoretical; the only numerical objects are stylised examples (a three-player Roommates Problem, 2x2 games, a firm with two suppliers). Access level: not applicable.

## Methods
Self-generation (Abreu, Pearce, Stacchetti) and one-shot deviation arguments; construction of scapegoat punishments from the Fudenberg-Maskin and Abreu-Dutta-Smith folk-theorem machinery; coalitional minmax lower bounds; convexification lemma of Fudenberg and Maskin; for the labor market, characterisation of the stage-game core and comparative statics with strong set order.

## Assumptions (as stated or clearly required)
- Perfect monitoring; blocking coalitions and their identity are observed
- Effectivity correspondences are continuous, compact-valued, reflexive and monotone in coalition size
- Plans are pure and the common discount factor is below one
- Transfers are one-to-one transferable utility; continuation values bounded (no Ponzi schemes)
- Secret transfers are unobserved outside the blocking coalition; plans are public
- Labor market: gross substitutes (for core nonemptiness), homogeneous workers for the comparative statics, no ties among marginal values

## Evaluation design
Theorems and propositions with proofs in the appendices; worked examples (Roommates Problem, two common-interest games, Prisoner's Dilemma, firm with two suppliers, distributive politics) illustrate each result. No simulation.

## Key results (with numbers)
- Roommates Problem: the scheme in Figure 1 is a PCE if δ≥1/2; Bella's check is (1−δ)3 +δ(1)≤2
- Theorem 1: every PCE gives each player at least the coalitional minmax; every strictly coalitionally rational payoff is supportable for δ above some threshold. Coalitions withstand punishment only if members have equivalent utilities
- Common-interest game in Table 2(A) has a unique PCE, the efficient profile (U,L), whereas all payoffs in [0,1] are SPE payoffs; in Table 2(B), a slight misalignment lets PCE payoffs approach 0 for patient players
- Theorem 2: with a convex stage game and default-independent power, stationary PCE suffice for every δ≥0
- Theorem 3: a strongly symmetric PCE exists iff the highest symmetric payoff is attained at a symmetric core alternative; then it is the unique strongly symmetric PCE payoff. In the Prisoner's Dilemma of Table 3(A) none exists for any discount factor; grim trigger is an SPE if δ≥1/3 but not a PCE
- Theorem 4: with publicly observed transfers every feasible strictly individually rational payoff is supportable for patient players
- Example 4: firm and two suppliers, total surplus $10; the split in Figure 2(B) is supported by a PCE at δ=2/3 with public transfers; with secret transfers only the stage-game core survives
- Theorem 5: with secret-transfer coalitions S, public PCE give each such coalition at least its coalitional minmax; the set U_CR(S) is attained for patient players
- Proposition 2: if all essential coalitions can transfer secretly, public PCE support exactly the stage-game core for every δ≥0
- Proposition 3: with public wages any payoff in U+ is supportable for patient players; with private wages the set is U*, workers earn about the marginal product of the least productive employee
- Proposition 4: under more steeply decreasing returns to labor, total surplus and worker surplus under private wages are lower, firm surplus higher
- Proposition 5 (supplementary): with veto players, supportable payoffs give at least (1−δ) to each winning coalition; with secret transfers a winning coalition takes the entire dollar every period

## Stated limitations
- Perfect monitoring is the baseline; blocking identity is assumed observable (footnote 4)
- PCE lets a blocking coalition ignore further deviations by subcoalitions; coalition-proof variant (PCPE) is only handled in the supplement
- Secret-transfer results use costless, one-to-one transfer of utility (footnote 17)
- Long-term contracts and commitment are outside the model
- Discount thresholds in the folk-type results are not explicit

## Stated future work
- Connection to Greenberg's conservative stable standard of behavior in a companion paper
- Richer environments (incomplete information, learning) are taken up by follow-up papers cited

## Claims and support
- Every PCE gives each player at least the coalitional minmax, and strictly coalitionally rational payoffs are attainable for patient players (Theorem 1) | proof | Appendix A.1
- Stationary PCE suffice with convexity and default-independent power (Theorem 2) | proof | Appendix A.2
- Strongly symmetric PCE exist only when the best symmetric payoff is a core payoff (Theorem 3) | proof | Appendix A.3
- Public transfers undermine alignment and give a folk theorem (Theorem 4) | proof | special case of Theorem 5
- Secret transfers force public PCE payoffs above coalitional minmax (Theorem 5) | proof | Appendix A.4
- Private wages collapse supportable outcomes to the core (Proposition 2) | proof | Supplementary Appendix C.2
- Workers gain from transparency when labor is plentiful or returns fall quickly (Propositions 3 and 4) | proof | Supplementary Appendix C.3, C.4, Figure 3
- Strong symmetry typically fails to be PCE, so grim trigger is not PCE | proof (example) | Table 3(A) discussion

## Reader notes
[reader note] This is a theory paper, so the usual survey concerns (variance, multiplicity) do not apply; the useful checks are computational. The PCE payoff set in finite games can be computed by an APS-style fixed-point iteration and compared with the stated thresholds, for example the δ≥1/2 claim in the Roommates scheme.
[reader note] The folk-type statements are existence for some δ below one, with no explicit threshold; the examples give thresholds only for special cases. The distance between the threshold and the limit matters for applications such as wage collusion.
[reader note] The results rely on perfect observation of which coalition blocked and, in Section 4.2, of who paid whom. Public monitoring with noise in this respect would bring in Fudenberg-Levine-Maskin type conditions; the paper does not address them.
[reader note] The anti-folk result with secret transfers depends on costless one-to-one utility transfer; the paper itself says in footnote 17 that costly transfers could break it. A bound as a function of transfer loss is a natural extension.
[reader note] Knife-edge: Theorem 1 distinguishes exact utility equivalence from slight misalignment (Table 2(A) versus 2(B)). Payoff sets are discontinuous in the primitives, so a quantitative version at fixed δ would be informative.
[reader note] Proposition 3 states that K equals U*; this can be verified by brute-force computation on small randomly drawn labor markets with concave revenue.
