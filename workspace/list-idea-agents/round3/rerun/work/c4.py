"""C4: null distribution of the summed 50% lower confidence bound of eps_min over the 31 datasets."""
import sys, json, time
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/rerun/work")
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/sandbox/fields/list_experiments/pipeline")
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/sandbox/bounds")
import listdata as D, listlp as L
from epsforms import cf_taut, own_lp

ALPHA_T = 1 - np.sqrt(0.5)          # per-arm DKW level so the joint band covers with prob >= 0.5


def dkw(n, a=ALPHA_T):
    return np.sqrt(np.log(2 / a) / (2 * n))


def eps_band(q0, q1, c0, c1):
    """min TV(r, p0) over p0 with sup|P0 - F0hat| <= c0, p1 with sup|P1 - F1hat| <= c1, R with P1(y) <= R(y) <= P1(y+1)."""
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)
    nr, n0v, n1v = J + 1, J + 1, J + 2
    off_r, off_0, off_1, off_t = 0, J + 1, 2 * (J + 1), 2 * (J + 1) + J + 2
    nv = off_t + J + 1
    c = np.zeros(nv); c[off_t:] = 0.5
    Aub, bub, Aeq, beq = [], [], [], []
    def row(): return np.zeros(nv)
    for y in range(J + 1):   # t_y >= +-(r_y - p0_y)
        a = row(); a[off_r + y] = 1; a[off_0 + y] = -1; a[off_t + y] = -1; Aub.append(a); bub.append(0)
        a = row(); a[off_r + y] = -1; a[off_0 + y] = 1; a[off_t + y] = -1; Aub.append(a); bub.append(0)
    for off, k in ((off_r, J + 1), (off_0, J + 1), (off_1, J + 2)):
        a = row(); a[off:off + k] = 1; Aeq.append(a); beq.append(1)
    for y in range(J):       # P1(y) - R(y) <= 0 ; R(y) - P1(y+1) <= 0
        a = row(); a[off_1:off_1 + y + 1] = 1; a[off_r:off_r + y + 1] = -1; Aub.append(a); bub.append(0)
        a = row(); a[off_r:off_r + y + 1] = 1; a[off_1:off_1 + y + 2] = -1; Aub.append(a); bub.append(0)
    for y in range(J):       # |P0(y) - F0(y)| <= c0
        a = row(); a[off_0:off_0 + y + 1] = 1; Aub.append(a); bub.append(F0[y] + c0)
        Aub.append(-a); bub.append(-(F0[y] - c0))
    for y in range(J + 1):
        a = row(); a[off_1:off_1 + y + 1] = 1; Aub.append(a); bub.append(F1[y] + c1)
        Aub.append(-a); bub.append(-(F1[y] - c1))
    r = linprog(c, A_ub=np.array(Aub), b_ub=bub, A_eq=np.array(Aeq), b_eq=beq, bounds=(0, None), method="highs")
    assert r.status == 0, r.message
    return max(0.0, r.fun)


def boot_c(q, N, rng, M=200, level=np.sqrt(0.5)):
    """sup-norm band half-width: the `level` quantile of sup_y |F* - Fhat| over M multinomial resamples."""
    F = np.cumsum(q)
    X = rng.multinomial(N, q, size=M) / N
    S = np.abs(np.cumsum(X, 1) - F).max(1)
    return float(np.quantile(S, level))


def basic50(q0, N0, q1, N1, rng, M=200):
    """Basic-bootstrap 50% lower bound: max(0, 2 eps_hat - median(eps*)) (not guaranteed valid at the boundary)."""
    e = cf_taut(q0, q1)
    X0 = rng.multinomial(N0, q0, size=M) / N0; X1 = rng.multinomial(N1, q1, size=M) / N1
    es = [cf_taut(a, b) for a, b in zip(X0, X1)]
    return max(0.0, 2 * e - float(np.median(es)))


def fit_null(n0, n1, iters=20000, tol=1e-13):
    """MLE of pi[y, z] (no design effect, no liars, no false confessions) by EM."""
    J = len(n0) - 1
    pi = np.full((J + 1, 2), 1.0 / (2 * (J + 1)))
    for _ in range(iters):
        E = np.zeros_like(pi)
        E += n0[:, None] * pi / pi.sum(1, keepdims=True).clip(1e-300)
        for t in range(J + 2):
            a = pi[t, 0] if t <= J else 0.0
            b = pi[t - 1, 1] if t >= 1 else 0.0
            s = a + b
            if s > 0:
                if t <= J: E[t, 0] += n1[t] * a / s
                if t >= 1: E[t - 1, 1] += n1[t] * b / s
        new = E / E.sum()
        if np.abs(new - pi).max() < tol:
            pi = new; break
        pi = new
    q0 = pi.sum(1); q1 = np.zeros(J + 2); q1[:J + 1] += pi[:, 0]; q1[1:] += pi[:, 1]
    return pi, q0, q1


if __name__ == "__main__":
    B = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    rng = np.random.default_rng(20261213)
    keys = D.datasets()
    rows, sims_plug, sims_band, sims_boot, sims_basic = {}, [], [], [], []
    t0 = time.time()
    for key in keys:
        d = D.load(key, "engine")
        raw = D.load(key, "raw")
        N0, N1 = int(sum(raw["n0"])), int(sum(raw["n1"]))
        n0 = np.asarray(raw["n0"], float); n1 = np.asarray(raw["n1"], float)
        if not raw.get("affirmative", True):
            n0, n1 = n0[::-1].copy(), n1[::-1].copy()
        assert np.allclose(n0 / n0.sum(), d.q0) and np.allclose(n1 / n1.sum(), d.q1)
        obs_lp = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
        obs_plug = cf_taut(d.q0, d.q1)
        assert abs(obs_lp - obs_plug) < 1e-8
        c0, c1 = dkw(N0), dkw(N1)
        obs_band = eps_band(d.q0, d.q1, c0, c1)
        assert abs(eps_band(d.q0, d.q1, 0.0, 0.0) - obs_plug) < 1e-7
        obs_basic = basic50(d.q0, N0, d.q1, N1, rng)
        obs_boot = eps_band(d.q0, d.q1, boot_c(d.q0, N0, rng), boot_c(d.q1, N1, rng))
        pi, f0, f1 = fit_null(n0, n1)
        assert own_lp(f0, f1) < 1e-8
        sp, sb, sbb, sba = [], [], [], []
        for b in range(B):
            x0 = rng.multinomial(N0, f0) / N0; x1 = rng.multinomial(N1, f1) / N1
            sp.append(cf_taut(x0, x1)); sb.append(eps_band(x0, x1, c0, c1))
            sba.append(basic50(x0, N0, x1, N1, rng))
            sbb.append(eps_band(x0, x1, boot_c(x0, N0, rng), boot_c(x1, N1, rng)))
        sims_plug.append(sp); sims_band.append(sb); sims_boot.append(sbb); sims_basic.append(sba)
        rows[key] = dict(J=d.J, n0=N0, n1=N1, obs_plugin=obs_plug, obs_band50=obs_band, obs_boot50=obs_boot, obs_basic50=obs_basic, null_mean_basic50=float(np.mean(sba)),
                         null_P_basic_positive=float(np.mean(np.array(sba) > 1e-9)), null_P_plugin_positive=float(np.mean(np.array(sp) > 1e-9)), null_mean_boot50=float(np.mean(sbb)),
                         null_P_boot_zero=float(np.mean(np.array(sbb) <= 1e-9)), c0=c0, c1=c1,
                         null_mean_plugin=float(np.mean(sp)), null_mean_band50=float(np.mean(sb)),
                         null_P_band_positive=float(np.mean(np.array(sb) > 1e-9)))
        print(f"{key:12s} obs plug={obs_plug:.4f} band={obs_band:.4f} | null E plug={np.mean(sp):.4f} E band={np.mean(sb):.4f} obs boot={obs_boot:.4f} E boot={np.mean(sbb):.4f} P0={np.mean(np.array(sbb)<=1e-9):.2f} obs basic={obs_basic:.4f} E basic={np.mean(sba):.4f} Ppos plug={np.mean(np.array(sp)>1e-9):.2f}  ({time.time()-t0:.0f}s)", flush=True)
    SP = np.array(sims_plug).sum(0); SB = np.array(sims_band).sum(0); SBB = np.array(sims_boot).sum(0)
    SBA = np.array(sims_basic).sum(0); obsBA = sum(r["obs_basic50"] for r in rows.values())
    obsBB = sum(r["obs_boot50"] for r in rows.values())
    obsP = sum(r["obs_plugin"] for r in rows.values()); obsB = sum(r["obs_band50"] for r in rows.values())
    summ = dict(B=B, alpha_per_arm=ALPHA_T, obs_sum_plugin=obsP, obs_sum_band50=obsB,
                null_sum_plugin_mean=float(SP.mean()), null_sum_plugin_mcse=float(SP.std() / np.sqrt(B)),
                null_sum_plugin_q=[float(x) for x in np.quantile(SP, [0.05, 0.5, 0.95])],
                null_sum_band50_mean=float(SB.mean()), null_sum_band50_mcse=float(SB.std() / np.sqrt(B)),
                null_sum_band50_q=[float(x) for x in np.quantile(SB, [0.05, 0.5, 0.95])],
                obs_sum_boot50=obsBB, null_sum_boot50_mean=float(SBB.mean()), null_sum_boot50_mcse=float(SBB.std() / np.sqrt(B)),
                null_sum_boot50_q=[float(x) for x in np.quantile(SBB, [0.05, 0.5, 0.95])],
                P_null_boot_sum_ge_obs=float(np.mean(SBB >= obsBB)), P_null_boot_sum_ge_0051=float(np.mean(SBB >= 0.051)),
                obs_sum_basic50=obsBA, null_sum_basic50_mean=float(SBA.mean()), null_sum_basic50_mcse=float(SBA.std() / np.sqrt(B)),
                null_sum_basic50_q=[float(x) for x in np.quantile(SBA, [0.05, 0.5, 0.95])],
                P_null_basic_sum_ge_obs=float(np.mean(SBA >= obsBA)), P_null_basic_sum_ge_0051=float(np.mean(SBA >= 0.051)),
                P_null_band_sum_ge_obs=float(np.mean(SB >= obsB)), P_null_plug_sum_ge_obs=float(np.mean(SP >= obsP)),
                P_null_band_sum_ge_0051=float(np.mean(SB >= 0.051)), P_null_plug_sum_ge_0051=float(np.mean(SP >= 0.051)))
    print(json.dumps(summ, indent=1))
    json.dump(dict(summary=summ, per_list=rows), open("../c4_out.json", "w"), indent=1, default=float)
