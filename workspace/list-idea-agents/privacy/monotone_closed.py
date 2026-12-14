"""Idea P1 closed form (no design effect, no false confessions): privacy-monotone liar rates.

With no design effect the truthful holders per control stratum are identified: T_y = F0(y) - F1(y) (Blair-Imai
pi(y,1)); the holders are H_y = T_y / (1 - r_y) <= q0(y). Let rho_y = T_y / q0(y), the truthful-holder share
of stratum y. Liar rates nondecreasing in disclosure risk (order: most disclosing first) give the sharp upper bound
    U_MON = sum_y T_y / max_{y' at least as disclosing as y} rho_{y'}
while Li (2019), whose top stratum is the ceiling, gives sum_y T_y / max(rho_y, rho_J).
Checked against the LP (engine) at fixed rates and against L.li2019."""
import json
import numpy as np
from common import L, MAIN, data
from liars import risk_order, RateBox


def closed(d):
    F0, F1 = np.cumsum(d.q0), np.cumsum(d.q1)[:-1]
    T = F0 - F1
    if np.any(T < -1e-12) or np.any(np.r_[F1[0], F1[1:] - F0[:-1]] < -1e-12):
        return None
    T = np.clip(T, 0, None)
    rho = np.where(d.q0 > 0, T / np.where(d.q0 > 0, d.q0, 1), 0)
    order = risk_order(d)
    rank = {y: i for i, y in enumerate(order)}
    U = 0.0
    for y in range(d.J + 1):
        m = max(rho[yy] for yy in range(d.J + 1) if rank[yy] <= rank[y])
        U += T[y] / m if m > 0 else 0.0
    Uli = sum(T[y] / max(rho[y], rho[d.J]) if max(rho[y], rho[d.J]) > 0 else 0 for y in range(d.J + 1))
    rates = {}
    for y in range(d.J + 1):
        m = max(rho[yy] for yy in range(d.J + 1) if rank[yy] <= rank[y])
        rates[y] = 1 - m if m > 0 else 0.0
    return dict(U_mon=U, U_li_closed=Uli, lower=float(T.sum()), rates=rates, rho=rho.tolist(), order=order)


def main():
    out = {}
    for k in MAIN:
        d = data(k)
        c = closed(d)
        if c is None:
            continue
        lp = L.bounds(d, [L.NoDesignEffect(), L.NoFalseConfessions(), RateBox(c["rates"], c["rates"])])
        li, lam = L.li2019(d)
        out[k] = dict(lower=c["lower"], U_mon=c["U_mon"], U_mon_lp_at_rates=lp.upper, U_li_closed=c["U_li_closed"],
                      U_li_engine=li.upper, order=[int(o) for o in c["order"]],
                      U_anywhere=L.bounds(d, [L.NoDesignEffect(), L.NoFalseConfessions()]).upper)
        print(f"{k:12s} lower {c['lower']:.3f} MON {c['U_mon']:.3f} (LP {lp.upper:.3f}) Li {li.upper:.3f} "
              f"(closed {c['U_li_closed']:.3f}) anywhere {out[k]['U_anywhere']:.3f} order {out[k]['order']}")
    g = np.array([out[k]["U_li_engine"] - out[k]["U_mon"] for k in out])
    wl = np.array([out[k]["U_li_engine"] - out[k]["lower"] for k in out])
    wm = np.array([out[k]["U_mon"] - out[k]["lower"] for k in out])
    summ = dict(n=len(out), n_tighter=int((g > 1e-4).sum()), median_gain=float(np.median(g)), max_gain=float(g.max()),
                mean_width_li=float(wl.mean()), mean_width_mon=float(wm.mean()),
                median_width_ratio=float(np.median(wm[wl > 1e-9] / wl[wl > 1e-9])),
                closed_li_matches_engine=bool(np.allclose([out[k]["U_li_closed"] for k in out],
                                                          [out[k]["U_li_engine"] for k in out], atol=1e-6)),
                closed_mon_matches_lp=bool(np.allclose([out[k]["U_mon"] for k in out],
                                                       [out[k]["U_mon_lp_at_rates"] for k in out], atol=1e-6)))
    print(json.dumps(summ, indent=1))
    json.dump(dict(per_list=out, summary=summ), open("monotone_closed_results.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
