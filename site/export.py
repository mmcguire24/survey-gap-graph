"""Export repository data for the static research-atlas UI."""
import csv, json, os, glob, re, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'site', 'data'); os.makedirs(OUT, exist_ok=True)
def load(path):
    with open(path, encoding='utf-8') as f: return json.load(f)
graph = load(os.path.join(ROOT, 'kg', 'graph.json'))
graph_ids = {n['id'][6:] for n in graph['nodes'] if n['type'] == 'paper'}
cards = load(os.path.join(ROOT, 'kg', 'gapcards_ranked.json'))
# card status from the claims graph (kg/statements.py) and group membership (kg/groups.py); both optional
_prog_path = os.path.join(ROOT, 'kg', 'card_progress.json')
_prog = {c['id']: c for c in load(_prog_path)['cards']} if os.path.exists(_prog_path) else {}
_groups_path = os.path.join(ROOT, 'kg', 'groups_built.json')
groups = load(_groups_path)['groups'] if os.path.exists(_groups_path) else []
_in_group = {}
for _g in groups:
    if _g['level'] == 'medium':
        for _c in _g['cards']: _in_group.setdefault(_c, []).append(_g['id'])
for _c in cards:
    _p = _prog.get(_c['id'], {})
    _c['status'] = _p.get('status', 'open'); _c['status_why'] = _p.get('why', '')
    _c['statements'] = _p.get('statements', []); _c['groups'] = _in_group.get(_c['id'], [])
encoded = {}
for path in glob.glob(os.path.join(ROOT, 'reading_records', '*.md')):
    raw = open(path, encoding='utf-8').read()
    if not raw.startswith('---'): continue
    front = raw.split('---', 2)[1]
    def field(name):
        m = re.search(rf'^{name}:\s*(.*?)\s*$', front, re.M)
        return m.group(1).strip().strip('"\'') if m else ''
    pid = field('paper_id')
    if pid: encoded[pid] = {'paper_id': pid, 'doi': field('doi'), 'title': field('title'), 'authors': field('authors'), 'journal': field('journal'), 'date': field('date'), 'reading_record': 'reading_records/' + os.path.basename(path)}
with open(os.path.join(ROOT, 'data', 'papers.csv'), newline='', encoding='utf-8-sig') as f: papers = list(csv.DictReader(f))
matched = set()
for p in papers:
    hit = next((e for e in encoded.values() if e['doi'] and e['doi'].lower() == (p.get('doi') or '').lower()), None)
    if hit and hit['paper_id'] in matched: hit = None   # duplicate catalogue row for the same DOI
    p['paper_id'] = hit['paper_id'] if hit and hit['paper_id'] in graph_ids else ''
    p['encoded'] = bool(hit and hit['paper_id'] in graph_ids)
    p['reading_record'] = hit['reading_record'] if p['encoded'] else ''
    if hit and hit['paper_id'] in graph_ids: matched.add(hit['paper_id'])
    if hit and hit['paper_id'] not in graph_ids:
        hit = None
for e in encoded.values():
    if e['paper_id'] in graph_ids and e['paper_id'] not in matched:
        papers.append({'list':'Encoded literature', 'journal':e['journal'], 'volume':'', 'issue':'', 'date':e['date'], 'section_or_type':'', 'authors':e['authors'], 'pages':'', 'doi':e['doi'], 'title':e['title'], 'include':'Yes', 'pdf_status':'Reading record available', 'pdf_url':'', 'tags':'', 'paper_id':e['paper_id'], 'encoded':True, 'reading_record':e['reading_record']})

# ---- per-paper detail files (reading-record sections + encoding) ----
import shutil, random, math
PD = os.path.join(OUT, 'papers'); shutil.rmtree(PD, ignore_errors=True); os.makedirs(PD)
def split_record(raw):
    parts = raw.split('---', 2)
    front, body = parts[1], parts[2]
    fm = {}
    for line in front.strip().splitlines():
        m = re.match(r'^([a-z_]+):\s*(.*)$', line)
        if m: fm[m.group(1)] = m.group(2).strip()
    body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    secs = []
    for chunk in re.split(r'^## ', body, flags=re.M)[1:]:
        title, _, text = chunk.partition('\n')
        secs.append([title.strip(), text.strip()])
    return fm, secs
n_detail = 0
for path in glob.glob(os.path.join(ROOT, 'reading_records', '*.md')):
    raw = open(path, encoding='utf-8').read()
    if not raw.startswith('---'): continue
    fm, secs = split_record(raw)
    pid = fm.get('paper_id', '').strip('"\'')
    if pid not in graph_ids: continue
    fm['reading_record'] = 'reading_records/' + os.path.basename(path)
    enc_path = os.path.join(ROOT, 'kg', 'encodings', pid + '.json')
    enc = load(enc_path) if os.path.exists(enc_path) else None
    with open(os.path.join(PD, pid + '.json'), 'w', encoding='utf-8') as f:
        json.dump({'id': pid, 'front': fm, 'sections': secs, 'encoding': enc}, f, ensure_ascii=False, separators=(',', ':'))
    n_detail += 1

# ---- precomputed overview map: papers + vocabulary concepts, weighted by shared records ----
CONCEPT = {'method','assumption','problem','property','estimand','structure','regime'}
RECORD = {'contribution','claim','limitation','question'}
ntype = {n['id']: n['type'] for n in graph['nodes']}
w = {}
for e in graph['edges']:
    for a, b in ((e['source'], e['target']), (e['target'], e['source'])):
        if ntype.get(a) in RECORD and ntype.get(b) in CONCEPT:
            pk = 'paper:' + a.split(':')[1]
            if pk in ntype: w[(pk, b)] = w.get((pk, b), 0) + 1
mnodes = {}
for (pk, c), v in w.items():
    mnodes.setdefault(pk, set()); mnodes.setdefault(c, set())
labels = {n['id']: n['label'] for n in graph['nodes']}
ids = sorted(mnodes)
random.seed(7)
pos = {i: [random.uniform(-1, 1), random.uniform(-1, 1)] for i in ids}
k = 0.09
edges = list(w.items())
for it in range(320):
    t = 0.12 * (1 - it / 320) + 0.002
    disp = {i: [0.0, 0.0] for i in ids}
    for ai in range(len(ids)):
        a = ids[ai]
        for bi in range(ai + 1, len(ids)):
            b = ids[bi]
            dx = pos[a][0] - pos[b][0]; dy = pos[a][1] - pos[b][1]
            d2 = dx * dx + dy * dy + 1e-6; f = k * k / d2
            disp[a][0] += dx * f; disp[a][1] += dy * f; disp[b][0] -= dx * f; disp[b][1] -= dy * f
    for (a, b), wt in edges:
        dx = pos[a][0] - pos[b][0]; dy = pos[a][1] - pos[b][1]
        d = math.sqrt(dx * dx + dy * dy) + 1e-6; f = d * (1 + math.log(wt)) / k * 0.05
        disp[a][0] -= dx / d * f * d; disp[a][1] -= dy / d * f * d; disp[b][0] += dx / d * f * d; disp[b][1] += dy / d * f * d
    for i in ids:
        disp[i][0] -= pos[i][0] * 0.15; disp[i][1] -= pos[i][1] * 0.15   # gravity
        m = math.hypot(*disp[i]) + 1e-9; s_ = min(m, t) / m
        pos[i][0] += disp[i][0] * s_; pos[i][1] += disp[i][1] * s_
# spread the dense core: compress the radial distribution (r -> r^0.5) so central nodes don't overlap
cx = sum(p_[0] for p_ in pos.values()) / len(pos); cy_ = sum(p_[1] for p_ in pos.values()) / len(pos)
rs = {i: math.hypot(pos[i][0] - cx, pos[i][1] - cy_) for i in ids}
rmax = max(rs.values()) or 1
for i in ids:
    r = rs[i] or 1e-9; r2 = rmax * (r / rmax) ** 0.5
    pos[i] = [cx + (pos[i][0] - cx) / r * r2, cy_ + (pos[i][1] - cy_) / r * r2]
xs = [p_[0] for p_ in pos.values()]; ys = [p_[1] for p_ in pos.values()]
sx = 2200 / (max(xs) - min(xs) + 1e-9); sy = 1500 / (max(ys) - min(ys) + 1e-9)
reach = {}
for (pk, c), v in w.items(): reach.setdefault(c, set()).add(pk)
gmap = {'nodes': [{'id': i, 'type': ntype[i], 'label': labels[i], 'x': round((pos[i][0] - min(xs)) * sx, 1), 'y': round((pos[i][1] - min(ys)) * sy, 1), 'reach': len(reach.get(i, ()))} for i in ids],
        'edges': [{'s': a, 't': b, 'w': v} for (a, b), v in edges]}
with open(os.path.join(OUT, 'graph_map.json'), 'w', encoding='utf-8') as f: json.dump(gmap, f, separators=(',', ':'))
print(f"Map: {len(gmap['nodes'])} nodes, {len(gmap['edges'])} edges; {n_detail} paper detail files")

uncovered_path = os.path.join(ROOT, 'kg', 'gapcards_uncovered.json')
uncovered = load(uncovered_path) if os.path.exists(uncovered_path) else []
meta = {'generated': datetime.date.today().isoformat(), 'papers_encoded': graph['stats']['papers'],
        'leads_total': len(graph.get('ranked', [])), 'leads_uncovered': len(uncovered),
        'shortlisted': sum(1 for c in cards if c.get('shortlisted')), 'catalogue_rows': len(papers),
        'card_status': {st: sum(1 for c in cards if c['status'] == st) for st in sorted({c['status'] for c in cards})},
        'statements': graph['stats'].get('statements', 0)}
for name, data in [('graph.json', graph), ('gapcards.json', cards), ('papers.json', papers), ('encoded_papers.json', list(encoded.values())), ('meta.json', meta), ('groups.json', groups)]:
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f: json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
print(f"Exported {len(graph['nodes'])} nodes, {len(graph['edges'])} edges, {len(cards)} gap cards, {len(papers)} catalogue rows; {len(encoded)} reading records")
