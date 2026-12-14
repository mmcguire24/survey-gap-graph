"""Refuter r3, B3-2 second batch (first batch: b32_refute.py, run 20261213T213924716120Z-c18eca2a).
No bound is computed here; the only relaxation is the idea's own DGM3 (design effect in the both-items cell only),
with NoLiars and NoFalseConfessions kept (no liar or false-confessor exists in the DGM).

G1 equal slack: the factorial under the standard design's assumptions (no design effect in control and one-item
   cells only; multi-item cells then carry no information on pi_k) vs the standard design at its optimal allocation.
   Homoskedastic closed form and the three K = 2 studies.
G2 spring-balance bound: random allocations over all 2^K cells (K = 2, 3, 4), homoskedastic: min per-item
   n Var >= 4 sigma^2?
G3 sampling uncertainty of the real-data gains: multinomial bootstrap of each fielded arm (Cov(Z_A, Z_B) = 0 and
   both Frechet ends), 1000 resamples.
G4 detection vs coverage under an AB-only design effect: closed form (interaction z = bias / SE_main, so the
   test's rejection rate = 1 - coverage of the main-effect Wald interval) and Monte Carlo at several delta, n.
"""
import itertools, json, os, sys
import numpy as np
from scipy.stats import norm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b32_refute import (wls_cov, best_alloc, cells_std, cells_fac, mom, gen, report, D, runstamp, R4)  # noqa


def g1():
    hom = []
    for K in (2, 3, 4):
        std = (1 + np.sqrt(K)) ** 2
        fac_weak = 2 ** (K + 1)               # pi_k from cells {} and {k}, each with share 2^-K
        hom.append(dict(K=K, std_opt=std, fac_equal_strong=4.0, fac_equal_weak=fac_weak,
                        ratio_std_over_fac_strong=std / 4, ratio_std_over_fac_weak=std / fac_weak))
    real = []
    for a, b in (("AALL1", "AALL2"), ("KCG97_1", "KCG97_2"), ("MPY14_1", "MPY14_2")):
        ra, rb = D.load(a, "raw"), D.load(b, "raw")
        _, v0, _ = mom(ra["n0"]); _, vA, _ = mom(ra["n1"]); _, vB, _ = mom(rb["n1"])
        std, _ = best_alloc(cells_std(2), [v0, vA, vB], 2)
        weak = 4 * (v0 + vA) + 4 * (v0 + vB)     # A-criterion, equal quarters, weak assumptions
        real.append(dict(study=a, A_std_opt=std, A_fac_equal_weak=weak, ratio_std_over_fac_weak=std / weak))
    return dict(homoskedastic=hom, real=real,
                note="under the weak assumptions the best factorial allocation puts no one in multi-item cells, "
                     "i.e. it is the standard design: ratio <= 1")


def g2(seed=5, ndraw=3000):
    rng = np.random.default_rng(seed); out = []
    for K in (2, 3, 4):
        cells = cells_fac(K); worst = np.inf
        for _ in range(ndraw):
            w = rng.dirichlet(np.full(len(cells), rng.choice([0.2, 1.0, 5.0])))
            w = np.maximum(w, 1e-9); w /= w.sum()
            try:
                C = wls_cov(cells, w, [1.0] * len(cells), K)
            except np.linalg.LinAlgError:
                continue
            worst = min(worst, float(np.min(np.diag(C)[1:])))
        eq = float(np.min(np.diag(wls_cov(cells, [1 / len(cells)] * len(cells), [1.0] * len(cells), K))[1:]))
        out.append(dict(K=K, designs=ndraw, min_per_item_nvar=worst, factorial_equal=eq, bound=4.0))
    return out


def gains(n0c, nAc, nBc, cov_mode):
    _, v0, n0 = mom(n0c); mA, vA, nA = mom(nAc); mB, vB, nB = mom(nBc)
    m0 = np.arange(len(n0c)) @ (np.asarray(n0c) / n0)
    pA, pB = np.clip(mA - m0, 0, 1), np.clip(mB - m0, 0, 1)
    c = {"lo": max(0, pA + pB - 1) - pA * pB, "zero": 0.0, "hi": min(pA, pB) - pA * pB}[cov_mode]
    vAB = vA + vB - v0 + 2 * c
    N = n0 + nA + nB
    s_opt = (np.sqrt(2 * v0) + np.sqrt(vA) + np.sqrt(vB)) ** 2          # closed form (checked in F2)
    s_fld = np.trace(wls_cov(cells_std(2), [n0 / N, nA / N, nB / N], [v0, vA, vB], 2)[1:, 1:])
    f_eq = np.trace(wls_cov(cells_fac(2), [.25] * 4, [v0, vA, vB, vAB], 2)[1:, 1:])
    return s_opt / f_eq, s_fld / f_eq


def g3(B=1000, seed=7):
    rng = np.random.default_rng(seed); out = []
    for a, b in (("AALL1", "AALL2"), ("KCG97_1", "KCG97_2"), ("MPY14_1", "MPY14_2")):
        ra, rb = D.load(a, "raw"), D.load(b, "raw")
        n0c, nAc, nBc = (np.asarray(x, int) for x in (ra["n0"], ra["n1"], rb["n1"]))
        rec = dict(study=a)
        for mode in ("lo", "zero", "hi"):
            pt = gains(n0c, nAc, nBc, mode); bs = []
            for _ in range(B):
                r = [rng.multinomial(x.sum(), x / x.sum()) for x in (n0c, nAc, nBc)]
                bs.append(gains(*r, mode))
            bs = np.array(bs)
            rec[mode] = dict(point_opt_vs_fac_equal=pt[0], point_fielded_vs_fac_equal=pt[1],
                             ci_opt_vs_fac_equal=np.quantile(bs[:, 0], [.025, .975]).tolist(),
                             ci_fielded_vs_fac_equal=np.quantile(bs[:, 1], [.025, .975]).tolist(),
                             share_below_1=float(np.mean(bs[:, 0] < 1)))
        out.append(rec)
    return out


def g4(reps=2000, seed=11):
    rng = np.random.default_rng(seed); rows = []
    for n, delta in ((1800, 0.05), (1800, 0.10), (1800, 0.20), (1800, 0.30), (5000, 0.10)):
        cover, rej = [], []
        for _ in range(reps):
            st = {}
            for c in ("0", "A", "B", "AB"):
                y = report(rng, *gen(rng, n // 4, .25, .10), c, delta); st[c] = (y.mean(), y.var(ddof=1) / (n // 4))
            eA = (st["A"][0] + st["AB"][0] - st["0"][0] - st["B"][0]) / 2
            se = np.sqrt(sum(v for _, v in st.values())) / 2
            I = st["AB"][0] - st["A"][0] - st["B"][0] + st["0"][0]
            cover.append(abs(eA - .25) <= 1.96 * se); rej.append(abs(I) > 1.96 * 2 * se)
        cover, rej = np.mean(cover), np.mean(rej)
        rows.append(dict(n=n, delta=delta, coverage_A=float(cover), one_minus_coverage=float(1 - cover),
                         interaction_rejection=float(rej), mcse=float(np.sqrt(rej * (1 - rej) / reps))))
    return dict(rows=rows, closed_form="AB-only mean shift D at equal allocation: bias(pi_k) = D/2 for every k, "
                "interaction mean = D, SE(interaction) = 2 SE(main effect), so z_interaction = bias/SE_main and "
                "rejection rate = P(|N(bias/SE,1)| > 1.96) = 1 - coverage of the main-effect Wald interval")


if __name__ == "__main__":
    with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH], seed=5,
                      root=os.path.join(R4, "refute/r3/work/results")) as run:
        for nm, f in (("G1_equal_slack", g1), ("G2_bound", g2), ("G3_bootstrap", g3), ("G4_detect", g4)):
            r = f(); run.save(nm + ".json", r)
            print(nm, json.dumps(r, default=str)[:3000], flush=True)
