# Run: python3 e1b_sim.py (several minutes). 2026-12-13 printed: S3 deflation 10% pop eps_min 0.0055 rejection 0.032; S4 +uniform 10% 0.0016 / 0.009; S6 top 5% treated only 0.0157 / 0.168; S7 top 10% treated only 0.0650 / 0.999.
"""E1b. Simulations that do NOT assume the error is list-consistent or arm-symmetric.
DGP: J = 4 independent control items with p = (.2, .5, .6, .8); trait z ~ Bern(.3) independent of controls.
Scenarios mix design effects and error processes; we report the population eps_min (smallest design-effect share,
no liars, no false confessions) and the rejection rate of a Bonferroni Blair-Imai cell test (any estimated
pi(y, z) significantly < 0, alpha .05 over 2(J+1) cells) at n = 1000 per arm, 2000 reps."""
import numpy as np, json, xlp
from scipy.stats import norm
L = xlp.L
rng = np.random.default_rng(7)
J, p, pi = 4, np.array([.2, .5, .6, .8]), 0.3


def pop(scn, a):
    # exact population distributions by enumeration over 2^J * 2 latent states
    q0, q1 = np.zeros(J + 1), np.zeros(J + 2)
    for bits in range(2 ** J):
        x = np.array([(bits >> i) & 1 for i in range(J)])
        pr = np.prod(np.where(x, p, 1 - p))
        y0 = x.sum()
        for z, pz in ((0, 1 - pi), (1, pi)):
            w = pr * pz
            # design effect: with share de, respondents with y0 >= 1 drop one item when treated
            de = a.get("de", 0.0)
            outs1 = [(y0 + z, 1 - de), (max(y0 - 1, 0) + z, de)]
            outs0 = [(y0, 1.0)]
            # error, both arms or treated only
            def err(outs, arm):
                top = a.get("top", 0.0) if (arm == 1 or not a.get("top_treated_only")) else 0.0
                un = a.get("unif", 0.0)
                K = J + 1 + arm
                res = [(y, pr_ * (1 - top - un)) for y, pr_ in outs]
                res += [(K - 1, top)] + [(y, un / K) for y in range(K)]
                return res
            for y, pp in err(outs0, 0):
                q0[y] += w * pp
            for y, pp in err(outs1, 1):
                q1[y] += w * pp
    return q0, q1


def bi_test(n0, n1):
    q0, q1 = n0 / n0.sum(), n1 / n1.sum()
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    N0, N1 = n0.sum(), n1.sum()
    zc = norm.ppf(1 - 0.05 / (2 * (J + 1)))
    for y in range(J + 1):
        d1 = F0[y] - F1[y]
        s1 = np.sqrt(F0[y] * (1 - F0[y]) / N0 + F1[y] * (1 - F1[y]) / N1) + 1e-12
        F0m = F0[y - 1] if y else 0.0
        d0 = F1[y] - F0m
        s0 = np.sqrt(F1[y] * (1 - F1[y]) / N1 + F0m * (1 - F0m) / N0) + 1e-12
        if d1 / s1 < -zc or (y and d0 / s0 < -zc):
            return True
    return False


scen = {"S0 clean": {}, "S1 top 3% both arms (BCI)": {"top": .03}, "S2 uniform 5% both arms (BCI)": {"unif": .05},
        "S3 deflation DE 10%": {"de": .10}, "S4 = S3 + uniform 10%": {"de": .10, "unif": .10},
        "S5 = S3 + top 5%": {"de": .10, "top": .05},
        "S6 top 5% treated arm only": {"top": .05, "top_treated_only": True},
        "S7 top 10% treated arm only": {"top": .10, "top_treated_only": True}}
res = {}
for name, a in scen.items():
    q0, q1 = pop(name, a)
    d = L.ListData(J, q0, q1, True)
    em = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
    rej = 0
    R = 2000
    for _ in range(R):
        n0 = rng.multinomial(1000, q0); n1 = rng.multinomial(1000, q1)
        rej += bi_test(n0, n1)
    dim = float(np.arange(J + 2) @ q1 - np.arange(J + 1) @ q0)
    res[name] = {"pop_eps_min": em, "reject_rate": rej / R, "DiM": dim}
    print(f"{name:32s} pop eps_min {em:.4f}  BI-test rejection {rej / R:.3f}  DiM {dim:.3f} (truth {pi})")
json.dump(res, open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "e1b_results.json"), "w"), indent=1)
