# Prior-work agent B (blind), round 6 notes

OpenAlex connector needs authorization; not used. Tools: web search, SciSpace, alphaXiv.

## d4-1 (crossed intervention x list arm design)
- Verdict: partly_known. Components known: bounded-bias shrinkage (Armstrong-Kline-Sun 2305.14265 Thm 4.1(i); Donoho 1994 affine version), ANCOVA-vs-DiD with zero correlation (Frison-Pocock 1992; McKenzie 2012).
- Not located: zero-information statement for nuisance-only arms, 3.5x factor, allocation threshold on b.
- Size: narrow proposition / application of known theory.

## D3-IC1 (strategic respondent, truthful equilibrium, noise variance bound)
- Verdict: partly_known. Blume-Lai-Lim (GEB 2019) has the same payoff (lying cost + cost linear in posterior) and the same type of truthful-equilibrium condition, for Warner randomized response.
- Not located: variance bound p(1-p)(1-t)/t, binomial uniqueness, t >= 1/(J+1), geometric needs t > p.
- Side finds: least-favourable-noise literature (Ernst-Kagan-Rogers; Huang 2023); Paakkonen 2611.16066 (geometric masks for biased bit).
- Size: narrow proposition.

## D2-1 (hidden binary vector through subset sums + nuisance; Boolean-cube degree window)
- Verdict: partly_known. Algebra known: Friedl-Hegedus-Ronyai 2007 (complete l-wide families; inclusion-matrix rank over degree windows; chains), Hegedus-Ronyai 2003, Erdos 1945 chain bound, Hamming-ball interpolation.
- Not located: the PGF/factorial-moment reduction for list-type data with arbitrarily dependent nuisance, and the identification iff statements.
- Size: clean identification theorem, but the hard combinatorics is known; between narrow proposition and general theorem.

## d1-2 (efficient information with calibration sample; 1/4 bound)
- Verdict: not found (headline 1/4 bound and factor-4 LDP comparison). Formula is standard two-sample efficiency (Chen-Hong-Tarozzi 2008; deconvolution with auxiliary error sample: Johannes 2009, Sohl-Trabs 2012).
- Size: narrow proposition.

## d1-1 (one-sided approximate LDP; 3-output extremal channel; truncated geometric equivalence)
- Verdict: partly_known. One-sided version of Kairouz-Oh-Viswanath (Thm 2.1, 2.5, Sec 6.1 four-output extremal mechanism; App C geometric equivalence). delta=0 case = Mangat RR / Murakami-Kawamoto uRR; OSLDP defined in M-K App C. Takagi et al. ADP has asymmetric geometric mechanism (central).
- Not located: the exact 'truncated geometric on each maximal run' iff for noise on {0..J}.
- Size: known theorem from another field restated (+ narrow characterisation).

## Overall
- OpenAlex: connector requires authorization; not used.
- No result judged 'known' outright; all are partly known or not found. Biggest prior-art overlaps: d1-1 (KOV 2015 + Mangat/ULDP), D3-IC1 (Blume-Lai-Lim 2019 model), d4-1 (Armstrong-Kline-Sun bounded-bias shrinkage).
