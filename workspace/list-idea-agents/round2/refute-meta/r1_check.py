"""Refuter checks for EXP2. Reads the transcribed BCM appendix G rows (data only)."""
import csv, json, sys
import numpy as np
from scipy import stats, optimize, integrate

CSV = sys.argv[1]
rows = list(csv.DictReader(open(CSV)))
out = {}

def dl(y, v):
    w = 1/v; mf = w@y/w.sum(); Q = w@(y-mf)**2; k = len(y)
    t2 = max(0.0, (Q-(k-1))/(w.sum()-(w**2).sum()/w.sum()))
    ws = 1/(v+t2); return ws@y/ws.sum(), np.sqrt(1/ws.sum()), t2

def reml(y, v):
    def nll(lt):
        t2 = np.exp(lt); w = 1/(v+t2); mu = w@y/w.sum()
        return 0.5*(np.sum(np.log(v+t2)) + np.log(w.sum()) + w@(y-mu)**2)
    r = optimize.minimize_scalar(nll, bounds=(-20, 0), method="bounded"); t2 = np.exp(r.x)
    w = 1/(v+t2); mu = w@y/w.sum(); return mu, np.sqrt(1/w.sum()), t2

def hk(y, v, t2):
    w = 1/(v+t2); mu = w@y/w.sum(); k = len(y)
    s2 = w@(y-mu)**2/(k-1); return mu, np.sqrt(s2/w.sum()), k-1

def bayes_flat(y, v):
    # BCM: flat priors on mu, tau>=0 (uniform). Marginal posterior of tau, then mu|tau normal.
    taus = np.linspace(1e-5, 0.5, 4000)
    def logp(t):
        w = 1/(v+t**2); mu = w@y/w.sum()
        return -0.5*np.sum(np.log(v+t**2)) - 0.5*np.log(w.sum()) - 0.5*w@(y-mu)**2
    lp = np.array([logp(t) for t in taus]); p = np.exp(lp-lp.max()); p /= p.sum()
    # mixture of normals for mu
    grid = np.linspace(-0.6, 0.6, 6001); dens = np.zeros_like(grid)
    for t, pt in zip(taus[::4], p.reshape(-1, 4).sum(1)):
        w = 1/(v+t**2); m = w@y/w.sum(); s = np.sqrt(1/w.sum())
        dens += pt*stats.norm.pdf(grid, m, s)
    dens /= dens.sum(); cdf = np.cumsum(dens)
    mean = grid@dens; sd = np.sqrt(((grid-mean)**2)@dens)
    q = lambda a: grid[np.searchsorted(cdf, a)]
    return mean, sd, (q(0.025), q(0.975)), (q(0.05), q(0.95))

DOM = {"G.1 vote buying": -1, "G.6 voter turnout": 1, "G.4 religious prejudice": -1}
for dom, sgn in DOM.items():
    r = [x for x in rows if x["table"] == dom]
    for label, keep in [("all", r), ("dedup", [x for x in r if not (dom.startswith("G.1") and x["row"] in ("10", "12"))])]:
        d = np.array([float(x["direct"]) for x in keep]); l = np.array([float(x["list"]) for x in keep])
        v = np.array([float(x["direct_se"])**2+float(x["list_se"])**2 for x in keep]); y = d-l
        m1, s1, t1 = dl(y, v); m2, s2, t2 = reml(y, v); m3, s3, df = hk(y, v, t2)
        mb, sb, ci95, ci90 = bayes_flat(y, v)
        # one-sided breakdown in the expected direction: eta* = sgn*mu - z*se (normal) or t
        e = {"DL": sgn*m1-1.645*s1, "REML": sgn*m2-1.645*s2, "REML_HK_t": sgn*m3-stats.t.ppf(.95, df)*s3,
             "Bayes_flat_q": (sgn*ci90[1] if sgn < 0 else ci90[0])*sgn*(-1) if False else None}
        e["Bayes_flat_q"] = (-ci90[1]) if sgn < 0 else ci90[0]   # distance from 0 of the 90% one-sided bound
        out[f"{dom}|{label}"] = dict(k=len(y), DL=[round(m1, 4), round(s1, 4), round(np.sqrt(t1), 4)],
                                     REML=[round(m2, 4), round(s2, 4), round(np.sqrt(t2), 4)],
                                     HK_se=round(s3, 4), Bayes=[round(mb, 4), round(sb, 4), [round(c, 3) for c in ci95]],
                                     eta_star={k_: round(max(0, v_), 4) for k_, v_ in e.items()})
        print(dom, label, out[f"{dom}|{label}"])

# 2. analytic coverage of a naive RE CI under a common bias b: Phi(1.96-b/se)-Phi(-1.96-b/se), se ~ c/sqrt(K)
def cov(b, se): return stats.norm.cdf(1.96-b/se)-stats.norm.cdf(-1.96-b/se)
# EXP2 sim: per-study var = se_l^2+se_d^2 (E ~ 0.0043+0.00017) + tau^2 (0.05^2 + var(m)), b = E|N(.015,.01)|
b = np.mean(np.abs(np.random.default_rng(1).normal(0.015, 0.01, 10**6)))
for K in (10, 30, 100, 300):
    vk = 1/np.mean(1/(np.random.default_rng(2).uniform(.04, .09, 10**5)**2 + 0.0125**2 + 0.05**2 + 0.0075**2))
    print("analytic coverage K", K, round(cov(b, np.sqrt(vk/K)), 3))
    out[f"analytic_cov_K{K}"] = round(cov(b, np.sqrt(vk/K)), 3)

# 3. Armstrong-Kolesar bias-aware CI half-length vs mu +- (eta + 1.96 se): cv solves Phi(-cv + t)+Phi(-cv - t)... 
def ak_cv(t, a=0.05):
    f = lambda c: stats.norm.cdf(-c+t)+stats.norm.cdf(-c-t)-a  # |N(t,1)| > c prob = a
    return optimize.brentq(f, 0, t+10)
for t in (0.5, 1, 2):
    print("AK: eta/se", t, "cv", round(ak_cv(t), 3), "naive", round(t+1.96, 3))
    out[f"AK_cv_t{t}"] = [round(ak_cv(t), 3), round(t+1.96, 3)]

# 4. Inflation mechanisms for low-prevalence items (vote buying): uniform careless responding (BCI 2019, Ahlquist 2018)
# a share r answer uniformly on 0..J (control) and 0..J+1 (treated): DiM bias = r*(0.5 - pi)
# top-biased: share r of treated answer J+1: bias = r*(J+1 - E[Y1|attentive]) with E[Y1] ~ J/2+pi (rough)
for pi in (0.05, 0.15, 0.25):
    J = 4
    r_unif = 0.047/(0.5-pi); r_top = 0.047/(J+1-(J*0.5+pi))
    print(f"pi={pi}: careless share to reach eta*=4.7pp: uniform {r_unif:.3f}, top-biased {r_top:.4f}")
    out[f"inflation_share_pi{pi}"] = [round(r_unif, 3), round(r_top, 4)]
json.dump(out, open(sys.argv[2], "w"), indent=1)
