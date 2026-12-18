# d1 NOTES (round 6) - universal one-sided privacy-information frontier

## Plan (step 0)
Channel view: hidden T in {0,1}, answer Y ~ Q_t. One-sided (eps,delta) holder privacy:
Q1(S) <= e^eps Q0(S) + delta for every answer set S. Non-holders unprotected.
Idea 1 (target theorem): the set of one-sided (eps,delta)-private channels is EXACTLY the set of garblings of a
3-output channel M_{eps,delta} (outputs: reveal-holder / ratio e^eps / reveal-non-holder). Hence Blackwell
dominance: M beats every design (lists, RR, crosswise, hybrids) for every loss, sample size, estimand that is a
function of the (X,T) law. Fisher info closed form; equality iff likelihood ratio in {0,e^eps,inf}.
Lists: a known-f list is on the frontier iff f is (truncated) geometric.
Idea 2 (candidate): unknown-device penalty: a list with f learned from a control arm loses a factor
lambda(1-lambda) <= 1/4 of information at rare traits (efficient score projection).
Assumptions kept throughout: no design effect AND no liars / no false confessions (channels followed as designed).

## Step 1 (2026-12-18, resumed run): revised plan after first derivations
- Universal frontier = Blackwell + one-sided ROC: one-sided (eps,delta) <=> ROC(alpha) <= min(1, delta + e^eps alpha);
  M_{eps,delta} has exactly that ROC (LRs {0, e^eps, inf}). Expected to be a direct one-sided analogue of the
  KOV 2015 composition-paper characterization (two-sided (eps,delta) <=> garbling of a 4-output channel). Label proposition
  unless the search shows otherwise.
- M at delta=0 = triangular model of Yu-Tian-Tang 2008 with p = e^-eps (non-holders say "not" w.p. 1-p).
- Fisher info of M: I*(pi) = delta/pi + (1-delta)(1-r)^2/(pi+(1-pi)r) + (1-(1-delta)r)/(1-pi), r = e^-eps.
- Known-f list on frontier iff f truncated geometric (ratio r) on an interval; then delta = f(top).
- Unknown-device penalty (main candidate for theorem): when the non-holder law Q0 is unknown and unrestricted and
  learned from a calibration arm (fraction 1-lambda), efficient info at pi -> 0 on the non-revealing part is
  lambda(1-lambda) chi2(Q1||Q0 restricted), i.e. at most 1/4 of the known-device value; revealing part keeps lambda.
  Plan: prove the general projection identity for all pi (if a closed form exists) and verify numerically.

## Step 2: home-field search (done before writing up)
- Acharya, Bonawitz, Kairouz, Ramage, Sun, "Context-aware local differential privacy" (ICML 2020, arXiv 1911.00038),
  Theorem 2: for a BINARY input and asymmetric pure-eps constraints, one 2x2 mechanism is optimal for every utility that
  obeys data processing (proof: error region + KOV 2014 Thm 20 = Blackwell). With eps_{1,2}=inf it is Mangat's (1994)
  improved RR with p = e^-eps. => my "universal frontier" at delta=0 is KNOWN (Mangat RR is Blackwell-optimal).
  The delta>0 3-output version follows the same proof (one-sided ROC min(1, delta+e^eps a)); KOV 2015 (composition paper)
  does the two-sided (eps,delta) version with a 4-output canonical mechanism. => Idea-1 frontier = proposition (known).
- Takagi et al. 2021 "Asymmetric DP" (arXiv 2103.00996): central-model asymmetric DP; asymmetric geometric mechanism
  optimal for counting queries (one-sided geometric noise). Mangat RR named as the local binary case.
- Karmakar & Ghosh 2025 (arXiv 2508.16709): power vs (two-sided) LDP budget for Warner, UQ, forced, Kuk, two-step RR;
  no one-sided notion, no unknown-device analysis.
- Murakami & Kawamoto 2019 ULDP (USENIX Sec): utility-optimized LDP (sensitive vs non-sensitive values), uRR mechanism.
- Not found so far: any result on designs whose masking law is UNKNOWN and calibrated from a separate arm (lists,
  UQ-RR with unknown innocuous prevalence) placed against the frontier. That is where the new content must be.
Decision: Idea 1 = the known frontier + list placement (Blackwell: known-f list on frontier iff truncated geometric)
as a proposition; Idea 2 = calibration (unknown-device) penalty, aim for theorem.

## Step 3: numbers and the shape of Idea 2 (calibration sandwich)
- finfo.py checks: known-f geometric list info == I*(pi; eps=-log r, delta=f(J)) to 1e-15 (Blackwell equivalence);
  projection formula for unknown-f efficient info matches the full-matrix Schur complement (1e-11).
- max_lambda I_unk / I* for geometric lists: -> ~1 as pi->0 when delta>0 (revealing outcome dominates, lambda->1);
  ~0.25-0.30 at small pi when delta~0 (J=8, r=.3); 0.29-0.58 for pi in [.1,.5].
- Key identity found: every regular estimating equation is E_g a(Y) = E_G (A'a)(X), A = (1-pi)K0 + pi K1. With X indep T,
  Var_g(a) = Var_G(A'a) + E_G Var(a(Y)|X)  (law of total variance)  => Var_control-side <= Var_treated-side.
  Efficient info (unknown G, fraction lam treated) = max_a (a'd)^2 / (Var_g(a)/lam + Var_G(A'a)/(1-lam)).
  => I_known/4 <= I_unk(lam=1/2) <= sup_lam I_unk <= I_known, and I_unk(lam) <= lam I_known.
- Sharpness: OR design (Y = W or T, W~Bern(theta) unknown, control asks W): ratio = 1/(1+sqrt((1-pi)theta/q))^2,
  q = theta + pi(1-theta) -> 1/4 as pi->0. Upper constant 1 approached as pi->0 for lists with revealing mass.
- Caveat to record: theorem assumes control count X independent of T. If (X,T) jointly unrestricted, the observable model is
  saturated and difference-in-means is efficient; then no 1/4 guarantee (to check numerically).
- Known nearby: Greenberg et al 1969 two-sample unrelated question; Moors 1971 JASA: optimal second sample asks the
  innocuous question directly, sqrt allocation (= the OR/UQ special case of the lambda optimisation). Search further.

## Step 4: checks run (all inside runstamp.Run, root results/)
- check_frontier.py  stamp 20261218T181219289239Z-091c6f99: 1500/1500 random channels are garblings of M (LP);
  1500/1500 have I <= I*; 500/500 garblings of M private; geometric lists Blackwell-equivalent 150/150; random f 0/450,
  info ratio to I* median 0.72, max 0.994.
- check_sandwich.py  stamp 20261218T181153796185Z-14fe6383: 2999 random calibrated designs: primal==dual (1.2e-10 rel),
  min I_unk(1/2)/I_known = 0.2553, max I_unk(lam)/(lam I_known) = 1.0000000 (<=1), max sup/I_known 0.9999;
  672 list cases: min ratio 0.2508, max 0.9998. OR closed form exact (2e-15); OR known == I*(eps=-log theta, 0).
  Sharpness: OR ratio 0.2500003 at pi=1e-6; list J=3 sup ratio 0.99988 at pi=1e-6; geometric J=20 r=.3 pi=1e-5: 0.2500048.
  DiM (efficient when X,T dependent) / I_known min 0.0054 on grid.
- check_mc.py stamp 20261218T181255782363Z-09a83db5 (ADEMP in scripts/ademp_mc.md; first run superseded, bug in D2 control arm):
  D1 (pi=.2, indep): n Var(ML) 2.77 +- 0.20 vs 1/I_unk 2.61; DiM 4.60 +- 0.33. D2 (X dep T): ML bias 0.0062 (+-0.0014), DiM unbiased.
  D0 null: ML bias 0.0014 (boundary at 0), n Var 0.10.
- Held-out rule: every model keeps no design effect AND truthful answers (no liars / false confessions). Nothing relaxed.

## Step 5: write-up
- proof.md: Propositions 1-2 (d1-1, proposition: known at delta=0 via Acharya et al. 2020 Thm 2 / Mangat) and Theorem 3
  (d1-2, calibration sandwich, theorem) with complete proofs; unfinished points listed at the end of proof.md.
- ideas.json written by scripts/make_ideas.py; lint 0 errors (warnings: 'every/any' in statements, scope given in headlines).
- Dropped/open: H4 (geometric optimal among unknown-law lists at fixed (eps,delta)) not settled; real-data illustration
  (per-list calibration penalty from control arms) not done.
- Stopped lines for the held-out rule: none needed; no model relaxes design effect or truthfulness.
