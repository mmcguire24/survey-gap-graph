# Run: python3 priv4_hybrid.py   (numpy, scipy; engine at ../../../../../bounds or $LISTLP_DIR). ~2 s.
# Printed on 2026-12-13: hybrid GLYNN13 e^eps<=3 rho 0.49 rmse 0.1660; hybrid RIS16 e^eps<=3 rho 0.32 rmse 0.1168; RR1 e^eps=3 rmse 0.0599.
# Cleaned self-contained copy of list-idea-agents/privacy/hybrid.py with the helpers of privacy/common.py and frontier.py inlined.
"""Idea P4: forced-count hybrid list (list + randomized response) and privacy-rational liars.

Design H(f, rho, g): each respondent privately rolls a die; with probability rho she reports a count drawn from g
(uniform on 0..J+1 here) instead of her count. Holder report pmf (1-rho) f(r-1) + rho g(r), non-holder
(1-rho) f(r) + rho g(r): every LR is finite, so H is a genuine (eps, 0) one-sided LDP mechanism, unlike any plain list.
Identification: q_true = (q_obs - rho g) / (1 - rho) in both arms, so every engine bound carries over unchanged in
the population; the price is variance x 1/(1-rho)^2.
Behaviour model for the simulation (DGP): pi = 0.2, trait independent of control count; non-holders truthful;
a holder whose truthful report r would give the naive observer posterior post(r) >= tau_i lies (omits the
sensitive item, reporting r - 1), tau_i ~ Uniform(0.3, 1); forced reports cannot be changed. Under one-sided RR a
holder lies (says no) when post(yes) >= tau_i. Bias of the difference in means and RMSE at N = 1000."""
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



def min_var(J, eps, delta, ngrid=400):
    y = np.arange(J + 1, dtype=float)
    best = (np.inf, None)
    A_ub, b_ub = [], []
    for r in range(1, J + 1):                    # f(r-1) - e^eps f(r) <= 0
        row = np.zeros(J + 1); row[r - 1] = 1; row[r] = -np.exp(eps); A_ub.append(row); b_ub.append(0.0)
    row = np.zeros(J + 1); row[J] = 1; A_ub.append(row); b_ub.append(delta)
    for m in np.linspace(0, J, ngrid):
        r = linprog(y ** 2, A_ub=A_ub, b_ub=b_ub, A_eq=[np.ones(J + 1), y], b_eq=[1.0, m],
                    bounds=[(0, None)] * (J + 1), method="highs")
        if r.status == 0:
            v = r.fun - m * m
            if v < best[0]:
                best = (v, r.x)
    return best


def delta_min(eps, J):
    a = np.exp(-eps)
    return a ** J * (1 - a) / (1 - a ** (J + 1))


def var_list(V0, pi, N):
    return 2 * (2 * V0 + pi * (1 - pi)) / N


def var_rr1(eps, pi, N):
    a = np.exp(-eps); lam = pi + (1 - pi) * a
    return lam * (1 - lam) / (N * (1 - a) ** 2)


def var_warner(eps, pi, N):
    p = np.exp(eps) / (1 + np.exp(eps))
    return (pi * (1 - pi) + p * (1 - p) / (2 * p - 1) ** 2) / N




PI, N = 0.2, 1000
TAU = np.linspace(0.3, 1.0, 7001)          # uniform threshold grid


def p_lie(post):
    """P(tau <= post) for tau ~ U(0.3, 1)."""
    return float(np.clip((post - 0.3) / 0.7, 0, 1))


def list_design(f, rho=0.0, J=None):
    f = np.asarray(f, float); f = f / f.sum(); J = len(f) - 1
    g = np.ones(J + 2) / (J + 2)
    p1 = (1 - rho) * np.r_[0, f] + rho * g          # holder report pmf
    p0 = (1 - rho) * np.r_[f, 0] + rho * g          # non-holder
    with np.errstate(divide="ignore", invalid="ignore"):
        lr = np.where(p0 > 0, p1 / p0, np.inf)
    with np.errstate(divide='ignore', invalid='ignore'):
        post = PI * p1 / (PI * p1 + (1 - PI) * p0)
    eps = float(np.log(np.max(lr[1:])))
    delta = float(f[J] * (1 - rho)) if rho == 0 else 0.0
    # lying probability among holders not forced: truthful report y0+1 has posterior post[y0+1]
    lie = sum(f[y] * p_lie(post[y + 1]) for y in range(J + 1) if f[y] > 0)
    bias = -PI * lie                                  # deconvolved DiM: E = pi (1 - lie)
    y = np.arange(J + 1); V0 = f @ y ** 2 - (f @ y) ** 2
    # variance of observed counts per arm under the mixture, then deconvolution
    yy = np.arange(J + 2)
    obs0 = (1 - rho) * np.r_[f, 0] + rho * g
    m1 = PI * p1 + (1 - PI) * p0
    var = (obs0 @ yy ** 2 - (obs0 @ yy) ** 2 + m1 @ yy ** 2 - (m1 @ yy) ** 2) / (N / 2) / (1 - rho) ** 2
    return dict(eps=eps, e_eps=float(np.exp(eps)), delta=delta, p_lie=lie, bias=bias, se=float(np.sqrt(var)),
                rmse=float(np.sqrt(bias ** 2 + var)), max_post=float(np.nanmax(post[1:])), e_eps_int=float(np.nanmax(lr[1:J + 1])))


def rr1(eps):
    a = np.exp(-eps)
    post_yes = PI / (PI + (1 - PI) * a)
    lie = p_lie(post_yes)
    lam_true = PI * (1 - lie) + (1 - PI) * a + PI * lie * 0        # liars say no
    est = (lam_true - a) / (1 - a)
    var = lam_true * (1 - lam_true) / (N * (1 - a) ** 2)
    return dict(e_eps=float(np.exp(eps)), p_lie=lie, bias=est - PI, se=float(np.sqrt(var)),
                rmse=float(np.sqrt((est - PI) ** 2 + var)), max_post=post_yes)


def main():
    out = {}
    designs = {k: data(k).q0 for k in ("GLYNN13", "KCG97_1", "RIS16", "Coppock17")}
    for k, f in designs.items():
        out[f"real:{k}"] = list_design(f)
    for e3 in (2.0, 3.0, 5.0):
        eps = np.log(e3)
        v, f = min_var(4, eps, 0.05, ngrid=200)
        f = np.clip(f, 0, None); f[f < 1e-9] = 0
        out[f"frontier J4 e^eps={e3} delta=.05"] = list_design(np.clip(f, 0, None))
        # hybrid on the Glynn13 design: smallest rho reaching LR <= e3
        for k in ("GLYNN13", "RIS16"):
            f0 = designs[k]
            for rho in np.linspace(0.01, 0.9, 179):
                r = list_design(f0, rho)
                if r["e_eps"] <= e3 + 1e-9:
                    r["rho"] = float(rho); out[f"hybrid {k} e^eps<={e3}"] = r; break
        out[f"RR1 e^eps={e3}"] = rr1(eps)
    for k, r in out.items():
        print(f"{k:34s} e^eps {r.get('e_eps', float('nan')):8.2f} (interior {r.get('e_eps_int', float('nan')):6.2f}) delta {r.get('delta', 0):.3f} "
              f"rho {r.get('rho', 0):.2f} maxpost {r['max_post']:.2f} P(lie|holder) {r['p_lie']:.3f} "
              f"bias {r['bias']:+.4f} se {r['se']:.4f} rmse {r['rmse']:.4f}")
    json.dump(out, open(os.path.join(HERE, "priv4_hybrid_results.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
