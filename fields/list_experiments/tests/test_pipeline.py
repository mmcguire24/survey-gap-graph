"""Tests for fields/list_experiments/pipeline (method improvements). Run:
    python -m unittest discover -s fields/list_experiments/tests -v
"""
import json, os, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(os.path.dirname(HERE), "pipeline")
sys.path.insert(0, PIPE)

import units as U  # noqa: E402
import listdata as D  # noqa: E402
import lint_ideas  # noqa: E402
import holdout_guard as G  # noqa: E402
from runstamp import Run, verify  # noqa: E402

try:
    import scipy  # noqa: F401
    HAVE_SCIPY = True
except ImportError:
    HAVE_SCIPY = False


def headline(**kw):
    h = {k: "x" for k in json.load(open(os.path.join(PIPE, "headline_schema.json")))["headline_required"]}
    h.update(denominator="respondents", sampling="population", sided="n/a", dgp_builds_in=[], tested_assumption=[],
             scope="RIS16, 1 of 1 datasets", script="s.py")
    h.update(kw)
    return h


LIAR = ("LiarCap", 0.1)
DE = ("DesignEffectTV", 0.05)


class TestUnits(unittest.TestCase):
    def test_refuses_mixed_populations(self):
        with self.assertRaises(U.UnitError):
            U.same_scale(LIAR, DE)

    def test_converts_with_prevalence(self):
        self.assertAlmostEqual(U.same_scale(LIAR, DE, pi=0.3)[0], 0.03)


class TestListData(unittest.TestCase):
    def test_datasets_dedupe_mississippi(self):
        ds = D.datasets()
        self.assertEqual(len(ds), 31)
        self.assertEqual(len({"RIS16", "RIS16_yes"} & set(ds)), 1)

    def test_shared_control_arm_refused(self):
        for pair in (["KCG97_1", "KCG97_2"], ["MPY14_1", "MPY14_2"], ["AALL1", "AALL2"], ["RIS16", "RIS16_yes"]):
            with self.assertRaises(D.DependenceError):
                D.independent(pair)
        D.independent(["KCG97_1", "HM09"])

    def test_coordinate_required(self):
        with self.assertRaises(ValueError):
            D.load("HM09", "mirrored")

    def test_dedupe(self):
        kept, dropped = D.dedupe([dict(estimate=.1, se=.02, n=9), dict(estimate=.1, se=.02, n=9)])
        self.assertEqual((len(kept), len(dropped)), (1, 1))


class TestLint(unittest.TestCase):
    def idea(self, h):
        return dict(id="T1", title="t", tag="extend", statement="s", headlines=[h], known_check="k",
                    ademp=dict(aims=1, data_generating_mechanisms=1, estimands=1, methods=1, performance_measures=1))

    def test_clean(self):
        self.assertEqual(lint_ideas.lint_idea(self.idea(headline()))[0], [])

    def test_true_by_construction(self):
        e, _ = lint_ideas.lint_idea(self.idea(headline(dgp_builds_in=["NoLiars"], tested_assumption=["NoLiars"])))
        self.assertTrue(any("by construction" in x for x in e))

    def test_universal_needs_scope_and_script(self):
        e, _ = lint_ideas.lint_idea(self.idea(headline(claim="every list rejects", scope="some lists", script="")))
        self.assertTrue(any("universal" in x for x in e))

    def test_missing_fields(self):
        e, _ = lint_ideas.lint_idea(dict(id="T2", headlines=[{"value": 1}]))
        self.assertTrue(any("comparator_at_equal_slack" in x for x in e))


class TestHoldoutGuard(unittest.TestCase):
    def test_flags_new_combo_and_values(self):
        R = G.rules()
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
            de, li = "DesignEffect" + "TV", "Liar" + "Cap"      # split so this file does not trip the guard
            f.write(f"r = bounds(d, [{de}(0.05), {li}(0.1)])\nx = 0.123456\n")
        try:
            kinds = {k for _, k, _ in G.scan_file(f.name, R, sentinels=[0.1235])}
        finally:
            os.unlink(f.name)
        self.assertEqual(kinds, {"combo", "value"})

    def test_flags_percentages(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write("a share of 12.3% removes it\nnot this: 12.4%\n")
        try:
            hits = G.scan_file(f.name, G.rules(), sentinels=[0.123])
        finally:
            os.unlink(f.name)
        self.assertEqual([(i, k) for i, k, _ in hits], [(1, "value")])

    def test_flags_statement_setup(self):
        s = dict(id="X", links=dict(field=dict(setup=["LQ.prevalence", "LA.bounded_design_effect", "LA.bounded_liars"])))
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(s, f)
        try:
            self.assertTrue(any(k == "setup" for _, k, _ in G.scan_file(f.name, G.rules())))
        finally:
            os.unlink(f.name)

    def test_repo_has_no_new_hits(self):
        self.assertEqual(G.main(["--quiet"]), 0)


class TestRunstamp(unittest.TestCase):
    def test_manifest_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            with Run(__file__, data=[D.LISTS_PATH], seed=3, root=tmp) as run:
                run.save("out.json", {"a": 1})
                with self.assertRaises(FileExistsError):
                    run.path("out.json")
            m = json.load(open(os.path.join(run.dir, "manifest.json")))
            self.assertEqual(m["seed"], 3)
            self.assertIn("out.json", m["outputs"])
            self.assertEqual(verify(run.dir), [])
            with open(os.path.join(run.dir, "out.json"), "w") as f:
                f.write("{}")
            self.assertTrue(verify(run.dir))


@unittest.skipUnless(HAVE_SCIPY, "needs scipy")
class TestComparator(unittest.TestCase):
    def test_implications(self):
        import compare as C
        L = C.L
        self.assertTrue(C.implies([L.NoLiars()], [L.LiarCap(0.1)], J=3)[0])
        self.assertTrue(C.implies([L.LiarCap(0.1, "stratum")], [L.LiarCap(0.1)], J=3)[0])
        self.assertFalse(C.implies([L.LiarCap(0.1)], [L.LiarCap(0.1, "stratum")], J=3)[0])
        ok, wit = C.implies([L.DesignEffectTV(0.05)], [L.DesignEffectMean(0.05)], J=3)
        self.assertFalse(ok)
        self.assertTrue(wit["shares"])
        self.assertFalse(C.implies([L.DesignEffectMean(0.05)], [L.DesignEffectTV(0.05)], J=3)[0])

    def test_table_unchanged(self):
        import compare as C
        self.assertEqual(C.main(["--check"]), 0)

    def test_placebo_split_shapes(self):
        import artefact_check as A
        d = A.placebo_split("HM09", seed=1)
        self.assertEqual(len(d.q1), d.J + 2)
        self.assertEqual(d.q1[-1], 0)

    def test_placebo_splits_independent_across_lists(self):
        # one seed shared by all lists made splits lean the same way (mean pairwise correlation 0.34 over 40 seeds)
        import numpy as np
        import artefact_check as A
        keys = D.datasets()[:12]

        def lean(k, s):
            d = A.placebo_split(k, s)
            y = np.arange(d.J + 1)
            return y @ np.array(d.q1[:-1]) - y @ np.array(d.q0)

        M = np.array([[lean(k, s) for s in range(30)] for k in keys])
        M = (M - M.mean(1, keepdims=True)) / M.std(1, keepdims=True)
        C = M @ M.T / M.shape[1]
        self.assertLess(C[np.triu_indices(len(keys), 1)].mean(), 0.1)


if __name__ == "__main__":
    unittest.main()
