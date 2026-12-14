"""c3-2 on real data (respondent files in seed/data, loaded with pandas, not through listdata).
NO design effect held throughout; trait status verified one-sidedly.
(1) ACCG 2015, main and replication waves, the 5 lists: respondents who answered the direct question BEFORE the
    list block (directsfirst = 1, so admission is pre-treatment) and admitted directly are treated as verified
    holders (assumption: no false admission on the direct question). Per-stratum list-omission profile
    lambda_y and the ceiling / uniform / Li tests; Holm over the 10 lists within each test family.
(2) AMJ 2013 wave 2, list 4 (abducted by extraterrestrials: truth 0 for every respondent): every respondent is a
    verified non-holder; per-stratum false-confession profile gamma_y and the ceiling / uniform tests.
Unweighted (randomization-based); AMJ survey weights not used."""
import os
import numpy as np
import pandas as pd
from common import runstamp, RESULTS, SEED_DATA
from profile_tests import profile, holm

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [os.path.join(SEED_DATA, f) for f in ("accg15_main.csv", "accg15_replication.csv", "amj13_wave2.csv")]
JS = {1: 4, 2: 3, 3: 4, 4: 3, 5: 4}

with runstamp.Run(__file__, data=FILES + [os.path.join(HERE, "profile_tests.py")], seed=5, root=RESULTS) as run:
    rows = []
    for f, wave in zip(FILES[:2], ("main", "replication")):
        a = pd.read_csv(f)
        for k in range(1, 6):
            s = a[(a.directsfirst == 1) & (a[f"direct{k}"] == 1)].dropna(subset=[f"list{k}N", f"list{k}treat"])
            t = s[s[f"list{k}treat"] == 1][f"list{k}N"].astype(int).values
            c = s[s[f"list{k}treat"] == 0][f"list{k}N"].astype(int).values
            o = profile(t, c, JS[k], "holders")
            o.update(wave=wave, list=k, J=JS[k], sensitive=k in (3, 4))
            rows.append(o)
    for fam in ("model_p", "ceil_p", "unif_p", "li_p"):
        ps = [r[fam] if r[fam] is not None else 1.0 for r in rows]
        for r, h in zip(rows, holm(ps)):
            r[fam + "_holm10"] = h
    allp = [r[f] for r in rows for f in ("ceil_p", "unif_p", "li_p") if r[f] is not None]
    allh = holm(allp)
    summary = {fam: dict(nominal_lt_05=sum(r[fam] is not None and r[fam] < 0.05 for r in rows),
                         holm_lt_05=sum(r[fam + "_holm10"] < 0.05 for r in rows), n_lists=len(rows))
               for fam in ("model_p", "ceil_p", "unif_p", "li_p")}
    summary["all_tests"] = dict(n_tests=len(allp), nominal_lt_05=sum(p < 0.05 for p in allp),
                                holm_lt_05=sum(p < 0.05 for p in allh))
    am = pd.read_csv(FILES[2]).dropna(subset=["list4N"])
    t = am[am.list4treat == 1].list4N.astype(int).values
    c = am[am.list4treat == 0].list4N.astype(int).values
    amj = profile(t, c, 4, "non_holders")
    amj["dim"] = float(t.mean() - c.mean())
    run.save("c3_2_real.json", dict(accg=rows, accg_summary=summary, amj_list4=amj))
    for r in rows:
        print(r["wave"], r["list"], r["n_t"], r["n_c"], "overall", round(r["overall"], 3), "+-", round(r["overall_se"], 3),
              "rates", np.round(r["rate"], 2), "model p", round(r["model_p"], 4), "ceil p", round(r["ceil_p"], 4), "unif p", round(r["unif_p"], 4), "li p", r["li_p"])
    print(summary)
    print("AMJ4", amj["n_t"], amj["n_c"], "overall", amj["overall"], amj["overall_se"], "rates", np.round(amj["rate"], 3),
          "se", np.round(amj["rate_se"], 3), "model p", amj["model_p"], "ceil", amj["ceil_z"], amj["ceil_p"], "unif", amj["unif_W"], amj["unif_df"], amj["unif_p"], "li", amj["li_p"])
    print(run.stamp)
