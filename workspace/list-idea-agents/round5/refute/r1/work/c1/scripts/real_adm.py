"""c1-ADM on real data: ACCG both waves x both block orders x five lists = 20 tests (chosen before looking).
Respondent files loaded with pandas from seed/data (not in listdata)."""
import numpy as np, pandas as pd
from common import *
from runstamp import Run
from c1lib import aronow_test1, shift_perm_test, ineq_test, full_content_test, holm

seed = 7
with Run(__file__, data=list(ACCG.values()), seed=seed, root=RESULTS) as run:
    rng = np.random.default_rng(seed)
    rows = []
    for wave, f in ACCG.items():
        d = pd.read_csv(f)
        for order_name, order in (('directs_first', 1), ('lists_first', 0)):
            s = d[d.directsfirst == order]
            for k in range(1, 6):
                J = JS[k]
                x = s[[f'list{k}treat', f'list{k}N', f'direct{k}']].dropna()
                V = x[f'list{k}N'].to_numpy(int); T = x[f'list{k}treat'].to_numpy(int); D = x[f'direct{k}'].to_numpy(int)
                a1, a0 = V[(T == 1) & (D == 1)], V[(T == 0) & (D == 1)]
                b, se, p1 = aronow_test1(a1, a0)
                p2, _ = shift_perm_test(a1, a0, J, B=9999, rng=rng)
                p3, _ = ineq_test(V[T == 1], V[T == 0], J)
                p4, comps = full_content_test(V, T, D, J, direct_after_list=(order == 0), B=9999, rng=rng)
                # admitter-stratum laws: G1 = law(V-1 | T=1, D=1) (= law of W(1) under the held assumptions), G0 = law(V | T=0, D=1)
                cats = np.arange(-1, J + 2)
                g1 = np.array([(a1 - 1 == c).mean() for c in cats]); g0 = np.array([(a0 == c).mean() for c in cats])
                G1, G0 = np.cumsum(g1), np.cumsum(g0)
                rows.append(dict(wave=wave, order=order_name, list=k, item=ITEMS[k], J=J, n=len(V), n_adm_T=len(a1), n_adm_C=len(a0),
                                 beta=round(b, 3), se=round(se, 3), M1_aronow_mean_p=round(p1, 4), M2_shift_perm_p=round(p2, 4),
                                 M3_pooled_ineq_p=round(p3, 4), M5_denier_ineq_p=round(comps['ineq_deniers'], 4),
                                 D_indep_T_p=round(comps.get('D_indep_T', np.nan), 4), M4_full_p=round(p4, 4), M6_mean_or_shift_bonf_p=round(min(1.0, 2 * min(p1, p2)), 4),
                                 treated_admitters_at_0=int((a1 == 0).sum()),
                                 tv_admitters_plugin=round(0.5 * np.abs(g1 - g0).sum(), 4),
                                 up_lb_plugin=round(max(0, (G0 - G1).max()), 4), down_lb_plugin=round(max(0, (G1 - G0).max()), 4)))
    df = pd.DataFrame(rows)
    for m in ['M1_aronow_mean_p', 'M2_shift_perm_p', 'M3_pooled_ineq_p', 'M4_full_p', 'M6_mean_or_shift_bonf_p']:
        df[m[:-2] + '_holm20'] = np.round(holm(df[m].to_numpy()), 4)
        df[m[:-2] + '_holm_wave_order5'] = np.nan
        for (w, o), g in df.groupby(['wave', 'order']):
            df.loc[g.index, m[:-2] + '_holm_wave_order5'] = np.round(holm(g[m].to_numpy()), 4)
    summary = {m: dict(nominal_lt_05=int((df[m] < 0.05).sum()), holm20_lt_05=int((df[m[:-2] + '_holm20'] < 0.05).sum()),
                       holm5_lt_05=int((df[m[:-2] + '_holm_wave_order5'] < 0.05).sum()))
               for m in ['M1_aronow_mean_p', 'M2_shift_perm_p', 'M3_pooled_ineq_p', 'M4_full_p', 'M6_mean_or_shift_bonf_p']}
    run.save('real_adm.json', dict(rows=df.to_dict('records'), summary=summary, n_tests=len(df)))
    pd.set_option('display.width', 250)
    print(df[['wave', 'order', 'item', 'n_adm_T', 'n_adm_C', 'beta', 'M1_aronow_mean_p', 'M2_shift_perm_p', 'M3_pooled_ineq_p', 'M5_denier_ineq_p', 'D_indep_T_p', 'M4_full_p', 'M6_mean_or_shift_bonf_p', 'M2_shift_perm_holm20', 'M6_mean_or_shift_bonf_holm20', 'tv_admitters_plugin', 'up_lb_plugin', 'down_lb_plugin']].to_string())
    print(summary); print(run.stamp)
