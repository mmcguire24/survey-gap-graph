"""Tests for the claims-graph readiness changes (id lead keys, parked-lead reopen, groups, assumption tree, G9,
card status). Each test works on a temporary copy of kg/ so the real files are never touched.

    python -m unittest discover -s kg/tests -v
"""
import json, os, shutil, subprocess, sys, tempfile, unittest

KG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(KG)
SKIP = shutil.ignore_patterns("tests", "__pycache__", "specs", "drafts")


class Copy:
    """Temporary copy of kg/ (and data/queue.json) with helpers to run the pipeline in it."""
    def __init__(self):
        self.root = tempfile.mkdtemp(prefix="sgg-")
        self.kg = os.path.join(self.root, "kg")
        shutil.copytree(KG, self.kg, ignore=SKIP)
        os.makedirs(os.path.join(self.kg, "drafts"))
        shutil.copy(os.path.join(KG, "drafts", "EXAMPLE.json"), os.path.join(self.kg, "drafts"))
        os.makedirs(os.path.join(self.root, "data"))
        shutil.copy(os.path.join(ROOT, "data", "queue.json"), os.path.join(self.root, "data"))

    def run(self, script, *args, ok=True):
        r = subprocess.run([sys.executable, "-I", os.path.join(self.kg, script), *args], cwd=self.kg, capture_output=True, text=True)
        if ok and r.returncode: raise AssertionError(f"{script} failed:\n{r.stdout}\n{r.stderr}")
        return r

    def pipeline(self):
        for s in ("build.py", "gapcards.py", "statements.py", "groups.py"): self.run(s)

    def j(self, *p):
        with open(os.path.join(self.kg, *p)) as f: return json.load(f)
    def put(self, obj, *p):
        os.makedirs(os.path.dirname(os.path.join(self.kg, *p)), exist_ok=True)
        with open(os.path.join(self.kg, *p), "w") as f: json.dump(obj, f, indent=1)
    def done(self): shutil.rmtree(self.root)


class Base(unittest.TestCase):
    def setUp(self): self.c = Copy()
    def tearDown(self): self.c.done()


class LeadKeys(Base):
    def test_every_lead_has_a_unique_id_key_and_coverage_is_full(self):
        self.c.run("build.py"); out = self.c.run("gapcards.py").stdout
        ranked = self.c.j("graph.json")["ranked"]
        keys = [r["key"] for r in ranked]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(self.c.j("gapcards_uncovered.json"), [])
        self.assertIn(f"Leads covered: {len(ranked)}/{len(ranked)}", out)

    def test_migrating_cards_to_id_keys_keeps_coverage_and_card_values(self):
        self.c.run("build.py"); self.c.run("gapcards.py")
        before = {r["id"]: (r["value"], r["impact"]) for r in self.c.j("gapcards_ranked.json")}
        self.c.run("migrate_lead_keys.py", "--write")
        cards = self.c.j("gapcards", "cards.json")
        self.assertTrue(any("|problem:" in k or "|property:" in k or "|method:" in k for c in cards["cards"] for k in c["leads"]))
        self.c.run("gapcards.py")
        self.assertEqual(self.c.j("gapcards_uncovered.json"), [])
        after = {r["id"]: (r["value"], r["impact"]) for r in self.c.j("gapcards_ranked.json")}
        self.assertEqual(before, after)

    def test_renamed_term_keeps_its_leads_through_aliases(self):
        v = self.c.j("vocab.json")
        t = next(t for t in v["vocabularies"]["assumption"] if t["id"] == "A.ignorable")
        old = t["label"]; t["label"] = "Missing at random given covariates"; t["aliases"].append(old)
        self.c.put(v, "vocab.json")
        self.c.run("build.py"); self.c.run("gapcards.py")
        self.assertEqual(self.c.j("gapcards_uncovered.json"), [])


class ParkedLeads(Base):
    def test_every_parked_entry_has_a_known_reopen_kind(self):
        sys.path.insert(0, KG)
        from gapcards import REOPEN_KINDS
        for d in self.c.j("gapcards", "cards.json")["rejected_leads"]:
            self.assertIn(d["reopen"]["kind"], REOPEN_KINDS)
            if d["reason"] in ("direction-level", "no narrow result found"):
                self.assertTrue(d["reopen"].get("target"), d["note"])

    def test_a_settled_statement_on_the_list_experiment_anchor_reopens_the_parked_leads(self):
        self.c.put(dict(id="LE1", kind="theorem", status="proved", statement="Sharp identified set ...",
                        links=dict(setup=["A.no_liars", "A.no_design_effect", "E.composition"],
                                   anchors=[dict(paper="srm-v20i3-hidden-practices-remain-hidden-l", ref="Q1")])),
                   "statements", "test", "LE1.json")
        self.c.pipeline()
        re_ = self.c.j("reopened_leads.json")
        self.assertTrue(any("list-experiment prevalence" in r["reopen"].get("target", "") for r in re_))
        self.assertTrue(all(r["reopen"]["kind"] not in ("never", "rule_change") for r in re_))


class AssumptionTreeAndPairs(Base):
    def edit_contribution(self, pid, **kw):
        e = self.c.j("encodings", pid + ".json"); e["contributions"][0].update(kw); self.c.put(e, "encodings", pid + ".json")

    def test_child_terms_have_parents_and_is_a_edges(self):
        self.c.run("build.py")
        g = self.c.j("graph.json")
        self.assertIn(dict(source="assumption:A.no_liars", relation="is_a", target="assumption:A.truthful_reports"), g["edges"])

    def test_g9_fires_for_a_pair_relaxed_only_separately_and_stops_when_relaxed_together(self):
        encs = sorted(f[:-5] for f in os.listdir(os.path.join(self.c.kg, "encodings")))[:4]
        a, b = "A.no_liars", "A.no_design_effect"
        self.edit_contribution(encs[0], assumptions=[a, b])
        self.edit_contribution(encs[1], assumptions=[a, b])
        self.edit_contribution(encs[2], assumptions=[b], relaxes=[a], relative_to=["standard list estimator"])
        self.edit_contribution(encs[3], assumptions=[a], relaxes=[b], relative_to=["standard list estimator"])
        self.c.run("build.py")
        key = "G9|" + "+".join(f"assumption:{x}" for x in sorted([a, b]))
        g9 = [x for x in self.c.j("graph.json")["gaps"] if x.get("key") == key]
        self.assertEqual(len(g9), 1)
        self.assertEqual(len(g9[0]["assumed_together_by"]), 2)
        g3 = [x for x in self.c.j("graph.json")["gaps"] if x.get("key") in (f"G3|assumption:{a}", f"G3|assumption:{b}")]
        self.assertTrue(g3 and all(x["relaxed_in_literature"] for x in g3))
        self.edit_contribution(encs[2], assumptions=[], relaxes=[a, b], relative_to=["standard list estimator"])
        self.c.run("build.py")
        self.assertFalse([x for x in self.c.j("graph.json")["gaps"] if x.get("key") == key])

    def test_card_from_a_g9_lead_may_relax_two_assumptions(self):
        sys.path.insert(0, KG)
        import gapcards
        card = json.loads(json.dumps(next(c for c in self.c.j("gapcards", "cards.json")["cards"] if c["id"] == "GC17")))
        card["setup"]["relaxes"] = ["A.no_classification_error", "A.ignorable"]
        vids = gapcards.vocab_ids(); refs, _ = gapcards.load_refs()
        self.assertFalse(gapcards.check(card, refs, vids)["fixed_setup"][0])
        card["leads"] = card["leads"] + ["G9|assumption:A.ignorable+assumption:A.no_classification_error"]
        self.assertTrue(gapcards.check(card, refs, vids)["fixed_setup"][0])

    def test_check_draft_rejects_an_assumption_both_kept_and_relaxed(self):
        ex = self.c.j("drafts", "EXAMPLE.json")
        c1 = ex["enc"]["contributions"][0]
        c1["relaxes"] = [c1["assumptions"][0]]; c1["relative_to"] = ["x"]
        self.c.put(ex, "drafts", "BAD.json")
        r = self.c.run("check_draft.py", os.path.join(self.c.kg, "drafts", "BAD.json"), ok=False)
        self.assertEqual(r.returncode, 1)
        self.assertIn("both assumed and relaxed", r.stdout)


class CardStatus(Base):
    def stmt(self, sid, **kw):
        d = dict(id=sid, kind="theorem", statement=sid, status="proved", links={}); d.update(kw)
        self.c.put(d, "statements", "test", sid + ".json")

    def test_statuses(self):
        self.stmt("S1", links=dict(cards=["GC17"], setup=["E.composition", "A.no_classification_error", "EST.partialid"]))
        self.stmt("S2", links=dict(cards=["GC18"], setup=["E.effect"]))                       # narrower setup
        self.stmt("S3", status="open", links=dict(cards=["GC35"]))
        self.stmt("S4", kind="challenge", status="checked", links=dict(cards=["GC15"]))
        self.stmt("S5", status="superseded", superseded_by="S1", links=dict(cards=["GC10"]))
        self.c.pipeline()
        st = {r["id"]: r for r in self.c.j("card_progress.json")["cards"]}
        self.assertEqual(st["GC17"]["status"], "closed")
        self.assertEqual(st["GC18"]["status"], "partly_answered")
        self.assertEqual(st["GC35"]["status"], "in_progress")
        self.assertEqual((st["GC15"]["status"], st["GC15"]["answer"]), ("closed", "refuted"))
        self.assertEqual(st["GC10"]["status"], "superseded")
        self.assertEqual(st["GC02"]["status"], "superseded")        # merged into GC01
        self.assertEqual(st["GC01"]["status"], "in_progress")       # has progress notes
        self.assertEqual(st["GC20"]["status"], "open")
        g = self.c.j("graph.json")
        self.assertIn("statement:S1", {n["id"] for n in g["nodes"]})
        grp = {x["id"]: x for x in self.c.j("groups_built.json")["groups"]}
        self.assertEqual(grp["M1"]["progress"], "partly_answered")  # GC17 and GC15 closed, others open
        with open(os.path.join(KG, "gapcards", "cards.json")) as f: self.assertEqual(self.c.j("gapcards", "cards.json"), json.load(f))

    def test_bad_statement_is_refused(self):
        self.stmt("S1", kind="lemma", links=dict(cards=["GC999"], setup=["A.nope"]))
        r = self.c.run("statements.py", ok=False) if self.c.run("build.py") and self.c.run("gapcards.py") else None
        self.assertEqual(r.returncode, 1)
        for bit in ("kind 'lemma'", "unknown card GC999", "A.nope"): self.assertIn(bit, r.stdout)


class Groups(Base):
    def test_alias_m15_is_m6_and_registry_is_checked(self):
        sys.path.insert(0, KG)
        import groups
        reg, errs = groups.load(os.path.join(self.c.kg, "gapcards", "groups.json"))
        self.assertEqual(errs, [])
        self.assertEqual(groups.find(reg, "M15")["id"], "M6")
        reg["groups"][0]["aliases"] = ["M6"]
        self.c.put(reg, "gapcards", "groups.json")
        _, errs = groups.load(os.path.join(self.c.kg, "gapcards", "groups.json"))
        self.assertTrue(errs)

    def test_derived_numbers_match_the_old_hierarchy_test(self):
        self.c.run("build.py"); self.c.run("gapcards.py"); self.c.run("groups.py")
        got = {g["id"]: (g["papers"], g.get("best_value")) for g in self.c.j("groups_built.json")["groups"]}
        old = {"M1": (215, 11), "M2": (264, 11), "M3": (299, 10), "M4": (394, 10), "M5": (399, 10), "M6": (163, 11),
               "M7": (321, 9), "M8": (370, 9), "M9": (253, 9)}
        self.assertEqual({k: got[k] for k in old}, old)


if __name__ == "__main__":
    unittest.main()
