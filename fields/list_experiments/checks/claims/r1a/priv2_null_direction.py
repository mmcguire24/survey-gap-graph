# Run: python3 priv2_null_direction.py   (numpy, scipy; engine at ../../../../../bounds or $LISTLP_DIR). ~1 min.
# Printed on 2026-12-13: observed_down 13, observed_up 1, expected_down_null 10.8845, p_value_down_at_least_obs 0.2384.
# Cleaned self-contained copy of list-idea-agents/privacy/floorseek_null.py (with the helpers of privacy/common.py inlined).
"""Idea P2 null check: is the excess-zeros (downward) shape of the violations more common than sampling noise
under the no-design-effect, no-liar model would make it? For each list, project the treated distribution onto the
Blair-Imai feasible set (L1-closest q1* with q0 fixed, by LP), simulate both arms by multinomial draws at the
real sample sizes, and record whether the simulated data refute the model with only negative pi(y,1)
('down': excess low counts in treatment, fixable by floor seekers) or with a negative pi(y,0) ('up')."""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.environ.get("LISTLP_DIR", os.path.join(HERE, "..", "..", "..", "..", "..", "bounds"))
sys.path.insert(0, ENGINE)
import listlp as L  # noqa: E402
from scipy.optimize import linprog

LISTS = {d["key"]: d for d in json.load(open(os.path.join(ENGINE, "data", "lists.json")))["lists"]}
MAIN = [k for k in LISTS if k != "RIS16_yes"]          # 31 lists, one framing of Mississippi


def data(k):
    d = LISTS[k]
    return L.ListData(d["J"], d["n0"], d["n1"], d["affirmative"], k)


def lr(f):
    """Likelihood ratio P(report r | holder) / P(report r | non-holder) for r = 0..J+1, truthful respondents,
    control count independent of the trait with pmf f on 0..J. Holder reports y0+1, non-holder y0."""
    J = len(f) - 1
    p1 = np.r_[0.0, f]          # holder: report r has prob f(r-1)
    p0 = np.r_[f, 0.0]          # non-holder: report r has prob f(r)
    with np.errstate(divide="ignore", invalid="ignore"):
        out = np.where(p0 > 0, p1 / np.where(p0 > 0, p0, 1), np.inf)
    out[(p1 == 0) & (p0 == 0)] = np.nan
    return out


def posterior(f, pi):
    """Observer's posterior P(trait | report r), r = 0..J+1 (nan where the report has probability 0)."""
    p1 = np.r_[0.0, f]; p0 = np.r_[f, 0.0]
    den = pi * p1 + (1 - pi) * p0
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(den > 0, pi * p1 / den, np.nan)


def privacy_profile(f, pi, tau=0.8):
    """Privacy metrics of a list design with control pmf f, prevalence pi.
    delta_ceiling : share of truthful holders whose report fully discloses them (report J+1)
    eps_int       : max log LR over reports 1..J (finite part of the upward privacy loss)
    eps_at(d)     : smallest eps with P_holder(log LR > eps) <= d   (an (eps, delta) profile for holders)
    p_exposed     : share of truthful holders whose posterior >= tau
    mean_post_gain: E_holder[posterior] - pi"""
    f = np.asarray(f, float); f = f / f.sum()
    J = len(f) - 1
    l = lr(f); post = posterior(f, pi)
    p1 = np.r_[0.0, f]
    logl = np.log(np.where(np.isfinite(l) & (l > 0), l, np.where(np.isinf(l), np.inf, 1e-300)))
    eps_int = float(np.max(logl[1:J + 1])) if J >= 1 else 0.0

    def eps_at(d):
        order = np.argsort(-logl)          # most disclosing first
        mass = 0.0
        for r in order:
            if p1[r] == 0:
                continue
            if mass + p1[r] > d + 1e-12:
                return float(max(logl[r], 0.0))
            mass += p1[r]
        return 0.0
    ok = p1 > 0
    return dict(delta_ceiling=float(f[J]), eps_int=eps_int, eps_at_05=eps_at(0.05), eps_at_10=eps_at(0.10),
                p_exposed=float(p1[ok & (np.nan_to_num(post, nan=0) >= tau)].sum()),
                mean_post_gain=float(np.nansum(p1 * np.nan_to_num(post)) - pi),
                lr=l.tolist(), post=post.tolist())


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
    json.dump(dict(per_list=out, summary=summ), open(os.path.join(HERE, "priv2_null_direction_results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
