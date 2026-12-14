# Refuter: DES1 mirror arm (negated sensitive item), 2026-12-13

Verdict: **holds with caveats, and the design is partly known.** The algebra is right. The 0.30 -> 0.03 headline
comes from switching assumptions (eps = 0.05 to kappa = 0), not from the design. A second assumption is hidden in
"no false confessions": that respondents read the negated item as the exact complement. The two-sample,
complementary-item ICT with no control group goes back to Chaudhuri & Christofides (2007).

## Files

| File | What it does |
|---|---|
| `r1_counterexamples.py` / `r1_output.txt` / `r1_results.json` | Fair comparison (A), six misspecified populations CE0 to CE5, closed-form check (G). Imports `designs/d1_mirror.py`. ~2 s |
| `r2_nearzero_kappa.py` / `r2_output.txt` / `r2_results.json` | Bounds when kappa is raised to its minimum (the agent's finite-sample rule), break-even misresponse rates |

The agent's numbers reproduce: synthetic standard 0.390, mirror kappa 0 0.032, kappa 0.02 0.116, and the 31-list
medians 0.304 / 0.029 / 0.103 (from `d1_results.json`, rerun of `d1_free.py` matches).

## 1. Math, line by line

Write sP = 1 if the respondent counts "I did X" in T+, and cM = 1 if they count "I did NOT do X" in T-. Then

    (muP - muM + 1)/2 = [E sP + E(1 - cM)]/2 + (E yP - E yM)/2          (exact identity)

So the estimator equals the reported share only if **both** of these hold:

- **(a) equal mean control counts across framings**, E yP = E yM. This is the kappa = 0 assumption. Only the mean is
  needed for the point estimate; the TV form is needed for the LP. Equal mean control counts against the plain
  control list (eps) are *not* needed. That is the real content of "a topic-caused design effect is shared".
- **(b) the negated item is read as the complement**: 1 - cM has the same meaning as sP. A holder who leaves out
  "did X" is a liar in T+. A holder who counts "did NOT do X" is a liar in T-. Both are covered by the per-arm
  liar cap, and inconsistent liars do no harm (confirmed, CE5: ceiling liars in T+, floor liars in T-, bounds cover
  pi). **But a non-holder who does not count "I did NOT do X" is a false confession in T-.** That can happen through
  misreading, double negation or acquiescence-type answering, and the model rules it out by assumption. In T+, a
  false confession means claiming a stigmatised act, which is rare. In T-, it means failing to endorse a true,
  socially desirable statement, which is a known kind of misresponse. So "no false confessions" is much less
  credible in T- than in T+, and DES1 relies on it silently.

Other points:
- **Same controls on both lists**: required, in the same order and position. The sensitive item's position should be
  the same too, otherwise order effects enter (a). The control arm is not needed for the point estimate.
- **Is the bound sharp?** Yes, within the model. The kappa = 0 set is exactly the closed form [Es, Es/(1-delta)]:
  width/lower = delta/(1-delta) = 0.1111 on all 31 lists. **The 31-list "calibration" is therefore circular.** The
  populations were built with yM = y1 (kappa = 0 by construction), and the reported widths are 0.111 x Es. The real
  data add nothing to the kappa = 0 number.
- **Is kappa = 0 doing all the work? Yes.** The standard design at eps = 0 gives the same [0.285, 0.317] as the
  mirror at kappa = 0. At the same nominal slack (check A), the mirror's width is about 0.6 of the standard's:
  0.074 vs 0.116 (k = 0.01), 0.116 vs 0.191 (0.02), 0.237 vs 0.390 (0.05). The honest design gain is about 40% at
  equal slack. The rest is the argument that kappa is smaller than eps. That argument is untestable here: the mean
  design-effect test has 12% power, and kappa_min is about 0 in every population below.
- **Consistent-liar LP fragility.** With wP = wM and yP = yM per person, the kappa = 0 LP is *refuted* by every
  misspecification below, but only barely: kappa_min is 0.0006 to 0.003. The agent's finite-sample rule raises
  kappa to the sample minimum. At kappa_min + 0.001 the sets are 0.04 to 0.06 wide and **exclude pi in all five
  cases** (r2). So a refutation brings no warning; the procedure just reports a narrow wrong set.

## Counterexamples (J = 4, p = .2/.4/.6/.8, pi = 0.30, eps = 0.05, delta = 0.1; inconsistent-liar LP at kappa = 0)

| Population | mirror estimate | kappa = 0 set | standard (eps = .05) |
|---|---|---|---|
| CE1 10% miss the "not" on T-, no liars | 0.320 | [0.320, 0.356], excludes 0.30 | [0.138, 0.530], covers |
| CE1b same, 5% liars | 0.306 | [0.306, 0.340], excludes | covers |
| CE2b negation lowers 6% of control counts by 1 in T-, 5% liars | 0.314 | [0.314, 0.349], excludes | covers |
| CE2 negation raises 6% of control counts by 1 in T-, no liars | 0.271 | [0.271, 0.301], covers by 0.001 | covers |
| CE3 attitude item: 30% yes, 20% neither, 50% no | 0.400 | [0.401, 0.444]; kappa = .02 still excludes | covers |
| CE4 acquiescence: 10% count the sensitive statement in both framings | 0.320 | [0.321, 0.356], excludes | [0.206, 0.605], covers |
| CE5 holders lie only where the count reveals them (ceiling in T+, floor in T-) | 0.294 | covers | covers |

- **Break-even.** Careless negation at rate c moves the estimate by c(1-2pi)/2. The set misses pi once
  c > 2 pi l/(1-2pi), where l is the true liar share: c* = 0.075 at pi = .3 with 5% liars, 0.013 at pi = .1 with
  5% liars, and 0 with no liars. A mean framing gap of 0.06 control items moves the estimate by the whole
  kappa = 0 width.
- **Acquiescence** is partly cancelled: bias a(1-2pi)/2 = 0.02, against a(1-pi) = 0.07 for the difference in
  means. That is a real advantage, but the kappa = 0 set is too narrow to absorb even that residue.
- **Attitude items (CE3).** "Would be angry" and "would NOT be angry" are not complements when some respondents are
  indifferent. The estimand becomes yes + neither/2. Many real lists are attitude items: KCG97, Coppock17, LPS16
  and others.
- **Strategic hiding is not a counterexample.** Holders who lower their control count in T+ and raise it in T- are
  observationally the same as consistent liars, so the liar cap covers them.

## 2. Prior work

- **Chaudhuri & Christofides (2007)**, "Item Count Technique in estimating the proportion of people with a sensitive
  feature", J. Statistical Planning and Inference 137(2):589-593,
  [doi 10.1016/j.jspi.2006.01.004](https://doi.org/10.1016/j.jspi.2006.01.004). **Closest; same design skeleton.**
  Two samples get the same G innocuous items plus one extra item: sample 1 counts "A or F", sample 2 counts the
  complement "A^c or F^c", with F innocuous and of known prevalence. There is no control group, the control items
  cancel in N1 - N2, and the estimator is N1 - N2 + 1 - pi_F. Described in Imsirevic's JKU thesis (pp. 26-30),
  [epub.jku.at/download/pdf/10400853.pdf](https://epub.jku.at/download/pdf/10400853.pdf), which also notes a
  three-sample variant in Chaudhuri & Christofides (2013).
  - What it lacks: a pure A / not-A pair (the F mixing makes the slope 1, so there is none of DES1's 2x signal and
    4x variance gain), any design-effect or robust-bounds argument, and liar caps.
  - Consequence: DES1's "not found" is wrong as a design claim. The extend part is the design-effect cancellation
    under kappa and the sharp-bound analysis, plus the pure-complement variance gain.
- **Warner (1965) randomized response and the crosswise / triangular models** (Yu, Tian & Tang 2008): complement
  pairing inside one answer. Same family, but not a list design.
- **Single-sample ICTs** (Hussain, Shah & Shabbir 2012,
  [Rev. Colomb. Estad.](https://revistas.unal.edu.co/index.php/estad/article/download/30153/30337); Petróczi et al.
  2011 SSC; Groenitz 2014, [EJS](https://projecteuclid.org/journals/electronic-journal-of-statistics/volume-8/issue-2/Improvements-and-extensions-of-the-item-count-technique/10.1214/14-EJS951.pdf)):
  known-prevalence items, no negation.
- **Glynn (2013) POQ; Droitcour et al. (1991) double list; Kramon & Weghorst (2019) POQ**: the double list repeats
  the same sensitive item. I checked Kramon & Weghorst: they do not use a negated pair.
- **Riambau & Ostwald (2021), placebo items; Kiewiet de Jonge & Nickerson (2014), filler items**: calibrate length
  effects, not topic effects.
- **In the field already**: 9 of the 31 real lists (6 studies) use a negatively worded sensitive item as the only one (HM09,
  MPY14, FGMR16, LPS16, RIS16, Eady17, with affirmative = False in `lists.json`). Negated framing is fielded, but
  no study randomises both framings. I found none in ~8 searches (OpenAlex semantic x2, web x5, two full-text
  checks), so the both-framings list experiment as a test still looks open.

## 3. Practical: negations and acquiescence

- **Swain, Weathers & Niedrich (2008)**, JMR 45(1):116,
  [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=990097): misresponse to reversed Likert items
  averaged nearly 20%. They attribute it to the difficulty of verifying negated statements, not to inattention or
  acquiescence. Silently verifying one statement inside a count is exactly that task.
- **Weijters & Baumgartner (2012)**, JMR, "Misresponse to reversed and negated items"; **Weijters, Baumgartner &
  Schillewaert (2013)**, Psych. Methods, [pdf](https://biblio.ugent.be/publication/4099670/file/6801377.pdf): name
  acquiescence, carelessness and confirmation bias as the sources. Negations are the worst case.
- **van Sonderen et al. (2013)**, PLoS ONE ("cows in the rain"); **Suárez-Álvarez et al. (2018)**, Psicothema: more
  of the same.
- **Forbid/allow asymmetry** (Rugg 1941; Holleman 1999,
  [SMR](https://research.vu.nl/ws/files/604445/116726.pdf); Reuband 2003): logically complementary wordings do not
  give complementary answers, often by 10 to 20 points. This is kappa and the complement failure in direct
  questions.

Taken together, misresponse to negated statements of 5 to 20% is the norm. That is far above the break-even rates
above, so in practice kappa, read broadly to include the complement failure, is unlikely to be below 0.02.
- At kappa 0.02 to 0.05 the gain over the standard design at the same slack is about 40%. That is still useful.
- Two conditions make it more plausible: a behavioural item where "did not" is a clean complement, and phrasing
  the alternative as an affirmative opposite ("I stayed home on election day") rather than a "not" negation.
- The field pilot the agent proposes (T+, T- and C on a validated item) is required before any width claim.

## What survives

1. The exact identity and the variance gain (SD 0.027 vs 0.050) under framing invariance.
2. Partial cancellation of acquiescence.
3. The 40% narrowing at equal slack.
4. Robustness to inconsistent and strategic liars.

What does not survive:
1. "Identified whatever the design effect".
2. 0.30 -> 0.03 as a design gain.
3. The 31-list numbers as evidence.
4. "Not found" as a novelty claim for the design.
