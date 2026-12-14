"""Apply the control-variate product estimator (simulate_estimators.est_F) to Aronow, Coppock, Crawford and
Green 2015 (CRAN list, combinedListExps), all 10 list pairs. Compare with raw DiD. Data path from the real-2x2
thread's folder. Run: python3 real_cv_estimator.py -> real_cv_results.json"""
import itertools, json, os
import numpy as np, pyreadr
import simulate_estimators as S
HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "..", "list-idea-agents", "real-2x2", "data", "cran_list", "list", "data", "combinedListExps.rdata")
df = list(pyreadr.read_r(PATH).values())[0]
cols = [f"list{k}treat" for k in range(1, 6)] + [f"list{k}N" for k in range(1, 6)] + [f"direct{k}" for k in range(1, 6)]
df = df.dropna(subset=cols).reset_index(drop=True)
out = dict(n=len(df), pairs=[])
for a, b in itertools.combinations(range(1, 6), 2):
    tA = df[f"list{a}treat"].astype(int).values; tB = df[f"list{b}treat"].astype(int).values
    lab = tA + 2 * tB            # CC 0, TC 1, CT 2, TT 3 (matches S.CELLS order)
    ra = df[f"list{a}N"].astype(int).values; rb = df[f"list{b}N"].astype(int).values
    raw = S.est_F(ra, rb, lab, False); cv = S.est_F(ra, rb, lab, True)
    out["pairs"].append(dict(A=a, B=b, raw_p11=raw[0], raw_se=raw[1], cv_p11=cv[0], cv_se=cv[1],
                             cv_cov=cv[2], cv_cov_se=cv[3]))
    print(a, b, "raw %.3f (%.3f)  cv %.3f (%.3f)  cv cov %.3f (%.3f)" % (raw[0], raw[1], cv[0], cv[1], cv[2], cv[3]))
json.dump(out, open(os.path.join(HERE, "real_cv_results.json"), "w"), indent=1)
