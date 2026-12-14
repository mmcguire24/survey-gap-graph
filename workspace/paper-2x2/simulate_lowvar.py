"""Add-on to simulate_estimators.py: same DGP for (Z_A, Z_B), but low-variance control lists (Glynn 2013 style:
negatively correlated items keep the control count near J/2). Control count = 2 + e, e in {-1, 0, 1} with
probabilities (0.1, 0.8, 0.1), independent across lists (variance 0.2 vs about 1.2 in the main DGP).
SYNTHETIC DATA ONLY. Run: python3 simulate_lowvar.py -> simulate_lowvar_results.json"""
import json, os
import numpy as np
import simulate_estimators as S

def main(reps=1000, n=10000, rho=0.5):
    rng = np.random.default_rng(S.SEED + 1)
    p11_t, cov_t = S.truth(rho)
    res = {k: ([], [], [], []) for k in ("F_raw", "F_cv", "S1_cv")}
    for _ in range(reps):
        _, za, _, zb = S.draw(rng, n, rho)
        ya = 2 + rng.choice([-1, 0, 1], size=n, p=[.1, .8, .1])
        yb = 2 + rng.choice([-1, 0, 1], size=n, p=[.1, .8, .1])
        lab = S.cells(n, rng)
        tA = np.array([c[0] for c in S.CELLS])[lab]; tB = np.array([c[1] for c in S.CELLS])[lab]
        ra, rb = ya + tA * za, yb + tB * zb
        for cv, k in ((False, "F_raw"), (True, "F_cv")):
            p, s, c, sc, _, _ = S.est_F(ra, rb, lab, cv)
            for l, v in zip(res[k], (p, s, c, sc)): l.append(v)
        vals = S.est_S1(ya + tA * za + tB * zb, lab, True)
        for l, v in zip(res["S1_cv"], vals): l.append(v)
    out = dict(n=n, rho=rho, reps=reps, p11=p11_t, cov=cov_t)
    for k, (p, s, c, sc) in res.items():
        out[k] = dict(p11=S.summarise(p, s, p11_t), cov=S.summarise(c, sc, cov_t),
                      n_for_80pct_power_cov=int(np.ceil((np.std(c, ddof=1) * np.sqrt(n) * 2.8016 / cov_t) ** 2)))
    return out

if __name__ == "__main__":
    r = main()
    json.dump(r, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "simulate_lowvar_results.json"), "w"), indent=1)
    print(json.dumps(r, indent=1))
