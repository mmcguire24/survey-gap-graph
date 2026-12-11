---
paper_id: jrsssa-qnag110
doi: 10.1093/jrsssa/qnag110
title: A cylindrical Galton Board at the Galton Board's 150th anniversary
authors: ["Kanti V. Mardia", "Colin R. Goodall", "John Rubbo"]
journal: JRSS A
date: 2026-10-05
source_url: https://arxiv.org/pdf/2603.07742
source_version: arXiv preprint (submitted version, v1); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-6 (photographs, plots) not visible; only captions read", "Appendix A (synthetic wrapped board) is announced in the introduction but absent from the text file", "some equations garbled by extraction (e.g. 4.2, 4.3)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can the Galton board be rebuilt with its peg lattice wrapped around a cylinder, so that edge effects vanish and the ball positions follow a wrapped binomial law approximating a wrapped normal, and can a physical model be built to show this?

## Setup and estimand
A ball falls through n rows of staggered pegs on a cylinder with M angular slots; at each row it moves by plus or minus half an angular spacing with probability p or 1-p. The object is the distribution of the final angle on the M bins: the wrapped binomial, and its limit the wrapped normal.

## Data
No dataset. A purpose-built physical board (five modules of 8 rows, M = 24 bins, about 1000 steel balls) and a photograph of a run of 2000 balls; own apparatus, counts per bin not tabulated. Access: not released.

## Methods
Geometric parametrisation of the peg lattice; wrapped binomial pmf and characteristic function; wrapped normal density and a Fourier-series proof of unimodality; random walk on the circle; construction description.

## Assumptions (as stated or clearly required)
- Each ball hits exactly one peg per row, deflects left or right independently with fixed probability p
- Balls fall one at a time without interacting
- Balls stay in a cylindrical annulus and do not deflect past the sides of the peg field
- Large n and M for the wrapped normal limit

## Evaluation design
Qualitative: photographs of 2000 balls in the 24 collection bins, compared by eye with a wrapped normal. No goodness-of-fit test, no counts, no replication.

## Key results (with numbers)
- Wrapped binomial pmf Pr(Y=k) as a sum over k + lM <= n; for p = 1/2 the characteristic function is (cos(pi t n / M))^n times a phase, with first-moment results rho = |cos(pi n / M)| and mean direction mu = pi n / M (as printed)
- Full support on (-pi, pi] needs n >= 24 for M = 24
- Unwrapped mean n(2p-1) Delta-theta / 2 and variance n p (1-p) Delta-theta^2
- Physical board: 5 modules x 8 rows = 40 rows, up to 24 pegs per row, 15 degrees spacing, stagger 7.5 degrees; 684 pegs, of which 300 triangular and 384 rectangular
- Table 2: 1 module gives Binomial n = 8 on [-60, +60] degrees; 2 modules n = 16 on [-120, +120]; 3 modules WB(24,24); 4 modules WB(32,24); 5 modules WB(40,24)
- Table 4: 6 modules WB(48,24) wraps once, 9 modules WB(72,24) twice, 12 modules WB(96,24) three times
- Unimodality of the wrapped normal with unique mode at mu, proved from the Fourier series with coefficients exp(-n^2 sigma^2 / 2) > 0

## Stated limitations
- Only a physical demonstration; formal convergence rates and mixing times are left to future work
- Biased walks, tori and spheres are noted as open directions

## Stated future work
- Biased walks with drift and periodicity
- Random walks on tori or spheres with physical analogues
- Mixing times and convergence rates to wrapped normal or uniform, depending on n/M

## Claims and support
- Cylinder removes edge effects of the planar board | argument | Sections 1, 7
- Ball angle at the bins is wrapped binomial | proof (direct from the walk) | Section 5.1
- For n and M to infinity with n/M to infinity, the angle tends to a wrapped normal | argument (CLT plus wrapping) | Section 5.2
- For fixed M the wrapped binomial tends to discrete uniform | argument; physical observation | Section 5.2
- Wrapped normal is unimodal with mode at mu | proof (Fourier series) | Section 4.2
- Physical model closely approximates a wrapped normal | application (photographs, 2000 balls) | Section 6, Figure 6
- Drift with periodicity gives non-trivial stationary distributions | none (stated as direction) | Section 7

## Reader notes
- [reader note] The characteristic function for p = 1/2 is printed as (cos(pi t n / M))^n; for steps of 2 pi / M the correct form is (cos(pi t / M))^n up to a phase, so the n inside the cosine looks like an error. Consequently the printed first moments alpha1 = cos^2(pi n / M) and rho = |cos(pi n / M)| do not match the direct computation rho = cos(pi / M)^n.
- [reader note] The statement that for M and n to infinity with n/M fixed the distribution tends to uniform on Z_M is not right: the variance of the angle is about n (2 pi / M)^2 p q, which tends to 0 when n/M is fixed, so the law concentrates. A nondegenerate wrapped normal limit needs n/M^2 to converge to a positive constant; the stated regime n/M to infinity includes cases where the angle is degenerate, and the claim that the limit is 'simultaneously wrapped normal and uniform' is only true as sigma^2 tends to infinity.
- [reader note] Derived by me (not from the paper): for M = 24 and p = 1/2, the first resultant length cos(pi/24)^n is about 0.71 at n = 40 and about 0.44 at n = 96, so the boards in Tables 2 and 4 are far from uniform. 'Wrapping three times around the circle' describes the support, not the mass; mixing on the cycle needs n of order M^2 (Diaconis 1988; Levin, Peres and Wilmer 2009).
- [reader note] Section 7 suggests drift with periodicity gives 'non-trivial stationary distributions'. The transition matrix is doubly stochastic on the cycle, so the stationary law is uniform (on the parity class) for every p in (0,1); drift only changes rotation and speed of mixing.
- [reader note] Peg count per row is min(M, i+1) in Section 3 but min(i, 24) in Section 6; the cylinder is described as radius 11.5 cm (4.5 in) but 4.5 in is a diameter (Table 3: W 11.4 cm), and the outer cylinder inner diameter is 12.7 cm. Balls are said to number about 1000 but 2000 balls are shown in Figure 6 (presumably two runs).
- [reader note] No counts, no chi-square or other fit test, and no check that p = 1/2 holds physically (peg friction, ball bounce, tilt) are reported; the agreement with the wrapped normal is only visual. Sampling noise with 2000 balls over 24 bins is of order a few percent per bin.
- [reader note] The cylinder removes planar edge effects but not ball-ball and ball-wall interactions; the 3-2-3-2 stacking in bins also distorts the histogram height reading.
- [reader note] Survey relevance: the wrapped distributions and the first trigonometric moments apply to time-of-day, day-of-week and day-of-year survey data (call times, interview timing paradata, birthdate or event-date reports, often rounded or heaped). No such use is made in the paper; questions below treat it.
