"""b4 / RB1 headline 3 (Gustafson's transparent parametrisation): pi = DiM(phi) + delta, where delta =
mean(q0) - mean(G) is the design effect's mean shift on the control count. phi = (q0, q1) is identified; G (the
treated arm's control-count law) is not, beyond the CDF box ∩ W1 ball. As n -> infinity the posterior of pi is the
conditional prior of pi given phi. Here: the prior is uniform over feasible CDFs F_G (box ∩ L1 ball radius w around
F0), at the plug-in phi of each dataset. Report the central 95% interval of that limiting posterior as a share of
the identified-set width. Uniform-on-L1-ball sampling: Dirichlet(1,...,1) direction with J+1 slots (one slack),
random signs; rejection on the box."""
import numpy as np, otlib as O
import runstamp

SEED, NS, WS = 3, 200000, (0.02, 0.05, 0.10)


def sample_ball(rng, J, w, n):
    e = rng.exponential(size=(n, J + 1))
    x = e[:, :J] / e.sum(1, keepdims=True)          # uniform on {x >= 0, sum x <= 1}
    return w * x * rng.choice([-1.0, 1.0], size=(n, J))


with runstamp.Run(__file__, data=[O.LISTS], seed=SEED, root=O.RESULTS) as run:
    rng = np.random.default_rng(SEED)
    rows = []
    for key in O.D.datasets():
        d = O.D.load(key, coordinate="engine")
        J = d.J; F0, F1 = np.cumsum(d.q0), np.cumsum(d.q1)
        lo, up = F1[:J], F1[1:J + 1]
        s = O.pieces(d.q0, d.q1)
        if s["W1min"] > 0:
            # centre the ball at the closest feasible point and use the remaining budget (same identified set)
            c = np.clip(F0[:J], lo, up)
        else:
            c = F0[:J]
        row = dict(key=key, J=J, by_w={})
        for w in WS:
            ws = w - s["W1min"]
            if ws <= 0:
                continue
            # the identified set: uniform over {F in box : |F - F0|_1 <= w}; for W1min = 0, ball at F0 radius w.
            # for W1min > 0 the feasible set is not a ball around c; use rejection from a ball around c of radius
            # ws + W1min... simpler and exact: sample the larger ball around F0 radius w and reject on the box.
            acc, tries = [], 0
            while sum(len(a) for a in acc) < 20000 and tries < 200:
                X = F0[:J] + sample_ball(rng, J, w, NS)
                ok = np.all((X >= lo - 1e-15) & (X <= up + 1e-15), axis=1)
                acc.append(X[ok]); tries += 1
            X = np.concatenate(acc)
            if len(X) < 2000:
                row["by_w"][w] = dict(n_accepted=int(len(X)))
                continue
            pi = d.q1[J + 1] + (X - F1[:J]).sum(1)
            idset = O.w1_bounds_transport(d.q0, d.q1, w)
            q = np.quantile(pi, [0.025, 0.5, 0.975])
            row["by_w"][w] = dict(n_accepted=int(len(X)), idset=idset, post95=(float(q[0]), float(q[2])),
                                  post_median=float(q[1]),
                                  width_ratio=float((q[2] - q[0]) / (idset[1] - idset[0])),
                                  sd_ratio=float(pi.std() / (idset[1] - idset[0])))
        rows.append(row)
    summ = {}
    for w in WS:
        r = [x["by_w"][w]["width_ratio"] for x in rows if w in x["by_w"] and "width_ratio" in x["by_w"][w]]
        rJ = {J: [x["by_w"][w]["width_ratio"] for x in rows if x["J"] == J and w in x["by_w"] and "width_ratio" in x["by_w"][w]] for J in (3, 4)}
        summ[f"w_{w}"] = dict(n=len(r), median_width_ratio=float(np.median(r)), min=float(np.min(r)), max=float(np.max(r)),
                              by_J={J: dict(n=len(v), median=float(np.median(v))) for J, v in rJ.items() if v})
    run.save("rows.json", rows); run.save("summary.json", summ)
    print(run.stamp)
    import json; print(json.dumps(summ, indent=1))
