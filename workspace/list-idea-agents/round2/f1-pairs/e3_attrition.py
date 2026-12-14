"""E3. Liars + randomization failure through treated-arm breakoff (online lists): monotone breakoff s1 <= s0
(nobody breaks off the control list because of the list; control attrition zero or ignorable), breakoff share r
of everyone, leavers' types free or holders only. Target: prevalence in the randomized population.
(a) r_min: smallest breakoff share that makes the Blair-Imai model (no design effect, no liars, no false
    confessions) fit, against eps_min (the design-effect share needed) and the observed arm-size deficit.
(b) bounds with breakoff caps, alone and with liars."""
import json, numpy as np, xlp
from scipy.stats import norm

def stay_share(m):
    return m.vec((m.s == 0).astype(float))

ratio = {"AALL1": 2.0, "AALL2": 2.0}     # control arm shared with a second treated arm (3 arms)
out = {}
print(f"{'list':11s} {'eps_min':>7s} {'r_free':>7s} {'r_hold':>7s} {'deficit':>8s} {'z':>6s} | BI@eps  | r<=.02 free | r<=.02 hold | r<=.05 hold | L.1+r.02 hold")
for k in xlp.LISTS:
    d = xlp.data(k)
    D = xlp.LISTS[k]
    n0, n1 = sum(D["n0"]), sum(D["n1"]) * ratio.get(k, 1.0)
    deficit = 1 - n1 / n0
    N = n0 + n1
    zstat = (n0 - n1) / np.sqrt(N) if k not in ratio else np.nan
    e = xlp.min_of(d, xlp.moved, eps="free", liar=None, nofc=True)
    r_free = xlp.min_of(d, stay_share, eps=None, liar=None, nofc=True, attr=1.0)
    r_hold = xlp.min_of(d, stay_share, eps=None, liar=None, nofc=True, attr=1.0, attr_holders=True)
    b0 = xlp.bounds(d, eps=e + 1e-9, liar=None)
    bf2 = xlp.bounds(d, eps=e + 1e-9, liar=None, attr=0.02)
    bh2 = xlp.bounds(d, eps=e + 1e-9, liar=None, attr=0.02, attr_holders=True)
    bh5 = xlp.bounds(d, eps=e + 1e-9, liar=None, attr=0.05, attr_holders=True)
    blh = xlp.bounds(d, eps=e + 1e-9, liar=0.10, attr=0.02, attr_holders=True)
    bl = xlp.bounds(d, eps=e + 1e-9, liar=0.10)
    # rescue without any design effect, using breakoff only (holders) at r = r_hold
    out[k] = dict(eps_min=e, r_min_free=r_free, r_min_holders=r_hold, arm_deficit=deficit, deficit_z=zstat,
                  BI=b0, r02_free=bf2, r02_hold=bh2, r05_hold=bh5, liars10=bl, liars10_r02_hold=blh)
    f = lambda b: f"{b[0]:.3f},{b[1]:.3f}" if b else "refuted"
    print(f"{k:11s} {e:7.4f} {r_free if r_free is not None else np.nan:7.4f} {r_hold if r_hold is not None else np.nan:7.4f} {deficit:8.3f} {zstat:6.2f} | {f(b0)} | {f(bf2)} | {f(bh2)} | {f(bh5)} | {f(blh)}")
rej = [k for k, r in out.items() if r["eps_min"] > 1e-7]
summ = {
    "lists_refuting_BI": len(rej),
    "rescued_by_breakoff_free_r<=deficit": [k for k in rej if out[k]["r_min_free"] is not None and out[k]["r_min_free"] <= max(out[k]["arm_deficit"], 0)],
    "rescued_by_holder_breakoff_r<=deficit": [k for k in rej if out[k]["r_min_holders"] is not None and out[k]["r_min_holders"] <= max(out[k]["arm_deficit"], 0)],
    "r_min_free_over_eps_min_median": float(np.median([out[k]["r_min_free"] / out[k]["eps_min"] for k in rej if out[k]["r_min_free"] is not None])),
    "r_min_holders_infeasible": [k for k in rej if out[k]["r_min_holders"] is None],
    "median_width_r02_free_minus_BI": float(np.median([out[k]["r02_free"][1] - out[k]["r02_free"][0] - (out[k]["BI"][1] - out[k]["BI"][0]) for k in out])),
    "median_width_r02_hold_minus_BI": float(np.median([out[k]["r02_hold"][1] - out[k]["r02_hold"][0] - (out[k]["BI"][1] - out[k]["BI"][0]) for k in out])),
    "median_width_r05_hold_minus_BI": float(np.median([out[k]["r05_hold"][1] - out[k]["r05_hold"][0] - (out[k]["BI"][1] - out[k]["BI"][0]) for k in out])),
    "interaction_L_r02hold": float(np.median([(out[k]["liars10_r02_hold"][1]-out[k]["liars10_r02_hold"][0]) - (out[k]["liars10"][1]-out[k]["liars10"][0]) - (out[k]["r02_hold"][1]-out[k]["r02_hold"][0]) + (out[k]["BI"][1]-out[k]["BI"][0]) for k in out])),
}
print(json.dumps(summ, indent=1))
json.dump({"per_list": out, "summary": summ}, open("e3_results.json", "w"), indent=1, default=float)
