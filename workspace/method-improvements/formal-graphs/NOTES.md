# Formal statement graphs: what carries over to the list-experiment claims graph

Strand: Lean and formal statement graphs. Written 2026-12-13. Everything below was opened and read unless marked otherwise.
Local material read: the claims-graph design Doc (read only), a sample of the 177 statements in patch 0002 (two records plus
`statements_check.py`), and the assumption classes in patch 0001 (`bounds/listlp.py`). I did not open the holdout folder.

## 1. Anthropic's Fermat's Last Theorem post: what it actually says

Source: https://www.anthropic.com/research/formalizing-fermats-last-theorem (opened). Repository README:
https://raw.githubusercontent.com/anthropics/fermats-last-theorem/main/README.md (opened).

- **The DAG is Prove2Me's, not Anthropic's own.** The post credits a DAG of theorem statements kept by the Prove2Me platform
  (Tianyi Peng and collaborators, Columbia). Agents used it to choose what to prove next, and the post says it helped against
  "memory degradation" and let agents work in parallel. Earlier attempts failed because agents "quickly lost track of the
  project's state". Statements and proofs were kept in separate files, and each statement had a natural-language
  description. The post does not define the edges.
- **"Statement comparator" is not the post's term.** The post links `leanprover/comparator`, which "confirmed that the
  theorem's statement matches Mathlib's own statement of FLT". The README gives more detail: the comparator checks the build
  against `verification/comparator/Challenge.lean`, "which states the theorem using only Mathlib". The run took about 15
  hours. A second independent kernel (nanoda) also checks the proof, and the build rejects `sorry`, added axioms and
  `native_decide`. Only the final statement is compared. The ~30,000 intermediate statements are not, and they do not need
  to be, because the Lean kernel checks every step between them.
- **Workflow:** dozens of Claude Code agents, light human steering (for example, "Jacobian as a scheme sounds high
  priority"), 11 days, about 6 billion output tokens, about 13 million lines. Buzzard reviewed the result. The post has no
  "sorry" bookkeeping beyond root status messages such as "closed and cascaded to the root".
- The existing design Doc describes this correctly in substance. Its one stretch is calling the check a "statement
  comparator": it is a whole-environment challenge/solution checker that runs in a sandbox.

### leanprover/comparator
Source: https://raw.githubusercontent.com/leanprover/comparator/master/README.md (opened).
- Inputs are a **trusted** challenge module (theorems with `sorry`), an **untrusted** solution module, and a config that lists
  theorem names, optional definition holes and permitted axioms.
- It checks that every declaration used in the challenge's statements is identical in the solution environment. This
  blocks a solution from quietly redefining terms. It also checks that proofs use only permitted axioms, and it replays the
  environment through the kernel and, optionally, external kernels.
- The solution is built in a `landrun` sandbox with read access to the filesystem and write access only to `/dev` and
  `.lake`. Its own note: definition holes "must always be checked with an additional (potentially human) verifier".
- The Lean reference's page on validating proofs (https://lean-lang.org/doc/reference/4.37.0-rc2/ValidatingProofs/, opened)
  sets out an escalating ladder: `#print axioms`, then `lean4checker`, then comparator with `--paranoid` across several
  kernels. It warns: "Lean can establish that a statement has been proven, but not whether it is the intended statement."

### Prove2Me (the platform behind the DAG)
Sources: https://www.alphaxiv.org/abs/2608.28433 (paper, opened); https://daplab.cs.columbia.edu/general/2026/09/09/fermats-last-theorem-agents.html (opened).
- Each statement is **immutable and standalone**. It carries a DESCRIPTION, a PREAMBLE (imports), a FORMAL STATEMENT ending in
  `:= by sorry`, and optional SOURCE and TAGS. A statement is accepted once it compiles in a pinned environment, and many
  proofs may be submitted for one statement. Disproofs are submitted as proofs of the negation.
- **Proof-sketches:** a parent is proved by a sorry-free proof that *imports* child statements, which may still be unproved.
  The parent counts as verified once all its imported children are verified. So every edge of the DAG is itself a checked
  inference, not a bare dependency list.
- **Audited core:** a human captain confirms the goal, the definitions and the milestone lemmas before agents start.
  Intermediate lemmas are not audited, and the kernel makes that safe.
- **Read-back:** a separate auditor agent translates the Lean statements back into LaTeX. The human compares that LaTeX with
  the source, rather than reading Lean.
- Agents correct each other by **disproving** flawed statements and proposing revised ones.

## 2. Blueprint-style projects

### leanblueprint (Massot)
Source: https://pypi.org/project/leanblueprint/ (opened).
- Macros: `\lean{}` names the Lean declaration, `\leanok` marks it formalized, `\uses{}` lists dependencies,
  `\notready` marks it as needing more blueprint work, `\mathlibok` marks it as already in Mathlib, `\proves`,
  `\discussion{issue}`.
- Graph colours keep statement status and proof status separate: `can_state`, `stated`, `can_prove`, `proved`,
  `fully_proved` (proved, and every ancestor proved), `not_ready`, `mathlib`.
- `leanblueprint checkdecls` checks that every Lean name in the blueprint exists. This is a dangling-pointer check.

### LeanArchitect (Zhu, Monticone, Avigad, Welleck 2026)
Source: https://arxiv.org/abs/2601.22554 (opened).
- Blueprint metadata is **inferred from the Lean code**, not declared by hand. Dependencies come from walking the constants
  used in the type (statement deps) and the value (proof deps). Status comes from whether `sorryAx` appears. A proof that
  depends only on a lemma that is still `sorry` still gets `\leanok`, which records "complete pending an earlier lemma".
- When five large projects (Carleson, Brownian Motion, Infinity Cosmos, FLT, PNT+) were converted, inferred metadata
  exposed errors in the hand-written blueprints. These included isolated nodes that nothing used, missing edges, nodes that
  should have been marked as Mathlib, and `\leanok` set on statements only.
- Tao found a semantically wrong statement (an Erdős 392 lemma) because **its proof did not depend on the surrounding
  lemmas**. Inferred dependencies exposed a statement that was wrong but proved.

### Tao's PFR formalization and the Equational Theories Project (ETP)
Sources: https://arxiv.org/abs/2512.07087 (ETP paper, opened, sections 1, 3, 4.2–4.6, 7, 12–13); the PFR "short tour" blog
post was found but the link redirected and I could not open it. My PFR facts below come from ETP section 4.5.
- PFR managed tasks by hand. Tao posted lists of outstanding tasks on Zulip, contributors claimed them first come, first
  served, and the organiser recorded the claims. This took a lot of organiser time.
- ETP automated it. Organisers propose tasks, a contributor claims one in a comment and **CI enforces at most one claimant**,
  then a PR, CI checks (compile, `leanchecker`, `lean4lean`), review and merge. The ETP paper says the FLT project has since
  adopted this method.
- ETP graph: 4694 laws and 22,028,942 implications. Only a **generating set** was formalized: 10,657 positive and 586,925
  negative implications. Transitivity and duality, applied outside Lean, give the rest. An `@[equational_result]` attribute
  tags every goal theorem so the graph is extracted from the code by CI. The dashboard and explorer are rebuilt from the
  Lean data on every change.
- **Facts objects:** one explicit finite magma refutes many implications at once. A `Facts G [satisfied] [refuted]` theorem
  records which laws a single counterexample satisfies and which it breaks.
- A `conjecture` keyword marks results that have an informal proof but no Lean proof yet. This is the project's honest
  "held" marker.
- `lean4checker` blocks non-standard axioms, and `native_decide` is banned, as a precaution against exploit proofs,
  including ones written by AI.
- The equivalence classes (1415) collapse duplicate laws into one node.

### Mathlib and Lean tooling
- `#print axioms` (which also reports `sorryAx`), `lean4checker`, external kernels and comparator. These are covered by the
  Lean reference page above.
- I did not open separate documentation for Mathlib's import-graph (`lake exe graph`). Search showed Zulip threads only, so
  I cite nothing about it beyond what LeanArchitect says it reuses (the `#print axioms` traversal).

## 3. Statement equivalence (comparing two formal statements)

SemantEq (Li, Ammanamanchi, Bhat, Jamdar, Lin, Biderman, Oct 2026): https://www.alphaxiv.org/abs/2610.32919 (abstract and
introduction read, rest searched).
- The key failure is that **logical equivalence "proves too much".** P ↔ Q holds for any two statements the library already
  proves, by going through True. A language-model prover "proves both directions of about two in five of the non-equivalent
  pairs". Benchmark audits find formal statements that drop hypotheses, change domains or become vacuous.
- The fix is to accept equivalence only through a chain of *allowed* steps (logical rearrangement, rewriting with library
  equations), judged on the proof term, and only when both directions are certified. Generating proofs is kept separate
  from accepting them. A stronger prover can then raise recall without changing what acceptance means.
- Related work that I found but did not open: Structure-Aware Equivalence (2610.25018), "The Faithfulness Gap" (2606.16541),
  LeanReviewBench (2611.30361), ProofPatch (2611.01357), "Improving semantic equivalence in research-level math
  formalization" (2611.28819).

## 4. Units and dimensions

- Bobbin, Jones, Velkey and Josephson 2025, "Formalizing Dimensional Analysis Using the Lean Theorem Prover",
  https://arxiv.org/abs/2509.13142 (opened). A dimension is a map from base dimensions to exponents, and dimensions form an
  abelian group. Base dimensions are open-ended: the paper names "Currency, Number of People" as examples. A
  `PhysicalVariable (dim)` carries its dimension in its type, so adding two variables with different dimensions does not
  type-check. A custom tactic proves dimensional homogeneity. Buckingham Pi is formalized.
- Kennedy, F# units of measure: https://learn.microsoft.com/en-us/archive/blogs/andrewkennedy/units-of-measure-in-f-part-one-introducing-units
  (opened). The unit is part of the type, the compiler infers units, and a mismatch is a compile-time error ("The units
  don't match up, and it tells me so!").
- **Gap for us.** Every quantity in our failures is dimensionless: a share. Plain dimensional analysis would pass "3% of
  respondents = 10% of liars". What is needed is a *quantity kind*: a share typed by its **denominator population**
  (respondents, holders, non-holders, treatment arm, control arm) and its **baseline**. Bobbin et al.'s open base-dimension
  design allows exactly this, with populations as base dimensions. Converting a share of respondents into a share of holders
  multiplies by 1/prevalence, and prevalence is only partially identified, so the conversion yields an *interval*, never a
  number.
- Patch 0001 confirms the mismatch is live. `LiarCap(delta)` encodes P(liar) ≤ delta·P(holder), a share of holders.
  `FalseConfessionCap(gamma)` uses a share of non-holders. `DesignEffectTV(eps)` uses a share of all respondents. All three
  are bare floats.

## 5. Claim and knowledge graphs with machine-checkable status

- **Nanopublications:** https://arxiv.org/abs/1809.06532 (opened). A record has three named graphs: assertion, provenance (how
  the assertion was found) and publication info (how this record was made). Records are immutable, with **trusty URIs**: the
  id contains a hash of the whole content, so any change is detectable and anyone can verify a record against its id.
  Datasets and versions are defined by index records.
- **Micropublications** (Clark, Ciccarese, Goble 2014): https://arxiv.org/abs/1305.3506 (opened). A Claim has a support graph
  (a DAG of Statements, Data and Methods) and a challenge graph. `supports` is transitive. `challenges` is inferred when a
  representation directly challenges another or **undercuts something that supports it**. `asserts` and `quotes` are kept
  apart, so responsibility stays local. Inconsistency is recorded as a separate, attributed record and not as a curator's
  edit. The paper uses Greenberg's citation-distortion networks as motivation.
- **ORKG:** https://arxiv.org/abs/2006.01747 (opened). Papers have research contributions, which address research problems and
  are described as subject–predicate–object statements. Comparisons align the properties of several contributions, and a
  published comparison is a stored snapshot with a persistent id. This is useful for the gap graph's literature side, but it
  does no checking of its own.

## 6. What carries over, concretely

Our current record (patch 0002) has `id, kind, statement` (prose), `plain, values` (bare floats), `scope` (prose),
`depends_on` (a bare id list), `status` (set by the writer, then checked), `evidence[]`, `novelty`, `links`, `source` and
`history`. `statements_check.py` checks enums, dangling ids, script existence and one held-out combination rule. Nothing in
it is machine-readable about *what the claim says*.

| # | Change | Source | Failure it would have caught | Effort |
|---|---|---|---|---|
| 1 | Add a `formal` block to every assumption, estimand and result: data key, assumptions as engine specs (`["LiarCap", {"delta": {"value":0.1, "of":"holders"}}]`), estimand, reported quantity, and expected values with exact rationals where possible. A statement with no `formal` block can be at most `checked`, never `proved` or `computed`. | Prove2Me FORMAL STATEMENT plus DESCRIPTION; comparator's trusted challenge file | Wrong baseline (the spec names the baseline); "every assumption is linear" (it becomes a query over the registry); duplicates (enables 7) | M |
| 2 | An **assumption comparator** run on every insert. For linear assumption sets over the latent-type simplex: A ⇒ B iff max over P_A of each B-row's violation ≤ 0 (one LP per row); equivalence = both directions; contradiction = P_A ∩ P_B empty. Run it data-free, and conditional on each of the 32 datasets. Store the LP solution as a certificate for "implies" and the maximiser as a counterexample for "does not imply". | ETP implication graph; SemantEq bidirectional certificates; comparator | Duplicated records (two equivalent specs); assumptions written against the wrong baseline (the new assumption is not equivalent to the intended one); new claims that contradict settled ones | M |
| 3 | **Typed shares**: `Share[pop]` with pop in {respondents, holders, non-holders, T, C, lists}, plus a baseline tag. Engine constructors accept only the right kind. A conversion between kinds must be explicit and returns an interval through the prevalence bounds. | Bobbin et al. (open base dimensions); Kennedy units of measure | "3% top-coded error = 10% liar cap" (share of respondents passed as a share of holders); part of the wrong-baseline errors | S–M |
| 4 | **Edge certificates.** Replace the bare `depends_on` with `inference: {from:[ids], kind: engine_run / lp_inclusion / algebra / literature, artifact}`. An implication edge with no checkable artifact is drawn dashed and cannot carry `proved` upward. | Prove2Me proof-sketches (a parent is verified only by a checked proof that imports its children) | "beta-binomial implies binomial mean" (that edge would have needed an artifact, and the counterexample bank in 5 would have refuted it) | M |
| 5 | **Counterexample bank.** Store every witness distribution as a first-class record that lists the assumptions it satisfies and the claims it breaks, in the manner of ETP's `Facts`. Replay the whole bank against every new universal claim or implication edge. | ETP `Facts`; Prove2Me disproofs | False universal claims and implications (single peak for J ≥ 4, beta-binomial ⇒ binomial mean); regressions | S |
| 6 | **Computed status, sorry-style.** `effective_status = f(own evidence, ancestors)`, giving leanblueprint's `proved` versus `fully_proved`. A `held` or `open` ancestor shows as "proved modulo k obligations". Refuted or superseded ancestors make the node stale, and micropublication-style undercut propagates `challenged` down the support graph. Writers never set status. | LeanArchitect `sorryAx` inference; leanblueprint colours; micropublication `indirectlyChallenges` | Refuted statements still being cited; a held claim quietly treated as settled | S |
| 7 | **Content-hash ids** over the canonical `formal` block (trusty-URI style), plus a natural-language search on `plain` before insert. An exact hash collision means a duplicate. A near match goes to comparator 2. | Nanopublication trusty URIs; Prove2Me search and reuse; ETP equivalence classes | Duplicated records | S |
| 8 | **Inferred dependencies and artefact test.** For every engine number, record which constraints bind at the optimum (non-zero duals) and fit the value against trivial closed forms of its inputs (gap/(J+1), gap, DiM/J, ...). If only definitional constraints bind, or the value equals a trivial form on every dataset, flag the result "formula artefact". Also rerun on placebo data. | LeanArchitect (Erdős 392: a wrong statement exposed because its proof did not use its neighbours); SemantEq ("proves too much": the conclusion holds without using the antecedent) | The robustness headline that was just gap/(J+1) | M |
| 9 | **Exact LP certificates.** For each `computed` LP value, store the primal and dual solution rounded to rationals and verify feasibility and the duality gap in `fractions.Fraction` (standard library). This replaces trust in scipy's tolerances. | ETP reconstructing ATP output into checkable proofs; comparator's separation of trusted checker from untrusted solver | Solver-tolerance artefacts; numbers that do not reproduce | S–M |
| 10 | **Holdout in the comparator trust model.** The holdout spec is a trusted "challenge", written and hashed before any results. Agent code is untrusted and runs where the holdout path is not mounted or readable (sandbox). CI rejects any shared file that names holdout ids, paths or digests. A separate runner, owned by one person, scores the challenge. | comparator (trusted challenge, sandboxed solution, `landrun` read limits); Prove2Me isolated pinned environments | Holdout leaking into shared code. Note: patch 0002 contains `checks/claims/r1b/ei_holdout_checks.py` inside shared check code. I did not open it, but its name alone is the pattern this rule would block. | S–M |
| 11 | **Audited core plus read-back.** Only the small core (estimands, assumptions, the headline statements cited in the paper) gets human confirmation, statement by statement. A separate agent translates each `formal` block back into one plain sentence, and the human compares that sentence with the prose. | Prove2Me audited missions and read-back; comparator's "definition holes need a human" | Statements whose assumptions are written relative to the wrong baseline; prose that overstates what the formal block says | S |
| 12 | **One-claimant leases enforced by CI**, not by convention. | ETP Kanban plus CI | Duplicate parallel work | S |

**Caveat on the audited core.** It works in Lean because the kernel checks every intermediate step. Our graph has no kernel
for the chain, so changes 4, 5 and 9 must come with 11. Otherwise wrong intermediate edges propagate silently.

## 7. Lean for the core list-experiment results: realistic, and what it buys

- **Sharpness of the LP bounds: realistic, small (M, roughly a few hundred lines).** Statement: types form a finite set T; p
  lies in the standard simplex; the observed margins satisfy Mp = q; the assumptions are Ap ≤ b; prevalence is c·p. Then the
  identified set {c·p} is exactly [LP min, LP max]. The proof is short: the image of a compact convex set under a linear map
  is a compact interval, and the LP endpoints are attained. Mathlib has the standard simplex, convexity of linear images and
  compactness. This formalizes the engine's central claim that its bounds are *sharp*. It does not check the engine code.
- **Closed forms** (for example RV_any = (DiM − c)/(J+1) under a given assumption set, or the KS form of eps_min) for
  general J need explicit primal and dual constructions with `Finset` sums: M–L each. Specific numeric instances add little
  over change 9.
- **What it buys.** It forces every hypothesis to be written out, including baselines and denominators. A Lean `LiarCap`
  must say what it is a share of. It certifies the sharpness theorem, and it gives refuters a kernel to argue against. A
  Prove2Me or comparator-style challenge file would fix the statements of record.
- **What it does not buy.** Coding errors in the data (the YES coding), statistical inference (confidence sets, power),
  novelty, or prose faithfulness. Most of our failures are about statements, units and graph hygiene, and changes 1–11 catch
  them more cheaply than Lean would. Recommendation: do the sharpness theorem as the Lean pilot, instead of or after the
  one-signed bound named in the design Doc, because it underwrites every engine number.

## 8. Possible research contributions

1. **The implication graph of list-experiment identifying assumptions.** Apply change 2 across the engine's assumption menu and
   parameter grid. The output would be a Hasse diagram with LP-certified inclusions, counterexample distributions for
   non-inclusions, and data-conditional versions on the 32 datasets. This would be an ETP-style complete map for a
   partial-identification family. The engine's `lattice` already computes bounds for every subset; inclusion and
   equivalence are new. I did not search for prior work on this.
2. **A formally verified sharpness theorem for LP partial-identification bounds in Lean** (small, but citable).
3. **Dual-based dependency inference and an artefact test for numeric claims graphs** (change 8), which is an analogue for
   numeric claims of SemantEq's "proves too much" check.

## 9. Couldn't open or didn't use
- Tao's PFR "short tour" blog post: the link I found redirected to an unrelated page. The PFR workflow facts here come from
  the ETP paper.
- The FLT blueprint chapters and dependency graphs: only the table of contents loaded, so I have nothing on its axioms or
  status.
- Prove2Me's platform pages beyond the paper and the lab post.
- I did not open documentation for Mathlib's import-graph or `lake exe graph`.
- The SemantEq full text was read in part (abstract and introduction, then a keyword search).
