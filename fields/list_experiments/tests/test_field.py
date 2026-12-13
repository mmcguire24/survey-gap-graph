"""Tests for the list-experiment field graph on synthetic records (no network).

Run: python -m unittest discover -s fields/list_experiments/tests
Synthetic papers are not readings: they only exercise the rules.
"""
import json, os, shutil, sys, tempfile, unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import fieldlib as F
import build as B


def rec(pid, results=(), lists=(), **kw):
    r = dict(paper_id=pid, short=pid, depth="full", kind="methods", read_method="synthetic", read_date="2026-12-13",
             lists=list(lists), results=list(results))
    r.update(kw); return r


def lst(i, design="LD.standard", est=("LX.dim",), diag=None, public=None, form="arm_means"):
    return dict(id=i, topic="t", design=design, features=dict(J=4), n={}, estimators=list(est), estimands=["LQ.prevalence"],
                diagnostics=diag or {}, data=dict(public=public, doi="10.0/x" if public else None, form=form))


ML = dict(id="R1", type="estimator", text="ML", designs=["LD.standard"], estimators=["LX.ml"], estimands=["LQ.coefficients"],
          assumes=["LA.sensitive_logit", "LA.control_betabinomial"], relaxes=[], status="proven")
LIARS = dict(id="R1", type="bound", text="bounds with one-sided liars", designs=["LD.standard"], estimators=["LX.bounds"],
             estimands=["LQ.prevalence"], assumes=["LA.one_sided_liars"],
             relaxes=[dict(drop="LA.no_liars", to="LA.one_sided_liars", relative_to="difference in means")], status="proven")
DE = dict(id="R1", type="bound", text="bounds with a bounded design effect", designs=["LD.standard"], estimators=["LX.bounds"],
          estimands=["LQ.prevalence"], assumes=["LA.bounded_design_effect"],
          relaxes=[dict(drop="LA.no_design_effect", to="LA.bounded_design_effect", relative_to="difference in means")], status="asserted")


class FieldTest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        shutil.copy(os.path.join(HERE, "profile.json"), self.d)
        os.makedirs(os.path.join(self.d, "records"))

    def tearDown(self):
        shutil.rmtree(self.d)

    def run_build(self, records):
        corpus = {"papers": [dict(paper_id=r["paper_id"], tier="methods", status="done", cited_by=0, flags=[], title=r["paper_id"],
                                  authors="", year=2020, doi="") for r in records] +
                  [dict(paper_id="le-unread", tier="core", status="open", cited_by=5, flags=["LA.no_liars", "LA.no_design_effect"],
                        title="unread core", authors="X", year=2010, doi="10.0/u")]}
        json.dump(corpus, open(os.path.join(self.d, "corpus.json"), "w"))
        for r in records: json.dump(r, open(os.path.join(self.d, "records", r["paper_id"] + ".json"), "w"))
        self.assertEqual(B.main(self.d, os.path.join(self.d, "build"), quiet=True), 0)
        return {l["key"]: l for l in json.load(open(os.path.join(self.d, "build", "leads.json")))}

    def test_profile_valid(self):
        p = F.load_profile(os.path.join(HERE, "profile.json"))
        self.assertEqual(F.check_profile(p, F.broad_ids()), [])
        self.assertIn("LA.one_sided_liars", p["_weaker"]["LA.no_liars"])
        self.assertIn("LA.one_sided_liars", p["_weaker"]["LA.ceiling_floor_liars_only"])   # transitive order
        self.assertTrue(F.at_least_as_weak(p, None, "LA.no_liars"))
        self.assertFalse(F.at_least_as_weak(p, "LA.no_liars", "LA.one_sided_liars"))

    def test_f1_finds_joint_pair_blind(self):
        leads = self.run_build([rec("le-A", [LIARS]), rec("le-B", [DE])])
        l = leads["F1|LQ.prevalence|design_effect+liars"]
        self.assertEqual(l["aim_first"], [{"design_effect": "LA.bounded_design_effect", "liars": "LA.one_sided_liars"}])
        seeds = {s["key"]: s for s in json.load(open(os.path.join(self.d, "build", "seeds.json")))}
        self.assertTrue(any("le-unread" in x for x in seeds[l["key"]]["read_next"]))

    def test_f1_closed_by_joint_result(self):
        joint = dict(LIARS, id="R1", text="joint", assumes=["LA.one_sided_liars", "LA.bounded_design_effect"],
                     relaxes=LIARS["relaxes"] + DE["relaxes"])
        leads = self.run_build([rec("le-A", [LIARS]), rec("le-B", [DE]), rec("le-C", [joint])])
        self.assertNotIn("F1|LQ.prevalence|design_effect+liars", leads)

    def test_f1_weaker_result_covers_stronger_cell(self):
        drop_both = dict(LIARS, text="drop both", assumes=[], relaxes=[dict(drop="LA.no_liars", to=None, relative_to="x"),
                                                                     dict(drop="LA.no_design_effect", to=None, relative_to="x")])
        leads = self.run_build([rec("le-A", [LIARS]), rec("le-B", [DE]), rec("le-C", [drop_both])])
        self.assertNotIn("F1|LQ.prevalence|design_effect+liars", leads)

    def test_f2_design_and_estimand_transfer(self):
        leads = self.run_build([rec("le-A", [LIARS]), rec("le-L", lists=[lst("L1", design="LD.double_list", est=("LX.double_pooled",))])])
        self.assertIn("F2|design|LD.double_list|LQ.prevalence|liars=LA.one_sided_liars", leads)
        self.assertIn("F2|estimand|LD.standard|LQ.subgroup_prevalence|liars=LA.one_sided_liars", leads)

    def test_f3_and_f4(self):
        diag = {"LT.design_effect_test": "rejected"}
        leads = self.run_build([rec("le-X", lists=[lst("L1", diag=diag), lst("L2", diag=diag)], kind="applied", depth="light")])
        self.assertIn("F3|LT.design_effect_test|LA.no_liars|LD.standard", leads)
        self.assertEqual(leads["F4|LA.no_liars"]["assumed_by_lists"], 2)
        # a bound for the standard list answers the test for designs that generalize it
        leads = self.run_build([rec("le-X", lists=[lst("L1", design="LD.paired_direct", diag=diag)], kind="applied", depth="light"),
                                rec("le-A", [LIARS])])
        self.assertNotIn("F3|LT.design_effect_test|LA.no_liars|LD.paired_direct", leads)
        self.assertIn("F3|LT.design_effect_test|LA.no_design_effect|LD.paired_direct", leads)

    def test_f3_ignores_routine_checks(self):
        leads = self.run_build([rec("le-X", lists=[lst("L1", diag={"LT.balance": "not_rejected"})], kind="applied", depth="light")])
        self.assertFalse([k for k in leads if k.startswith("F3")])

    def test_f5_checkable_claim(self):
        leads = self.run_build([rec("le-B", [DE])])
        self.assertIn("F5|le-B|R1", leads)

    def test_decisions(self):
        json.dump({"leads": {"F5|le-B|R1": {"decision": "parked", "reason": "x"}, "F9|gone": {"decision": "rejected"}}},
                  open(os.path.join(self.d, "decisions.json"), "w"))
        leads = self.run_build([rec("le-B", [DE])])
        self.assertEqual(leads["F5|le-B|R1"]["decision"], "parked")
        self.assertIn("F9|gone", open(os.path.join(self.d, "build", "report.md")).read())

    def test_check_record_errors(self):
        p = F.load_profile(os.path.join(HERE, "profile.json"))
        bad = rec("le-A", [dict(LIARS, relaxes=[dict(drop="LA.one_sided_liars", to="LA.no_liars", relative_to="x")])])
        err, _ = F.check_record(bad, p, {"le-A"})
        self.assertTrue(any("does not imply" in e for e in err))
        bad = rec("le-A", [dict(LIARS, relaxes=[dict(drop="LA.no_liars", to=None, relative_to="")])])
        self.assertTrue(any("relative_to" in e for e in F.check_record(bad, p, {"le-A"})[0]))
        bad = rec("le-A", lists=[dict(lst("L1"), data=dict(public=True, form="microdata"))])
        self.assertTrue(any("doi or where" in e for e in F.check_record(bad, p, {"le-A"})[0]))
        self.assertTrue(any("not in corpus" in e for e in F.check_record(rec("le-Z", [LIARS]), p, {"le-A"})[0]))


if __name__ == "__main__":
    unittest.main()
