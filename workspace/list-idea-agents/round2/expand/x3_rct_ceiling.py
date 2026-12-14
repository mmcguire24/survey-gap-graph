"""X3: list experiment as an RCT outcome. The outer treatment T moves the control items (it is about the same topic),
so it changes how many holders sit at the ceiling. With privacy-driven lying that depends only on the control count
(Blair-Imai ceiling liars, identical rule in both T arms, no design effect, trait unchanged by T: true effect 0),
the difference of DiMs shows a spurious treatment effect. Real control margins (engine lists.json), trait
independent of controls, pi = 0.3. Compared with the DiD standard error at each list's own arm sizes.
Writes x3_results.json."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
import listlp as L

LISTS = json.load(open(os.path.join(HERE, "..", "..", "engine", "data", "lists.json")))["lists"]
pi = 0.3
out = []
for d in LISTS:
    if d["key"] == "RIS16_yes": continue
    D = L.ListData(J=d["J"], n0=d["n0"], n1=d["n1"], affirmative=d["affirmative"])
    J, q0 = D.J, D.q0
    se_did = np.sqrt(2) * float(np.sqrt(np.var(np.repeat(np.arange(J + 2), np.asarray(d["n1"])))/sum(d["n1"]) +
                                         np.var(np.repeat(np.arange(J + 1), np.asarray(d["n0"])))/sum(d["n0"])))
    for s in (0.1, 0.2):
        qT = q0.copy()                              # T moves a share s of answers up by one item
        up = s * q0[:-1]; qT[:-1] -= up; qT[1:] += up
        for q in (0.5, 1.0):
            def dim(qc):
                # treated mean - control mean = pi * (1 - q * P(y0 = J))  (independence, liars only at J)
                return pi * (1 - q * qc[J])
            tau = dim(qT) - dim(q0)
            # bounds on tau from per-arm sharp bounds under the Blair-Imai ceiling model
            def arm(qc):
                q1 = np.zeros(J + 2)
                for y in range(J + 1):
                    lie = q if y == J else 0.0
                    q1[y] += qc[y] * (1 - pi) + qc[y] * pi * lie
                    q1[y + 1] += qc[y] * pi * (1 - lie)
                r = L.bounds(L.ListData(J=J, n0=list(qc), n1=list(q1)),
                             [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarsOnlyAt([J])])
                return r.lower, r.upper
            l0, u0 = arm(q0); l1, u1 = arm(qT)
            out.append({"key": d["key"], "J": J, "q0_J": round(float(q0[J]), 3), "shift": s, "ceiling_lie": q,
                        "spurious_tau": round(tau, 4), "se_DiD": round(se_did, 4),
                        "ratio_to_se": round(abs(tau) / se_did, 3),
                        "tau_bounds_BIceiling": [round(l1 - u0, 4), round(u1 - l0, 4)]})
json.dump(out, open(os.path.join(HERE, "x3_results.json"), "w"), indent=1)
a = [o for o in out if o["shift"] == 0.2 and o["ceiling_lie"] == 1.0]
print("s=0.2,q=1: spurious tau median", np.median([o["spurious_tau"] for o in a]), "min", min(o["spurious_tau"] for o in a),
      "ratio to SE median", np.median([o["ratio_to_se"] for o in a]), "max", max(o["ratio_to_se"] for o in a))
a = [o for o in out if o["shift"] == 0.1 and o["ceiling_lie"] == 0.5]
print("s=0.1,q=.5: spurious tau median", np.median([o["spurious_tau"] for o in a]), "ratio to SE max", max(o["ratio_to_se"] for o in a))
for o in sorted(out, key=lambda o: o["spurious_tau"])[:5]: print(o)
