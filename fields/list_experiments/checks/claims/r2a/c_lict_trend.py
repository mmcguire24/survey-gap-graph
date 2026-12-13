# Run: python3 c_lict_trend.py. 2026-12-13 printed: trend -0.5 pooled 0.0495; trend + attrition 20%/10% pooled 0.0224, equal-weight 0.0500; carryover 0.1 pooled -0.0002 (truth 0.05).
"""Check le-W2910397683 R3 (LICT needs no trend across waves) and R4 (negative LICT estimates E, F attributed to a
trend). Two order groups: G1 long list in wave 1, G2 long list in wave 2. A common trend delta in the control items
cancels in the pooled estimator when groups are weighted equally; the gap between the group means estimates 2*delta.
What does bias the pooled estimator: carryover (the wave-1 sensitive item changes wave-2 control answers in G1 only),
group imbalance after attrition times the trend, and differential attrition."""
import numpy as np
rng = np.random.default_rng(3)
def sim(n=1370, pi=0.05, delta=-0.5, carry=0.0, attr_g1=0.0, attr_g2=0.0, R=4000):
    out = []
    for _ in range(R):
        z = rng.random(n) < pi
        y_w1 = rng.binomial(4, 0.5, n).astype(float)
        y_w2 = np.clip(y_w1 + delta + rng.normal(0, 0.3, n), 0, 4)   # common trend (continuous for simplicity)
        g1 = rng.random(n) < 0.5
        # carryover: G1 saw the sensitive item in wave 1 -> wave-2 control answers shift by carry
        y_w2 = y_w2 + carry * g1
        keep = np.where(g1, rng.random(n) > attr_g1, rng.random(n) > attr_g2)
        d = np.where(g1, y_w1 + z - y_w2, y_w2 + z - y_w1)
        d, gk = d[keep], g1[keep]
        pooled = d.mean()
        eq_w = 0.5 * d[gk].mean() + 0.5 * d[~gk].mean()
        trend_hat = (d[gk].mean() - d[~gk].mean()) / 2      # estimates -(delta) ... sign: G1 diff = pi - delta_eff
        out.append((pooled, eq_w, trend_hat))
    o = np.array(out)
    return o.mean(0), o.std(0)
for kw in [dict(), dict(delta=-0.5), dict(delta=-0.5, attr_g1=0.2, attr_g2=0.1), dict(delta=0, carry=0.1), dict(delta=-0.5, carry=0.1)]:
    m, s = sim(**kw)
    print(kw, 'pooled mean %.4f (sd %.4f) | equal-weight %.4f | half group gap %.4f' % (m[0], s[0], m[1], m[2]))
