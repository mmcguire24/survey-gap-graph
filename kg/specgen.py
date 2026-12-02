"""Helpers to write compact ingest specs (batch 3)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = ["Research question", "Setup and estimand", "Data", "Methods", "Assumptions (as stated or clearly required)",
       "Evaluation design", "Key results (with numbers)", "Stated limitations", "Stated future work",
       "Claims and support", "Reader notes"]


def C(id, text, es, st, rg, m, e, a, d):
    return dict(id=id, text=text, error_source=es, structure=st, regime=rg, methods=m, estimands=e, assumptions=a, datasets=d)


def CL(id, text, props, ev, status, c="C1"):
    return dict(id=id, text=text, properties=props, evidence=ev, status=status, contribution=c)


def L(id, text, concerns, c="C1"):
    return dict(id=id, text=text, concerns=concerns, contribution=c)


def Q(id, text, st, uses=(), proves=(), relaxes=(), targets=(), tests=(), resolves=(), es=()):
    return dict(id=id, text=text, structure=list(st), error_source=list(es), uses=list(uses), proves=list(proves),
                relaxes=list(relaxes), targets=list(targets), tests=list(tests), resolves=list(resolves))


def spec(meta, sections, short, contributions, claims, limitations, questions):
    assert len(sections) == len(SEC), (meta["paper_id"], len(sections))
    s = {"meta": dict(meta, read_date=__import__("datetime").date.today().isoformat()), "sections": dict(zip(SEC, ["\n".join("- " + x for x in v) if isinstance(v, list) else v for v in sections])),
         "enc": dict(short=short, contributions=contributions, claims=claims, limitations=limitations, questions=questions)}
    os.makedirs(os.path.join(HERE, "specs"), exist_ok=True)
    p = os.path.join(HERE, "specs", meta["paper_id"] + ".json")
    json.dump(s, open(p, "w"), indent=1, ensure_ascii=False)
    return p
