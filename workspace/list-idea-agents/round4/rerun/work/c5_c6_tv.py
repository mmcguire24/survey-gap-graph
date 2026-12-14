"""C5 and C6 (b4-OT1): width of the sharp TV(eps) prevalence bounds over the width under TV(eps) plus one-item moves
(|Y1 - Y0| <= 1 for everyone), both with NoLiars and NoFalseConfessions, by the sandbox LP engine (own assumption
class for the one-item restriction). eps = max(TVmin, W1min) + slack, TVmin = engine min_design_effect and
W1min = LP minimum of E|Y1 - Y0| (both under NoLiars + NoFalseConfessions).

C5: random no-design-effect laws, J = 3: shares of the 2(J+1) types (y, z) ~ Dirichlet(0.3), q0(y) = s(y,0)+s(y,1),
q1(y) = s(y,0) + s(y-1,1); slack 0.05; median ratio (bootstrap MC s.e.).
C6: the 31 datasets of listdata.datasets() (engine coordinate), slack 0.01; count with ratio > J, and the max.
"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rr
L = rr.L


class OneItem(L.Assumption):
    relaxes = "A.no_design_effect"

    def apply(self, m):
        m.zero |= np.abs(m.y1 - m.y0) > 1


NOMIS = [L.NoLiars(), L.NoFalseConfessions()]


def analyse(d, slack):
    tvmin = L.min_design_effect(d, NOMIS)
    w1min = L.min_share(d, NOMIS, lambda m: np.abs(m.y1 - m.y0).astype(float))
    eps = max(tvmin, w1min) + slack
    a = L.bounds(d, NOMIS + [L.DesignEffectTV(eps)])
    b = L.bounds(d, NOMIS + [L.DesignEffectTV(eps), OneItem()])
    one_min = L.min_design_effect(d, NOMIS + [OneItem()])
    out = dict(tvmin=tvmin, w1min=w1min, eps=eps, one_item_tvmin=one_min,
               tv=[a.lower, a.upper] if a.feasible else None, one=[b.lower, b.upper] if b.feasible else None)
    if a.feasible and b.feasible:
        wa, wb = a.upper - a.lower, b.upper - b.lower
        out.update(w_tv=wa, w_one=wb, ratio=(wa / wb) if wb > 1e-12 else float("inf"))
    return out


if __name__ == "__main__":
    with rr.Run(__file__, data=[rr.LISTS], seed=5, root=rr.RESULTS) as run:
        rng = np.random.default_rng(5)
        J = 3; NREP = 3000
        rows = []
        for i in range(NREP):
            s = rng.dirichlet(np.full(2 * (J + 1), 0.3)).reshape(J + 1, 2)   # s[y, z]
            q0 = s.sum(1); q1 = np.zeros(J + 2); q1[:J + 1] += s[:, 0]; q1[1:] += s[:, 1]
            d = L.ListData(J, q0.tolist(), q1.tolist(), True, f"rand{i}")
            rows.append(analyse(d, 0.05))
        rat = np.array([r.get("ratio", np.nan) for r in rows])
        ok = rat[np.isfinite(rat)]
        med = float(np.median(ok))
        boot = [np.median(rng.choice(ok, len(ok))) for _ in range(2000)]
        c5 = dict(n=NREP, n_finite=int(len(ok)), n_inf=int(np.isinf(rat).sum()), n_nan=int(np.isnan(rat).sum()),
                  median=med, median_incl_inf=float(np.median(rat[~np.isnan(rat)])), mcse_boot=float(np.std(boot)),
                  max_tvmin=max(r["tvmin"] for r in rows), max_w1min=max(r["w1min"] for r in rows),
                  quartiles=np.quantile(ok, [.25, .5, .75]).tolist())
        real = {}
        for k in rr.D.datasets():
            d = rr.D.load(k, "engine")
            real[k] = dict(J=d.J, **analyse(d, 0.01))
        rr_ = [(k, v["ratio"], v["J"]) for k, v in real.items() if "ratio" in v]
        c6 = dict(n_with_ratio=len(rr_), n_above_J=sum(r > J_ for _, r, J_ in rr_),
                  above_J=[k for k, r, J_ in rr_ if r > J_], max_ratio=max(r for _, r, _ in rr_),
                  argmax=max(rr_, key=lambda x: x[1])[0],
                  infeasible_one_item=[k for k, v in real.items() if v["one"] is None])
        run.save("c5_c6.json", dict(c5=c5, c6=c6, real=real, rand_rows=rows[:200]))
        print(json.dumps(dict(c5=c5, c6=c6), indent=1))
        for k, v in real.items():
            print(k, v["J"], round(v["eps"], 4), v.get("ratio"))
