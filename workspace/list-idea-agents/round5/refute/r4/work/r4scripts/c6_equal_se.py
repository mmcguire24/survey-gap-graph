"""C6-2 headline 3: rejection rates at equal SE (normal approximation) from the re-run's estimand shifts and SEs.
P(reject) = Phi(-1.96 + b/se) + Phi(-1.96 - b/se), b = population index under the null DGP, se = self-inclusion SE."""
import os, sys, json, glob
from scipy.stats import norm
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(W, 'sandbox/fields/list_experiments/pipeline'))
from runstamp import Run
src = sorted(glob.glob(os.path.join(W, 'c6/results/*/mixing_results.json')))[-1]
with Run(__file__, data=[src], root=os.path.join(W, 'c6check/results')) as run:
    r = json.load(open(src)); out = {}
    for k in ('null_network_conceal_n5000', 'null_network_conceal_n20000'):
        t, p = r[k]['truth'], r[k]['perf']; se = p['raw']['se_mean']
        f = lambda b: float(norm.cdf(-1.96 + b / se) + norm.cdf(-1.96 - b / se))
        out[k] = dict(se_selfinc=se, b_selfinc=t['H_reported'], b_direct=t['H_selfreport_pop'],
                      reject_selfinc_at_its_se=f(t['H_reported']), reject_direct_at_selfinc_se=f(t['H_selfreport_pop']),
                      observed_selfinc=p['raw']['reject_H0'], observed_direct=p['selfreport']['reject_H0'])
    run.save('equal_se.json', out); print(json.dumps(out, indent=1))
