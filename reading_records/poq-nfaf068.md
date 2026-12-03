---
paper_id: poq-nfaf068
doi: 10.1093/poq/nfaf068
title: Beyond Surveys: Leveraging Real-World Events to Validate Behavioral Measures of News Exposure
authors: ["Ana S. Cardenal", "Ludovic Terren", "David Nicolas Hopmann", "Silvia Maj\u00f3-V\u00e1zquez", "Peter Van Aelst", "Alon Zoizner"]
journal: POQ
date: 2026-Spring
source_url: https://osf.io/hpvjf/download
source_version: submitted version (OSF preprint, CC BY), includes supplementary material; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-5 and SM figures (correlation matrix, daily visit series, marginal effects, item characteristic curves, classifier performance histograms) are images; only captions were seen", "Table 1, 2 and 3 were extracted as plain text without column alignment (decimal separators inconsistent)", "SM Table S4.1 (news source lists) and classifier performance tables not legible in text", "Weighting details beyond the description in SM Section 9"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do online news visits predict knowledge of a major, unexpected news event, and does the granularity of the observed exposure measure (all news domains, political articles, Ukraine-war articles) change how well it validly predicts that knowledge?

## Setup and estimand
Individual-level web-tracking exposure (counts and minutes of visits, log-transformed) is related to a 0-3 event-knowledge score (normalized to 0-1) measured about three months after the start of the Russian invasion of Ukraine. The target is the coefficient of each exposure measure in an ordinal logit with controls (a predictive/construct validity quantity, explicitly not a causal effect). Six exposure measures are compared in six separate models.

## Data
YouGov Pulse two-wave online panel plus passive web tracking (desktop and mobile; France desktop only) in France, Germany, Spain, US, UK, early 2022. Wave 1 had 2,600 respondents and 2,115 completed both waves; 1,540 had tracking data and the final analysed sample is 1,287 after time filters. Visits shorter than 5 seconds or longer than 30 minutes dropped. Tracking window 90 days (77 for Spain), ending the day before wave 2. Nonprobability opt-in panel. Individual data presumably held by YouGov (restricted); aggregate tables in the paper and SM.

## Methods
- Domain-level news visits and minutes from country lists of news outlets
- Political article visits and minutes from a Naive Bayes classifier trained on about 200 political and 200 non-political human-coded articles per country, following Stier et al. 2022
- Ukraine article visits and minutes: political articles containing any of a short keyword dictionary (Ukrain*, Russia*, Putin, Zelensky, invasion, sanction*, oligarch*)
- Event knowledge: three retained items scaled additively after 2PL IRT screening dropped a fourth item; general political knowledge from four items
- Construct validity: Spearman correlations with convergent (self-reported news use, political news interest) and divergent (entertainment, social media) measures, and a PCA
- Predictive validity: six Bayesian multilevel ordinal logit models in brms, random country intercepts and random slopes for the key exposure, Normal(0, 10) priors, 4 chains of 4000 iterations with 1000 warm-up, adapt delta 0.99, controls for self-reported media use, political knowledge, interest, social media visits, demographics; weighted versions in SM

## Assumptions (as stated or clearly required)
- The invasion was unexpected, so no prior knowledge and all knowledge gains occurred in the study window
- Observed visits to listed domains and classified articles are a valid proxy for exposure to news content
- Respondents did not look up answers before wave 2 tracking ended (handled by truncating the window)
- The three event-knowledge items form one unidimensional, cross-nationally comparable scale
- Classifier and dictionary labels of articles are accurate enough
- Log transform with diminishing returns is appropriate; random slopes across only five countries

## Evaluation design
Observational predictive validation: correlations with similar and dissimilar constructs, face validity of daily visit series against news events, and incremental prediction of event knowledge in six parallel models. No simulation, no experiment, no causal design (authors say it is not an RCT or quasi-experiment).

## Key results (with numbers)
- Exogenous measures are strongly intercorrelated; weakest are news visits with Ukraine visits (Spearman r = 0.60) and Ukraine minutes (Spearman r = 0.59)
- Ukraine visits correlate about 0.21 with interest in political news, 0.15 with self-reported newspaper use and 0.23 with self-reported website use; near-zero with entertainment visits
- Log Ukraine visits: posterior mean 0.13, 95% CI [0.01, 0.26]; log Ukraine minutes: 0.14, CI [0.02, 0.27] in the text (Table S9.1 prints [0.01, 0.27])
- Log news visits 0.07 (CI -0.04, 0.17), news minutes 0.06 (CI -0.02, 0.14), political visits 0.05 (CI -0.08, 0.17), political minutes 0.06 (CI -0.06, 0.18); all include zero
- Random slope SD for Ukraine visits 0.07 (CI 0.00, 0.29) and Ukraine minutes 0.08 (CI 0.00, 0.32)
- Strongest other predictors in Model 1: general political knowledge 2.19 (CI 1.64, 2.73 in text), self-reported website use 1.05, TV use 0.96, political interest 0.72; observed social media visits negative, -0.1 (CI -0.16, -0.03)
- Marginal effect example, US: moving from 1 to 4 Ukraine visits raises Pr(3 correct) from 30% to 35%, reported as an increase of 16,37 %
- Classifier mean accuracy between 0.79 (Spain) and 0.88 (US, UK); 36% of visits removed by the 5 second lower bound
- Weighted model, log Ukraine visits: 0.166 with an upper CI limit of 0.328 and a negative lower limit; log Ukraine minutes 0.172 with CI [0.009, 0.333] (Table S9.3)

## Stated limitations
- Single news event limits generalizability
- Country-specific competing news (France, UK) and low foreign-policy interest (Spain)
- Third-party tracking: opaque duration variable, panelist characteristics, limited transparency
- No causal identification: not an RCT, reciprocal effects possible, tracking covers only part of total media consumption
- Naive Bayes classifier performs inconsistently across countries

## Stated future work
Explore ways to promote online news consumption amid rising news avoidance; examine other events and event types.

## Claims and support
- Only Ukraine-specific visits and minutes predict event knowledge after controls | application | Figure 4, Table S9.1
- Domain-level and political-article measures do not predict knowledge once self-reports and political knowledge are controlled | application | Figure 4, Table S9.1
- Exposure measures show convergent and divergent validity | application | Figure 2, PCA in SM Figure S8.1
- Results are consistent with and without weights | application | SM Tables S9.3, S9.4
- Granularity (content density) drives predictive validity | argument | Discussion, citing De Vreese and Boomgaarden 2006 and Jerit et al. 2006
- Online news may enhance surveillance knowledge, unlike social media | argument | Discussion, coefficients in Table S9.1
- Sample with and without tracking data is similar | application | SM Section 2 (not visible in text)

## Reader notes
- [reader note] The headline contrast is a difference between a significant and a non-significant estimate. Log news visits 0.07 [-0.04, 0.17] and log Ukraine visits 0.13 [0.01, 0.26] overlap almost entirely; no posterior for the difference in slopes is reported (Gelman and Stern 2006). Claim that granularity matters is not tested directly.
- [reader note] Six separate models, one per exposure measure, no multiplicity control; the lower CI limits 0.01 and 0.02 sit at the boundary, and the Normal(0, 10) prior on a rescaled 0-1 index is hardly informative about plausible slopes.
- [reader note] Weighted results are described as consistent, but Table S9.3 gives a log Ukraine visits CI with a negative lower limit and upper limit 0.328, so it includes zero, so the visits finding is not robust to weighting; only minutes survives.
- [reader note] Text and tables disagree in several places: Ukraine minutes CI [0.02, 0.27] in text vs [0.01, 0.27] in Table S9.1; political knowledge CI [1.64, 2.73] vs [1.65, 2.74]; Figure 5 example says 4 visits is the mean while Table 3 gives mean Ukraine visits 26.7 (pre-log); 30% to 35% is a 16.67% relative increase, not 16,37 % (my computation); 62% with tracking data vs 1,540 of 2,115 (about 73%, my computation); 'three of four items' vs the text calling the index of three items. Several of these should be tagged as reporting problems. Political-visits total printed as 68035 in Table 1 vs 68,035 in SM; Figure 2 caption says significance at p > 0.05.
- [reader note] Measurement error is nested and asymmetric. Ukraine articles are a dictionary subset of classifier-labelled political articles (accuracy 0.79 to 0.88, 18% of URLs unscrapable), so the measures differ in both content precision and error structure; the dictionary (Russia*, sanction*) can also hit non-war articles. Classification error in a regressor attenuates and, with several correlated measures, can shift coefficients unpredictably (Carroll et al. measurement error text). Differences in significance may reflect error structure rather than validity.
- [reader note] Reverse and confounded paths: people who already followed the war, or with high prior political knowledge (coefficient 2.19), visit more Ukraine articles. No wave-1 event knowledge exists (the event had not happened), so the 'no prior knowledge' assumption cannot protect against interest-driven exposure; the authors' own caveat stands.
- [reader note] Selection and sample: nonprobability panel, 1,287 of 2,115 completers with tracking; Table 1 shows only 603 users with any Ukraine visit, 74 in Spain. Random slopes for five countries are weakly identified (SD CIs run from 0.00 to 0.29 or 0.32). Log of zero-valued counts (minimum 0 in Table 3) is not described (log1p?). Zero-heavy predictor, so the log effect mixes extensive and intensive margins.
- [reader note] Outcome: three binary items, with don't-know coded 0, so guessing and propensity to answer enter the score; the 2PL screening was run on four items, then the index is a plain sum, and uncertainty in ability is ignored. Treating a 4-category sum with an ordinal logit is fine, but a joint IRT-outcome model would be more efficient (Fox 2010).
- [reader note] Dropping visits under 5 seconds removed 36%; mobile app and in-app exposure missing for France; network (TV, social video, messaging) exposure unobserved. The negative social-media coefficient may reflect time displacement or measurement of platforms, not harm.
