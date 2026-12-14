"""Shared helpers for the privacy idea scripts: load the 32 lists, privacy metrics of a control-count distribution."""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "..", "engine")
sys.path.insert(0, ENGINE)
import listlp as L  # noqa: E402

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
