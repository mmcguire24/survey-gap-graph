import json
S1 = "scripts/check_ic.py, run results/20261218T182547029292Z-e02ae856/check_ic.json"
S2 = "scripts/audit_eq.py, run results/20261218T182659645940Z-fd9298cb/audit.json"
S3 = "scripts/audit_eq.py, run results/20261218T182659645940Z-fd9298cb/equilibrium.json"
COND = "control items answered truthfully and identically in both arms (NoDesignEffect); control count independent of the trait (Corollary 3 drops this); respondents choose only their answer to the sensitive item; utility -kappa*1{lie} - lambda*posterior, theta = kappa/lambda"
idea = dict(
 id="D3-IC1",
 title="Incentive-compatible list designs: truthful answering needs Var(C) >= pi(1-pi)(1-theta)/theta, attained only by exchangeable binomial control items; the privacy-optimal design is the opposite",
 tag="import",
 size_claim="theorem",
 statement=("Let respondents misreport only the sensitive item, paying a fixed lie cost kappa and a privacy cost lambda times the "
   "researcher's posterior that they hold the trait (theta = kappa/lambda), with control items answered truthfully in both arms. "
   "Truthful answering is an equilibrium iff the largest step of the truthful posterior between adjacent counts, D+(q), is at most theta "
   "(holders) and the largest drop at most theta (non-holders). Theorem: for a control-count distribution q on the non-negative integers "
   "independent of the trait, D+(q) <= theta implies Var(C) >= pi(1-pi)(1-theta)/theta; equality iff 1/theta = N is an integer and "
   "C - a ~ Binomial(N-1, pi), i.e. N-1 i.i.d. control items with prevalence exactly pi, which make the posterior linear, (r-a)/N. "
   "Corollary: a J-item list keeps holders truthful only if theta >= 1/(J+1), with equality only for Binomial(J, pi). The privacy-optimal "
   "geometric design (PRIV3) has D+ > pi, so it cannot be truthful for theta <= pi; privacy (max posterior) and incentive compatibility "
   "(max posterior step) are optimised by opposite designs."),
 restatement=("An agent holds a private binary attribute (probability p) and privately knows an independent integer noise variable. "
   "It reports noise plus attribute; it can hide the attribute only by reporting one less. It pays a fixed cost for misreporting and a "
   "cost linear in the observer's Bayesian posterior that it has the attribute. Truthful reporting is an equilibrium iff the posterior rises "
   "by at most the cost ratio t between adjacent reports. Result: the noise variance must be at least p(1-p)(1-t)/t, attained only by "
   "binomial noise with 1/t - 1 trials and success probability p (attribute exchangeable with the noise components); noise with range J "
   "forces t >= 1/(J+1); the geometric noise that minimises the maximal posterior requires t > p. Proof via Cov(E[X|R],R)=Var(X) and "
   "Cov(f(R),R) <= L Var(R) for one-sided L-Lipschitz f."),
 formal=("T~Bern(pi), C~q indep of T, R=C+S, S in{0,1} chosen. mu_T(r)=pi q(r-1)/(pi q(r-1)+(1-pi)q(r)). "
   "IC_holders <=> max_{c:q(c)>0}[mu_T(c+1)-mu_T(c)] <= theta. Then pi(1-pi)=Cov(mu_T(R),R) <= theta Var(R) => Var(C) >= pi(1-pi)(1/theta-1); "
   "equality iff mu_T affine with slope theta on an interval support of length 1/theta, iff C-a~Bin(1/theta-1,pi). "
   "Correlated C: pi(1-pi)+Cov(T,C) <= theta(Var C + pi(1-pi) + 2Cov(T,C)). Full proof in NOTES.md."),
 why_it_matters=("Designers who fear that respondents will still deny the sensitive item should choose control items that are "
   "independent and as common as the sensitive item (exchangeable), and add items, not pick negatively correlated items that pile counts "
   "at the floor; the theorem gives the sample-size price of truthfulness (DiM variance at least (2/theta - 1) times a truthful direct "
   "question with equal arms). It also separates two criteria the field merges: a design's privacy guarantee and the lying it invites are "
   "different functionals of the control distribution, so designs cannot be ranked by privacy alone."),
 known_check=("Home field searched (web, alphaXiv). The IC condition itself is known in randomized response: Blume, Lai and Lim 2019 "
   "(Games Econ Behav 113) show truthful RR equilibria exist iff the posterior gap between the two answers is at most the relative truth "
   "preference, and design RR by mutual information; Fisher and Flannery 2023 (Rev Econ Design 27) define an honesty set by a posterior "
   "stigma gap and choose noise and sample size inside it. Chen-Chong-Kash-Moran-Vadhan 2016 bound privacy cost by the log-likelihood-ratio "
   "effect; Nissim-Orlandi-Smorodinsky 2012, Ghosh-Roth 2011, Xiao 2013 model privacy costs in mechanism design. Jeopardy/max-posterior "
   "privacy in RR: Leysieffer-Warner 1976, Lanke 1976. Not found: any equilibrium analysis of list experiments; the variance frontier "
   "over all count designs; the exchangeable-binomial equality case; the 1/(J+1) floor; the opposition with the geometric privacy optimum "
   "(PRIV3, LE.priv3.geometric_optimum). The proof uses an elementary covariance-Lipschitz inequality, so the result is short; its weight is "
   "the class it covers and the tight equality case. A prior-work agent should check the RR-design literature for a variance-vs-honesty "
   "frontier with an exchangeability optimum."),
 headlines=[
  dict(value="Var(C) >= pi(1-pi)(1-theta)/theta, with equality only for C - a ~ Binomial(1/theta - 1, pi); exact equality in 32 of 32 rational cases, 0 violations in 20720 random designs",
       estimand="minimum control-count variance among designs where truthful answering is an equilibrium for holders at lie aversion theta",
       denominator="none", comparator_at_equal_slack="none: absolute value (frontier over the whole class of control distributions at the same theta)",
       conditional_on=[COND], dgp_builds_in=[], tested_assumption=[], search_bounds="J = 1..14 random Dirichlet q (one third with support gaps), Poisson/negative binomial/geometric on 0..399, pi in (0.01, 0.99); exact rational N = 1..8",
       estimator="identification", sampling="population", sided="n/a",
       scope="the class of control-count distributions (theorem); check: 32 of 32 exact cases plus 20720 random designs; no data",
       closed_form_attempt="closed form proved (NOTES.md Theorem 1): Cov(mu(R),R)=pi(1-pi) and one-sided Lipschitz covariance bound",
       source_reproduced="n/a (own result)", script=S1),
  dict(value="D+(q) >= 1/(J+1) for a J-item list; equality only for Binomial(J, pi); 0 violations in 20720 random designs",
       estimand="smallest lie aversion theta at which a J-item list keeps holders truthful",
       denominator="none", comparator_at_equal_slack="none: absolute value",
       conditional_on=[COND], dgp_builds_in=[], tested_assumption=[], search_bounds="J = 1..14; numerical minimisation of D+ for J in {1,2,3,4,6}, pi in {.1,.3,.6} reaches 1/(J+1) where it converges",
       estimator="identification", sampling="population", sided="n/a",
       scope="the class of control distributions on {0..J} (Corollary 2); check 20720 random designs; no data",
       closed_form_attempt="closed form proved (Corollary 2)", source_reproduced="n/a", script=S1),
  dict(value="largest truthful-posterior step D+: median 0.50 (2.4 times the 1/(J+1) floor, range 1.5-4.9); the largest step is the ceiling step in 21 of 31 datasets",
       estimand="D+(q0_hat) at pi = difference in means (clipped to [0.01, 0.99]; clipped in 2 of 31)",
       denominator="datasets", comparator_at_equal_slack="1/(J+1), the floor for any design with the same J under the same assumptions",
       conditional_on=[COND, "truthful answering (posterior computed under the truthful profile)"], dgp_builds_in=[], tested_assumption=[],
       search_bounds="n/a", estimator="plug-in of the control-arm distribution and DiM", sampling="point estimate", sided="n/a",
       scope="31 of 31 datasets from listdata.datasets(), all included, engine coordinate",
       closed_form_attempt="closed form: mu_T(r)=pi q(r-1)/(pi q(r-1)+(1-pi)q(r)) evaluated at the estimates",
       source_reproduced="n/a (design property computed here from the stored counts)", script=S2),
  dict(value="equilibrium share of holders who lie is lower under the binomial design than under the geometric design at equal Var(C) in 17 of 18 configurations (e.g. 0.23 vs 0.29 at pi=0.2, J=6, theta~U(0,0.5))",
       estimand="equilibrium lie rate among holders when lie aversion theta is heterogeneous, theta ~ Uniform(0, tmax)",
       denominator="holders", comparator_at_equal_slack="geometric (privacy-optimal) design with the same Var(C), same pi, same theta distribution",
       conditional_on=[COND, "NoFalseConfessions (non-holders held truthful)", "theta ~ Uniform(0,tmax) independent of C and T"],
       dgp_builds_in=["NoDesignEffect", "NoFalseConfessions"], tested_assumption=[],
       search_bounds="pi in {0.1,0.2,0.4}, J in {3,6}, tmax in {0.25,0.5,1}; three starting points, same fixed point (residual < 1e-11)",
       estimator="identification", sampling="population", sided="n/a",
       scope="18 model configurations; no data", closed_form_attempt="none found; fixed point a(c)=F(mu_a(c+1)-mu_a(c)) solved by damped iteration",
       source_reproduced="n/a", script=S3)],
 ademp=dict(
  aims="Check Theorem 1 and Corollaries 2-4 by exact arithmetic and random search for counterexamples; compute the equilibrium lying that designs induce. Against the idea: one design with D+ <= theta and Var(C) below the bound, or a non-binomial design attaining it.",
  data_generating_mechanisms="No sampling. Designs: exact Binomial(N-1, pi), N=1..8; random Dirichlet q on {0..J} with and without support gaps; Poisson, negative binomial, geometric; random joint (q0,q1) for Corollary 3. Equilibrium: theta ~ U(0,tmax); builds in NoDesignEffect and NoFalseConfessions.",
  estimands="D+(q), Var(C), the bound pi(1-pi)(1-D+)/D+; equilibrium lie share among holders; all computed exactly.",
  methods="Hypotheses evaluated: (1) Theorem 1 bound; (2) equality iff binomial; (3) 1/(J+1) floor; (4) correlated-C version; (5) geometric needs theta > pi; (6) binomial induces less equilibrium lying than geometric at equal Var(C). Dropped before computing: a model letting respondents shade control counts in the treatment arm (would be a design effect with strategic answering; held-out rule). Not finished: exact frontier for non-integer 1/theta; joint frontier with a max-posterior privacy cap.",
  performance_measures="Count of violations (target 0), minimum slack, TV distance of numerical minimisers to the binomial, fixed-point residual; no Monte Carlo error (exact computation)."),
 leads=["Equilibrium-consistent identification: given pi, observed counts pin the liar profile; requiring a(c) to be a nondecreasing function of the equilibrium posterior step (a revealed-preference restriction) may cut the Li/BI identified set (respects held-out rule: no design effect).",
        "Joint frontier: minimal Var(C) subject to both max posterior <= m and max step <= theta (needs unbounded support).",
        "Non-integer 1/theta: exact minimiser (numerics suggest mixtures of adjacent binomials)."],
 builds_on=["PRIV3", "PRIV1", "B1-PRIV", "LE.priv3.geometric_optimum", "LE.r4.independent_items_privacy_floor"])
json.dump(dict(ideas=[idea]), open("ideas.json", "w"), indent=1)
