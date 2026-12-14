"""R3. Counterexamples built from a plausible mechanism that is NOT monotone treated-only breakoff:
'exposure-avoidant nonresponse' - a respondent whose true count would be the arm's maximum (J in control, J+1 in
treatment: answering reveals every item) or 0 (floor) declines the list question with probability p, in EITHER arm.
Same population as e3c (J=4, p=(.2,.5,.6,.8), pi=.3). We report: arm answer rates, r the analyst infers from arm
sizes, eps_min ignoring nonresponse (does BI flag it?), DiM vs truth, and whether the FP3 LP (monotone breakoff, r
from arm sizes, r := max(r,0)) covers the truth for population and always-responder targets.
Also R3b: sampling noise of r from arm sizes."""
import sys, json, numpy as np
sys.path.insert(0, "../f1-pairs")
import xlp
L = xlp.L
J, p, pi = 4, np.array([.2, .5, .6, .8]), 0.3

def dgp(stay0, stay1):
    q0, q1 = np.zeros(J + 1), np.zeros(J + 2); P0 = P1 = zs1 = zall = 0.0
    for bits in range(2 ** J):
        x = np.array([(bits >> i) & 1 for i in range(J)]); pr = np.prod(np.where(x, p, 1 - p)); y0 = int(x.sum())
        for z, pz in ((0, 1 - pi), (1, pi)):
            w = pr * pz; s0, s1 = stay0(y0, z), stay1(y0, z)
            q0[y0] += w * s0; q1[y0 + z] += w * s1; P0 += w * s0; P1 += w * s1; zs1 += w * s1 * z; zall += w * z
    return q0 / P0, q1 / P1, P0, P1, zs1 / P1, zall

def run(name, s0, s1):
    q0, q1, P0, P1, pis, piall = dgp(s0, s1)
    d = L.ListData(J, q0, q1, True); r = 1 - P1 / P0; rr = max(r, 0.0)
    dim = float(np.arange(J + 2) @ q1 - np.arange(J + 1) @ q0)
    em = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
    res = dict(answer_rate_control=P0, answer_rate_treated=P1, r_from_arm_sizes=r, eps_min=em, DiM=dim,
               truth_all=piall, truth_answering_treated=pis)
    if em < 1e-9:
        b = xlp.bounds(d, eps=None, liar=None, attr_exact=rr)
        res["lp_all"] = b; res["covers_all"] = None if b is None else bool(b[0] - 1e-9 <= piall <= b[1] + 1e-9)
    else:
        b = xlp.bounds(d, eps=em + 1e-9, liar=None, attr_exact=rr)
        res["lp_all_at_eps_min"] = b; res["covers_all"] = None if b is None else bool(b[0] - 1e-9 <= piall <= b[1] + 1e-9)
    print(name); print("   " + ", ".join(f"{k}={v}" if not isinstance(v, float) else f"{k}={v:.4f}" for k, v in res.items()))
    return res

res = {}
for pp in (0.2, 0.5):
    res[f"ceiling-avoid p={pp}"] = run(f"ceiling-avoid p={pp}", lambda y, z, pp=pp: 1 - pp * (y == J), lambda y, z, pp=pp: 1 - pp * (y + z == J + 1))
    res[f"ceiling+floor-avoid p={pp}"] = run(f"ceiling+floor-avoid p={pp}", lambda y, z, pp=pp: 1 - pp * (y == J or y == 0),
                                            lambda y, z, pp=pp: 1 - pp * (y + z == J + 1 or y + z == 0))
# holders decline in treated (monotone) + MCAR 3% in both arms with independent draws (harmless)
res["monotone holder 4% + MCAR 3%"] = run("monotone holder 4% + MCAR 3%", lambda y, z: .97, lambda y, z: .97 * (1 - .04 * z))

# R3b: noise in r from arm sizes, 1:1 assignment of N reaching the list, answer rates 1 and 1-r
print("\nR3b: SD of r-hat = 1 - n1/n0 from arm sizes (complete-randomization, N reaching the list)")
rng = np.random.default_rng(1)
sd = {}
for N in (1000, 2000, 5000):
    n0 = rng.binomial(N, .5, 20000); n1 = rng.binomial(N - n0, 0.98) # treated lose 2%
    rh = 1 - n1 / n0; sd[N] = dict(mean=float(rh.mean()), sd=float(rh.std()), p_rhat_le_0=float((rh <= 0).mean()))
    # if breakoff is RECORDED by arm (assignment logged before the list page): SE of difference in breakoff rates
    se_rec = np.sqrt(.02 * .98 / (N / 2))
    sd[N]["se_if_recorded"] = float(se_rec)
    print(f"  N={N}: r-hat mean {rh.mean():.4f} sd {rh.std():.4f}  P(r-hat<=0) {sd[N]['p_rhat_le_0']:.2f}   SE if breakoff recorded by arm {se_rec:.4f}")
res["R3b_rhat_noise"] = sd
json.dump(res, open("r3_results.json", "w"), indent=1, default=float)
