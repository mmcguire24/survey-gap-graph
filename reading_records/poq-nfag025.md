---
paper_id: poq-nfag025
doi: 10.1093/poq/nfag025
title: Bad Mood Rising? Assessing Scalar Invariance Violations with Comparative Democratic Support Data
authors: ["Philip Warncke", "Ryan E. Carlin"]
journal: POQ
date: 2026-05-07
source_url: https://academic.oup.com/poq/article/90/SI/955/8671904
source_version: publisher HTML (all rights reserved, served in full)
read_method: web fetch returning a detailed summary of the full text (two passes)
gaps_in_reading: ["simulation figures (numbers read from text only)", "data appendix"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Do hierarchical IRT measures of democratic mood correct for differential item functioning, especially directional DIF?

## Setup and estimand
Probit 2PL with group thresholds tau_jg; latent group mean difference. Imposing scalar invariance gives bias -Delta tau_j / alpha_j; effects coding absorbs average threshold deviation into the group mean.

## Data
Latinobarometro 2013, four democracy-support items; Chile (n = 1,200) vs Costa Rica (n = 1,000); 18 countries. Replication data on Dataverse (public).

## Methods
Algebraic derivation; simulation (200 datasets per scenario, n = 50,000, 5 groups, 4 items); LR test of scalar vs metric invariance; bootstrap of centred threshold sums.

## Assumptions (as stated or clearly required)
Metric invariance; normal latent traits; equal latent means under the bootstrap null.

## Evaluation design
Derivation, simulation, application.

## Key results (with numbers)
Scalar vs metric chi2(12) = 272.42; scalar model puts Chile 0.596 SD above Costa Rica. Type I error 75 percent or higher with two of four items carrying directional DIF. Only 4 of 18 countries have threshold sums consistent with zero.

## Stated limitations
Mean and threshold effects inseparable in observational data; stylised simulations; one region and four items.

## Stated future work
Construct validation; pretesting; invariance diagnostics.

## Claims and support
No IRT framework removes directional DIF bias | derivation | Sec. 3
Random DIF tolerated, directional not | simulation | Figs 1-2
Directional DIF common in Latin America | application | Table 2

## Reader notes
[reader note] The core result is an identification statement: without anchor items or external information the mean shift and average threshold shift are not separately identified. [reader note] A partial-identification bound would turn the critique into a usable interval.
