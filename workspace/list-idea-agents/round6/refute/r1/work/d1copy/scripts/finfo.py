"""Fisher information helpers for d1 (one-sided privacy frontier, list designs, unknown device)."""
import numpy as np

def M_channel(eps, delta):
    r = np.exp(-eps)
    # outputs: a (reveal non-holder), b (ratio e^eps), c (reveal holder)
    Q0 = np.array([1 - (1 - delta) * r, (1 - delta) * r, 0.0])
    Q1 = np.array([0.0, 1 - delta, delta])
    return Q0, Q1

def I_known(Q0, Q1, pi):
    g = (1 - pi) * Q0 + pi * Q1
    d = Q1 - Q0
    m = g > 0
    return float(np.sum(d[m] ** 2 / g[m]))

def I_star(eps, delta, pi):
    r = np.exp(-eps)
    return delta / pi + (1 - delta) * (1 - r) ** 2 / (pi + (1 - pi) * r) + (1 - (1 - delta) * r) / (1 - pi)

def list_channel(f):
    f = np.asarray(f, float); J = len(f) - 1
    Q0 = np.r_[f, 0.0]; Q1 = np.r_[0.0, f]
    return Q0, Q1

def delta_of(Q0, Q1, eps):
    return float(np.sum(np.maximum(0.0, Q1 - np.exp(eps) * Q0)))

def geom(J, r):
    f = r ** np.arange(J + 1); return f / f.sum()

def I_unknown_list(f, pi, lam):
    """Efficient info for pi per respondent: fraction lam treated (Y=X+T), 1-lam control (Y=X), f unknown (interior)."""
    f = np.asarray(f, float); J = len(f) - 1
    A = np.zeros((J + 2, J + 1))
    for x in range(J + 1):
        A[x, x] += 1 - pi; A[x + 1, x] += pi
    g = A @ f
    Q0, Q1 = list_channel(f); d = Q1 - Q0
    Wg = 1 / g; Wf = 1 / f
    # nuisance directions h with sum(h)=0: basis B (J+1 x J)
    B = np.zeros((J + 1, J)); 
    for k in range(J): B[k, k] = 1; B[J, k] = -1
    AB = A @ B
    H = lam * AB.T @ (Wg[:, None] * AB) + (1 - lam) * B.T @ (Wf[:, None] * B)
    b = lam * AB.T @ (Wg * d)
    return float(lam * d @ (Wg * d) - b @ np.linalg.solve(H, b))

def full_info_matrix(f, pi, lam):
    """Full Fisher info matrix in (pi, f_0..f_{J-1}) with f_J = 1 - sum; used as a cross-check of the projection."""
    f = np.asarray(f, float); J = len(f) - 1
    def probs(theta):
        p = theta[0]; ff = np.r_[theta[1:], 1 - theta[1:].sum()]
        Q0, Q1 = list_channel(ff)
        return np.r_[lam * ((1 - p) * Q0 + p * Q1), (1 - lam) * ff]
    th = np.r_[pi, f[:-1]]
    eps = 1e-6; P = probs(th)
    G = np.array([(probs(th + eps * e) - probs(th - eps * e)) / (2 * eps) for e in np.eye(len(th))])
    m = P > 0
    I = (G[:, m] / P[m]) @ G[:, m].T
    return float(I[0, 0] - I[0, 1:] @ np.linalg.solve(I[1:, 1:], I[1:, 0]))
