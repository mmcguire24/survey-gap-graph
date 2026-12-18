# C8: D+ = max_{c: q(c)>0} [mu(c+1)-mu(c)], mu(r) = pi q(r-1)/(pi q(r-1)+(1-pi) q(r)), q = control-arm pmf (engine coordinate)
import numpy as np, json
from common import save, B
import listdata as D
rows=[]
for k in D.datasets():
    d = D.load(k, coordinate="engine")
    q = np.asarray(d.q0, float); J = d.J
    dim = d.dim; pi = min(max(dim, 0.01), 0.99)
    qq = np.concatenate([[0.0], q, [0.0]])  # qq[r+1] = q(r), r=-1..J+1
    def mu(r):
        a = pi*qq[r]; b = (1-pi)*qq[r+1]
        return a/(a+b)
    steps = [(c, mu(c+1)-mu(c)) for c in range(J+1) if q[c] > 0]
    cstar, Dp = max(steps, key=lambda t: t[1])
    rows.append(dict(key=k, J=J, dim=dim, pi=pi, clipped=(pi!=dim), Dplus=Dp, ratio=Dp*(J+1), argmax_c=cstar,
                     at_ceiling=(cstar==J), zero_cells=int((q==0).sum())))
Dp = np.array([r["Dplus"] for r in rows]); ra = np.array([r["ratio"] for r in rows])
summ = dict(n=len(rows), median_Dplus=float(np.median(Dp)), median_ratio=float(np.median(ra)),
            min_ratio=float(ra.min()), max_ratio=float(ra.max()), n_clipped=sum(r["clipped"] for r in rows),
            n_ge_0p5=int((Dp>=0.5-1e-12).sum()), n_max_at_ceiling=sum(r["at_ceiling"] for r in rows))
print(json.dumps(summ, indent=1))
for r in rows: print(r["key"], r["J"], round(r["pi"],3), round(r["Dplus"],3), round(r["ratio"],2), r["argmax_c"], r["zero_cells"])
json.dump(rows, open(B+"/c8_rows.json","w"), indent=1)
save({"id":"C8","value":summ,"status":"PENDING","note":""})
