# Module (no output): loads listlp and bounds/data/lists.json for the c_*.py checks. Copied from round-2 f5-claims 2026-12-13, engine path made relative.
import sys, json, os
ENG = os.environ.get("LISTLP_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "bounds"))
sys.path.insert(0, ENG)
import listlp as L
def load_lists():
    d = json.load(open(os.path.join(ENG, 'data/lists.json')))
    out = []
    for k, v in d['lists'].items() if isinstance(d.get('lists'), dict) else [(x.get('key'), x) for x in d['lists']]:
        out.append(L.ListData(J=v['J'], n0=v['n0'], n1=v['n1'], affirmative=v.get('affirmative', True), key=k))
    return out
