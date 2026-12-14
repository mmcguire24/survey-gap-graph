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
import json
import numpy as np
from common import data, posterior
from frontier import min_var, var_rr1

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
    json.dump(out, open("hybrid_results.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
