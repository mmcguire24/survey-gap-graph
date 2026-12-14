"""Aggregate the stamped simulation outputs into the headline numbers (each headline cites this run)."""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import RESULTS, LISTS
import runstamp

EPS_RUN = os.path.join(RESULTS, "20261213T174352205221Z-29210961", "sim_epsmin.json")
BD_RUN = os.path.join(RESULTS, "20261213T180848275523Z-3fd86788", "sim_breakdown.json")


def below(r, k, floor):
    p, se = r[k][0], r[k][1]
    return p < 0.95 - 2 * max(se, floor)


if __name__ == "__main__":
    with runstamp.Run(__file__, data=[EPS_RUN, BD_RUN, LISTS], root=RESULTS) as run:
        E = json.load(open(EPS_RUN)); A = E["rows"]
        out = {"eps_min": {}, "breakdown": {}}
        o = out["eps_min"]
        o["cells"] = len(A)
        for m in ("widen", "boot", "proj"):
            o[m + "_cells_below_nominal"] = int(sum(below(r, m + "_cov", np.sqrt(.95 * .05 / r["R"])) for r in A))
            o[m + "_min_coverage"] = min(r[m + "_cov"][0] for r in A)
        for dgm in ("N", "F2", "F5"):
            for mult in (1, 4):
                R = [r for r in A if r["dgm"] == dgm and r["mult"] == mult]
                o[f"{dgm}x{mult}"] = {k: dict(mean=float(np.mean([r[k] for r in R])), max=float(np.max([r[k] for r in R])),
                                              min=float(np.min([r[k] for r in R])))
                                      for k in ("truth", "plugin_gt0", "plugin_gt02", "plugin_bias", "widen_rej",
                                                "boot_rej", "proj_rej", "widen_mean", "boot_mean", "proj_mean")}
                o[f"{dgm}x{mult}"]["boot_cells_below_nominal"] = int(sum(below(r, "boot_cov", np.sqrt(.95 * .05 / r["R"])) for r in R))
        Bd = json.load(open(BD_RUN)); Bb = Bd["rows"]
        b = out["breakdown"]
        b["cells"] = len(Bb)
        for m in ("wb", "pb"):
            b[m + "_cells_below_nominal"] = int(sum(below(r, m + "_cov", np.sqrt(.95 * .05 / r["R"])) for r in Bb))
            b[m + "_min_coverage"] = min(r[m + "_cov"][0] for r in Bb)
        b["w_set_cells_below_nominal"] = int(sum(below(r, "w_setcov", np.sqrt(.95 * .05 / r["R"])) for r in Bb))
        b["w_set_min_coverage"] = min(r["w_setcov"][0] for r in Bb)
        for dgm in ("N", "F2", "F5"):
            for mult in (1, 4):
                R = [r for r in Bb if r["dgm"] == dgm and r["mult"] == mult]
                d = {}
                for m in ("pb", "wb", "bootb", "imb"):
                    if m + "_cov" in R[0]:
                        d[m] = dict(cov_mean=float(np.mean([r[m + "_cov"][0] for r in R])),
                                    cov_min=float(np.min([r[m + "_cov"][0] for r in R])),
                                    over_mean=float(np.mean([r[m + "_over"][0] for r in R])),
                                    over_max=float(np.max([r[m + "_over"][0] for r in R])),
                                    cells_below=int(sum(below(r, m + "_cov", np.sqrt(.95 * .05 / r["R"])) for r in R)))
                for m in ("p", "w", "boot", "im"):
                    if m + "_setcov" in R[0]:
                        pc = [r[m + "_picov"][0] for r in R if r[m + "_picov"][0] is not None]
                        d[m + "_set"] = dict(setcov_mean=float(np.mean([r[m + "_setcov"][0] for r in R])),
                                             setcov_min=float(np.min([r[m + "_setcov"][0] for r in R])),
                                             cells_below=int(sum(below(r, m + "_setcov", np.sqrt(.95 * .05 / r["R"])) for r in R)),
                                             picov_mean=float(np.mean(pc)) if pc else None,
                                             picov_min=float(np.min(pc)) if pc else None, n_picov=len(pc),
                                             empty_mean=float(np.mean([r[m + "_empty"] for r in R])),
                                             empty_max=float(np.max([r[m + "_empty"] for r in R])),
                                             width_mean_unclipped=float(np.mean([r[m + "_width"] for r in R if r[m + "_width"] is not None])))
                b[f"{dgm}x{mult}"] = d
        run.save("summary.json", out)
        print(run.stamp)
        print(json.dumps(out, indent=1)[:6000])
