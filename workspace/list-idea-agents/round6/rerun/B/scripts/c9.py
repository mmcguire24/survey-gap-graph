# C9: equilibrium lying among holders; theta ~ U(0,tmax); non-holders truthful; control items truthful in both arms (no design effect).
# Holder at c lies (reports c) iff theta < mu(c+1) - mu(c); a(c) = F(gain).
import numpy as np, json
from scipy.stats import binom
from scipy.optimize import brentq
from common import save, B
M = 400
def posterior(q, a, pi):
    qe = np.concatenate([q, [0.0]])            # q(r), r=0..M (len M+1 = len(q)+1)
    ae = np.concatenate([a, [0.0]])
    qm = np.concatenate([[0.0], q]); am = np.concatenate([[0.0], a])
    h1 = qm*(1-am) + qe*ae
    num = pi*h1; den = num + (1-pi)*qe
    with np.errstate(invalid="ignore", divide="ignore"):
        mu = np.where(den > 0, num/np.where(den>0,den,1), 1.0)  # off-path belief 1 (only holders could be there)
    return mu
def solve(q, pi, tmax, a0, damp=0.5, it=20000):
    a = a0.copy(); supp = q > 0
    for i in range(it):
        mu = posterior(q, a, pi)
        gain = mu[1:] - mu[:-1]
        anew = np.clip(gain/tmax, 0, 1); anew[~supp] = 0
        r = np.max(np.abs(anew - a)[supp])
        a = (1-damp)*a + damp*anew
        if r < 1e-12: break
    return a, r
def designs(pi, J):
    v = J*pi*(1-pi)
    qb = np.zeros(M); qb[:J+1] = binom.pmf(np.arange(J+1), J, pi)
    p = brentq(lambda p: p/(1-p)**2 - v, 1e-9, 0.999)
    qg = (1-p)*p**np.arange(M); qg /= qg.sum()
    return qb, qg
def main():
  rng = np.random.default_rng(9)
  out=[]; wins=0
  for pi in [0.1,0.2,0.4]:
    for J in [3,6]:
      for tmax in [0.25,0.5,1.0]:
        rec = dict(pi=pi,J=J,tmax=tmax)
        for name,q in zip(["binom","geom"], designs(pi,J)):
          shares=[]; res=[]
          for s in range(20):
            a0 = rng.uniform(0,1,M) if s>0 else np.zeros(M)
            a, r = solve(q, pi, tmax, a0)
            shares.append(float(q@a)); res.append(float(r))
          rec[name]=dict(share_min=min(shares), share_max=max(shares), max_resid=max(res),
                         varC=float(np.arange(M)**2@q-(np.arange(M)@q)**2))
        rec["binom_lower"] = rec["binom"]["share_max"] < rec["geom"]["share_min"]
        wins += rec["binom_lower"]; out.append(rec)
        print(pi,J,tmax, round(rec["binom"]["share_min"],4), round(rec["binom"]["share_max"],4), round(rec["geom"]["share_min"],4), round(rec["geom"]["share_max"],4), rec["binom_lower"], "%.1e %.1e"%(rec["binom"]["max_resid"],rec["geom"]["max_resid"]))
  print("binomial lower in", wins, "of 18")
  json.dump(out, open(B+"/c9_rows.json","w"), indent=1)
  save({"id":"C9","value":{"binom_lower":wins,"of":18,"starts":20},"status":"PENDING","note":""})

if __name__=='__main__':
  main()
