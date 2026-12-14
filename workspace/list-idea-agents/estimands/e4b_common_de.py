"""E4b. Does a COMMON design effect across treated arms (y1A = y1B = y1AB) rescue identification of the joint
distribution of two sensitive traits in design D4 (control, A, B, A+B)? Same model as e4_joint_traits.py plus the
cross-arm restriction; also a differential version P(any two of y1A, y1B, y1AB differ) <= kappa.
Run: python e4b_common_de.py ; writes e4b_results.json
"""
import json, os
import numpy as np
import e4_joint_traits as E


def analyse_common(J, q, eps, delta, kappa):
    q0, q1A, q1B, q1AB = q
    def mk():
        m = E.build(J, q0, q1A, q1B, q1AB, eps, delta, "D4")
        yA, yB, yAB = m["y1A"], m["y1B"], m["y1AB"]
        if kappa == 0:
            m.kill((yA != yB) | (yA != yAB))
        else:
            m.le((yA != yB) | (yA != yAB), kappa)
        return m
    m = mk()
    zA, zB = m["zA"].astype(float), m["zB"].astype(float)
    r = m.range(zA * zB)
    if r is None:
        return None
    a_rng = m.range(zA)
    lo, hi = np.inf, -np.inf
    for a in np.linspace(a_rng[0], a_rng[1], E.AGRID if a_rng[1] - a_rng[0] > 1e-9 else 1):
        m2 = mk(); m2.eq(zA, a)
        rr = m2.range(zA * zB - a * zB)
        if rr:
            lo, hi = min(lo, rr[0]), max(hi, rr[1])
    return {"P_both": r, "cov": (lo, hi)}


def main():
    out = {}
    for name, kw in (("SIM_clean", {}), ("SIM_de03_liar10", {"de": .03, "liar": .10}), ("SIM_rho-0.4", {"rho": -0.4})):
        J, q, t = E.simulate(**kw)
        res = {"truth": t}
        print(f"\n{name}: truth P(both) {t['P_both']:.4f} cov {t['cov']:+.4f}")
        for eps, delta in ((0.05, 0.0), (0.05, 0.1), (0.1, 0.0)):
            for kappa in (0.0, 0.01, 0.025):
                r = analyse_common(J, q, eps, delta, kappa)
                res[f"eps{eps}_d{delta}_k{kappa}"] = r
                print(f"  eps {eps} delta {delta} kappa {kappa}: " + ("refuted" if r is None else
                      f"P(both) [{r['P_both'][0]:.3f},{r['P_both'][1]:.3f}] cov [{r['cov'][0]:+.3f},{r['cov'][1]:+.3f}]"))
        out[name] = res
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "e4b_results.json"), "w"),
              indent=1, default=str)


if __name__ == "__main__":
    main()
