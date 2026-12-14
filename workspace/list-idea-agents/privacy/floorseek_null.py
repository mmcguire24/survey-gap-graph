"""Idea P2 null check: is the excess-zeros (downward) shape of the violations more common than sampling noise
under the no-design-effect, no-liar model would make it? For each list, project the treated distribution onto the
Blair-Imai feasible set (L1-closest q1* with q0 fixed, by LP), simulate both arms by multinomial draws at the
real sample sizes, and record whether the simulated data refute the model with only negative pi(y,1)
('down': excess low counts in treatment, fixable by floor seekers) or with a negative pi(y,0) ('up')."""
import json
import numpy as np
from scipy.optimize import linprog
from common import L, MAIN, data, LISTS

rng = np.random.default_rng(20261213)


def project(d):
    """L1-closest treated pmf to d.q1 such that Blair-Imai shares are all >= 0 given d.q0."""
    J = d.J; n = J + 2
    F0 = np.cumsum(d.q0)
    # variables: q (n), t+ (n), t- (n)
    c = np.r_[np.zeros(n), np.ones(2 * n)]
    A_eq = [np.r_[np.ones(n), np.zeros(2 * n)]]; b_eq = [1.0]
    for y in range(n):
        row = np.zeros(3 * n); row[y] = 1; row[n + y] = -1; row[2 * n + y] = 1
        A_eq.append(row); b_eq.append(d.q1[y])
    A_ub, b_ub = [], []
    for y in range(J + 1):
        row = np.zeros(3 * n); row[:y + 1] = 1          # F1(y) <= F0(y)
        A_ub.append(row); b_ub.append(F0[y])
        row = np.zeros(3 * n); row[:y + 1] = -1         # F1(y) >= F0(y-1)
        A_ub.append(row); b_ub.append(-(F0[y - 1] if y else 0.0))
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * (3 * n), method="highs")
    q = np.clip(r.x[:n], 0, None)
    return q / q.sum()


def classify(q0, q1, J):
    F0, F1 = np.cumsum(q0), np.cumsum(q1)[:-1]
    s1 = F0 - F1
    s0 = F1 - np.r_[0.0, F0[:-1]]
    if (s0 < -1e-12).any():
        return "up"
    if (s1 < -1e-12).any():
        return "down"
    return "ok"


def main(reps=2000):
    out = {}
    exp_down = exp_up = 0.0
    obs_down = obs_up = 0
    for k in MAIN:
        d = data(k); dd = LISTS[k]
        n0, n1 = sum(dd["n0"]), sum(dd["n1"])
        q1s = project(d)
        cnt = {"ok": 0, "down": 0, "up": 0}
        for _ in range(reps):
            a = rng.multinomial(n0, d.q0) / n0
            b = rng.multinomial(n1, q1s) / n1
            cnt[classify(a, b, d.J)] += 1
        obs = classify(d.q0, d.q1, d.J)
        out[k] = dict(obs=obs, p_down=cnt["down"] / reps, p_up=cnt["up"] / reps)
        exp_down += cnt["down"] / reps; exp_up += cnt["up"] / reps
        obs_down += obs == "down"; obs_up += obs == "up"
        print(f"{k:12s} observed {obs:5s} null P(down) {cnt['down']/reps:.3f} P(up) {cnt['up']/reps:.3f}")
    # Poisson-binomial tail for observed downs under the null
    ps = np.array([out[k]["p_down"] for k in out])
    sims = (rng.random((20000, len(ps))) < ps).sum(1)
    pu = np.array([out[k]["p_up"] for k in out])
    simu = (rng.random((20000, len(pu))) < pu).sum(1)
    summ = dict(observed_down=obs_down, observed_up=obs_up, expected_down_null=exp_down, expected_up_null=exp_up,
                p_value_down_at_least_obs=float((sims >= obs_down).mean()),
                share_down_among_violations_null=exp_down / (exp_down + exp_up),
                p_value_up_at_most_obs=float((simu <= obs_up).mean()))
    print(json.dumps(summ, indent=1))
    json.dump(dict(per_list=out, summary=summ), open("floorseek_null_results.json", "w"), indent=1)


if __name__ == "__main__":
    main()
