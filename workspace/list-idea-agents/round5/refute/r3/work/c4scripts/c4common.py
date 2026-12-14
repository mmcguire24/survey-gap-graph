"""Common helpers for agent c4 (round 5). Respondent files are loaded with pandas (they are not in listdata)."""
import os, sys
import numpy as np
import pandas as pd

R5 = "/mnt/project-files/list-idea-agents/round5"
PIPE = os.path.join(R5, "sandbox/fields/list_experiments/pipeline")
sys.path.insert(0, PIPE)
DATA = os.path.join(R5, "seed/data")
C4 = os.path.join(R5, "c4")
WORK = "/mnt/project-files/list-idea-agents/round5/refute/r3/work"
RESULTS = os.path.join(WORK, "c4", "results")
ACCG_J = {1: 4, 2: 3, 3: 4, 4: 3, 5: 4}
ACCG_FILES = {"main": os.path.join(DATA, "accg15_main.csv"), "replication": os.path.join(DATA, "accg15_replication.csv")}
AMJ_FILE = os.path.join(DATA, "amj13_wave2.csv")
# helper code and the listdata file, hashed into every run manifest (runstamp hashes only the main script itself)
HELPERS = [os.path.join(WORK, "c4scripts", "c4common.py"), os.path.join(WORK, "c4scripts", "simplex.py"),
           os.path.join(R5, "sandbox/bounds/data/lists.json")]


def load_accg(wave):
    """ACCG respondents, complete cases on all list treatments, counts, direct answers and the order code.
    On the main wave this gives n = 1014 (Study A 500, Study B 514), the paper's analysis sample."""
    d = pd.read_csv(ACCG_FILES[wave])
    cols = [f"list{k}{s}" for k in range(1, 6) for s in ("treat", "N")] + [f"direct{k}" for k in range(1, 6)]
    d = d.dropna(subset=cols + ["firstbyone"]).copy()
    for c in cols:
        d[c] = d[c].astype(int)
    return d.reset_index(drop=True)


def load_amj():
    return pd.read_csv(AMJ_FILE)


def dim(y, z, w=None):
    y = np.asarray(y, float); z = np.asarray(z, int)
    if w is None:
        a, b = y[z == 1], y[z == 0]
        return a.mean() - b.mean(), np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    w = np.asarray(w, float)
    out, var = 0.0, 0.0
    for s, g in ((1, z == 1), (-1, z == 0)):
        ww = w[g] / w[g].sum(); m = (ww * y[g]).sum()
        out += s * m
        var += (ww ** 2 * (y[g] - m) ** 2).sum()
    return out, np.sqrt(var)


def interaction_contrast(v, za, zb):
    """IC = mean(v|1,1) - mean(v|1,0) - mean(v|0,1) + mean(v|0,0), with cell-wise variance."""
    v = np.asarray(v, float); est = 0.0; var = 0.0
    for a in (0, 1):
        for b in (0, 1):
            g = (za == a) & (zb == b)
            s = 1 if a == b else -1
            est += s * v[g].mean(); var += v[g].var(ddof=1) / g.sum()
    return est, np.sqrt(var)


def cov_form(ya, yb, za, zb):
    """Covariance-form joint estimator IC[(Y_A - m_hat) Y_B], m_hat = mean of Y_A over z_A = 1; delta-method SE."""
    ya = np.asarray(ya, float); yb = np.asarray(yb, float)
    m = ya[za == 1].mean(); n1 = (za == 1).sum()
    icb, _ = interaction_contrast(yb, za, zb)
    est = 0.0; var = 0.0
    for a in (0, 1):
        for b in (0, 1):
            g = (za == a) & (zb == b); s = 1 if a == b else -1
            u = s * (ya[g] * yb[g] - m * yb[g])
            est += u.mean()
            # influence of m_hat: -icb * (n_c/n1) * Y_A for z_A = 1 cells, expressed per cell mean
            if a == 1:
                u = u - icb * (g.sum() / n1) * ya[g]
            var += u.var(ddof=1) / g.sum()
    return est, np.sqrt(var)


def holm(p):
    p = np.asarray(p, float); n = len(p); o = np.argsort(p); adj = np.empty(n); run = 0.0
    for i, k in enumerate(o):
        run = max(run, min(1.0, (n - i) * p[k])); adj[k] = run
    return adj


def cov_form2(ya, yb, za, zb):
    """Doubly centred form IC[(Y_A - m_A)(Y_B - m_B)], m_A = mean of Y_A over z_A = 1 (removes the part of
    interaction-spillover bias that is uncorrelated with Y_A), m_B = overall mean of Y_B (changes the estimand only by
    -m_B * IC[Y_A], which is zero when A is answered before B). Delta-method SE treating m_A, m_B as estimated."""
    ya = np.asarray(ya, float); yb = np.asarray(yb, float)
    mA = ya[za == 1].mean(); mB = yb.mean(); n1 = (za == 1).sum(); n = len(ya)
    icb, _ = interaction_contrast(yb, za, zb); ica, _ = interaction_contrast(ya, za, zb)
    est = 0.0; var = 0.0
    for a in (0, 1):
        for b in (0, 1):
            g = (za == a) & (zb == b); s = 1 if a == b else -1
            u = s * (ya[g] - mA) * (yb[g] - mB)
            est += u.mean()
            u = u - ica * (g.sum() / n) * yb[g]
            if a == 1:
                u = u - icb * (g.sum() / n1) * ya[g]
            var += u.var(ddof=1) / g.sum()
    return est, np.sqrt(var)
