"""Export repository data for the static research-atlas UI."""
import csv, json, os, glob, re, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'site', 'data'); os.makedirs(OUT, exist_ok=True)
def load(path):
    with open(path, encoding='utf-8') as f: return json.load(f)
graph = load(os.path.join(ROOT, 'kg', 'graph.json'))
graph_ids = {n['id'][6:] for n in graph['nodes'] if n['type'] == 'paper'}
cards = load(os.path.join(ROOT, 'kg', 'gapcards_ranked.json'))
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
    p['paper_id'] = hit['paper_id'] if hit and hit['paper_id'] in graph_ids else ''
    p['encoded'] = bool(hit and hit['paper_id'] in graph_ids)
    p['reading_record'] = hit['reading_record'] if p['encoded'] else ''
    if hit and hit['paper_id'] in graph_ids: matched.add(hit['paper_id'])
    if hit and hit['paper_id'] not in graph_ids:
        hit = None
for e in encoded.values():
    if e['paper_id'] in graph_ids and e['paper_id'] not in matched:
        papers.append({'list':'Encoded literature', 'journal':e['journal'], 'volume':'', 'issue':'', 'date':e['date'], 'section_or_type':'', 'authors':e['authors'], 'pages':'', 'doi':e['doi'], 'title':e['title'], 'include':'Yes', 'pdf_status':'Reading record available', 'pdf_url':'', 'tags':'', 'paper_id':e['paper_id'], 'encoded':True, 'reading_record':e['reading_record']})
uncovered_path = os.path.join(ROOT, 'kg', 'gapcards_uncovered.json')
uncovered = load(uncovered_path) if os.path.exists(uncovered_path) else []
meta = {'generated': datetime.date.today().isoformat(), 'papers_encoded': graph['stats']['papers'],
        'leads_total': len(graph.get('ranked', [])), 'leads_uncovered': len(uncovered),
        'shortlisted': sum(1 for c in cards if c.get('shortlisted')), 'catalogue_rows': len(papers)}
for name, data in [('graph.json', graph), ('gapcards.json', cards), ('papers.json', papers), ('encoded_papers.json', list(encoded.values())), ('meta.json', meta)]:
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f: json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
print(f"Exported {len(graph['nodes'])} nodes, {len(graph['edges'])} edges, {len(cards)} gap cards, {len(papers)} catalogue rows; {len(encoded)} reading records")
