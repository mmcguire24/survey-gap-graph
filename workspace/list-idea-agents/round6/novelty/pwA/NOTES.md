# Prior-work agent A, round 6 (2026-12-18)

Tools: web search, alphaXiv, SciSpace. OpenAlex was unavailable (sign-in refused), so no
resolve_references or citing-works search was run; the must_search books were not opened
(no access via these tools) and were checked only through their registry descriptions.
Did not edit the sandbox registry; sources opened are in new_works.json.

## Verdicts (details in verdicts.json)
| id | verdict | closest | size |
|---|---|---|---|
| d1-1 | partly_known | Acharya et al. 2020 Thm 2 (checked: says what the idea agent claims) + KOV 2015 canonical (eps,delta) mechanism + Blackwell | known |
| d1-2 | partly_known | Corstange 2009 LISTIT (the calibration design itself), Greenberg 1969 / Moors 1971, Chen-Hong-Tarozzi 2008 | proposition |
| D2-1 | partly_known | Ghorbani et al. 2007 Thm 2 (J=0 chain-top full rank), Raghavarao-Federer block totals | proposition (theorem only if the J>0 conjecture is proved) |
| D3-IC1 | partly_known | Blume-Lai-Lim 2019 (IC condition, checked), Fisher-Flannery 2023 | proposition |
| d4-1 | partly_known | Frison-Pocock 1992 rho=0 (not opened), Oberst et al. 2023 / Armstrong-Kolesar, World Bank blog | proposition |

## Checks of the idea agents' known_check claims
- Acharya et al. 2020 Thm 2: confirmed (read). Mangat with p=e^-eps optimal for all data-processing utilities when one value is unprotected.
- Blume-Lai-Lim 2019: confirmed (read working paper): truthful iff posterior gap <= rho; binary RR only; MI objective.
- Ghorbani et al. 2007: stronger than the idea agent said. Sec. 5 / Thm 2 already gives full rank of t-sets vs rank-chain tops, i.e. the J=0 case of Conjecture 4 for the Greene-Kleitman/de Bruijn chains. Remark 6 gives a counterexample for an arbitrary symmetric chain decomposition (bottom version): the conjecture must name the specific decomposition, not 'tops of symmetric chain decompositions'.
- D2-1's 'Erdos bound' is a column count of E_n(F); calling it Erdos's theorem overstates it.
- Greenberg 1969 / Moors 1971, Frison-Pocock 1992, Armstrong-Kolesar, KOV 2015: not opened this round (metadata or registry only); claims about them taken as stated.

## Not opened, worth a look before any 'new' claim
- Anstee-Ronyai-Sali 2002 (Shattering news) and Friedl-Ronyai 2003 (order shattering and Wilson's theorem): standard monomials of a set family's vanishing ideal, the natural home of 'which multilinear monomials are fixed by evaluations on F' (D2-1). From memory, not searched.
- Anderson 1977 Scand J Stat (efficiency vs protection, E[Var(X|R)]) for D3-IC1.
- Bickel 1984 / Donoho 1994 for the d4-1 minimax step.
