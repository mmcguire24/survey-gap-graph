// Survey Gap Graph — Research Atlas (static client).
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const REPO = 'https://github.com/mmcguire24/survey-gap-graph/blob/main/';
const colors = {paper:'#254e60',contribution:'#c28b4c',claim:'#7e9eaa',limitation:'#c4776d',question:'#4e9389',dataset:'#a6a18b',method:'#477b9a',assumption:'#b18c50',problem:'#bd716b',property:'#7e8bba',estimand:'#6c9d83',structure:'#8c78a9',regime:'#9b8c7c'};
const labels = {paper:'Paper',contribution:'Contribution',claim:'Claim',limitation:'Limitation',question:'Question',dataset:'Dataset',method:'Method',assumption:'Assumption',problem:'Error source',property:'Property',estimand:'Estimand',structure:'Structure',regime:'Regime'};
const CONCEPT_TYPES = ['method','assumption','problem','property','estimand','structure','regime'];
const VIEWS = ['overview','graph','gaps','papers','paper','concepts','faq'];

let graph, cards, papers, meta = {}, cy = null, cyFailed = false, selectedCard = null;
let nodeById, adjacency, paperById, mapData = null, mode = 'map', hiddenTypes = new Set();
const detailCache = new Map();

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const debounce = (fn, ms) => { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); }; };
const paperOf = id => { const m = /^(?:contribution|claim|limitation|question|paper):([^:]+)/.exec(id); return m ? m[1] : null; };
const recordUrl = path => path ? REPO + path.replace(/^claude\//, '') : '';
const doiUrl = doi => doi ? 'https://doi.org/' + encodeURIComponent(doi).replace(/%2F/g, '/') : '';
const paperTitle = pid => paperById.get(pid)?.title || nodeById.get('paper:' + pid)?.label || pid;
const fmtDate = iso => { const d = new Date(iso + 'T00:00:00'); return isNaN(d) ? iso : d.toLocaleDateString('en-GB', {day:'2-digit', month:'short', year:'numeric'}); };

async function init() {
  try {
    [graph, cards, papers] = await Promise.all(['graph','gapcards','papers'].map(x =>
      fetch(`data/${x}.json`).then(r => { if (!r.ok) throw Error(r.status); return r.json(); })));
    meta = await fetch('data/meta.json').then(r => r.ok ? r.json() : {}).catch(() => ({}));
  } catch (e) {
    $('main').innerHTML = '<section class="view active"><div class="page-heading"><div><h1>Data could not be loaded</h1><p>Serve this folder over HTTP (for example, <code>python -m http.server</code>) rather than opening index.html directly.</p></div></div></section>';
    return;
  }
  nodeById = new Map(graph.nodes.map(n => [n.id, n]));
  adjacency = new Map();
  graph.edges.forEach(e => {
    (adjacency.get(e.source) || adjacency.set(e.source, []).get(e.source)).push(e);
    (adjacency.get(e.target) || adjacency.set(e.target, []).get(e.target)).push(e);
  });
  paperById = new Map(papers.filter(p => p.paper_id).map(p => [p.paper_id, p]));
  fillFaq(); renderStats(); setupNav(); setupGaps(); setupPapers(); setupConcepts();
  route();
  window.addEventListener('hashchange', route);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && location.hash.startsWith('#graph/') && document.activeElement?.id !== 'graph-search') location.hash = '#graph'; });
}

/* ---------- overview ---------- */
function renderStats() {
  const s = graph.stats, papersEncoded = meta.papers_encoded ?? s.papers;
  const leadsTotal = meta.leads_total ?? (graph.ranked || []).length;
  const leadsCovered = leadsTotal - (meta.leads_uncovered ?? 0);
  $('#stat-grid').innerHTML = [[papersEncoded, 'Papers encoded in the graph'], [s.nodes.toLocaleString(), 'Graph nodes'], [s.edges.toLocaleString(), 'Relationships'], [cards.length, 'Research gap cards']]
    .map(x => `<div class="stat-card"><strong>${x[0]}</strong><span>${x[1]}</span></div>`).join('');
  $('#graph-count').textContent = s.nodes.toLocaleString();
  $('#gap-count').textContent = cards.length;
  $('#catalogue-count').textContent = papers.length;
  if (meta.generated) $('#snapshot-date').textContent = 'Repository snapshot · ' + fmtDate(meta.generated);
  const count = t => cards.filter(c => c.tier === t).length;
  $('#gap-summary').innerHTML = [[count('A'), 'Tier A · highest closability'], [count('B'), 'Tier B · passing cards'], [cards.filter(c => c.shortlisted).length, 'Current shortlist'], [`${leadsCovered} / ${leadsTotal}`, 'Graph leads covered']]
    .map(x => `<div class="mini-stat"><strong>${x[0]}</strong><span>${x[1]}</span></div>`).join('');
}

function fillFaq() {
  const v = {papers: meta.papers_encoded ?? graph.stats.papers, nodes: graph.stats.nodes.toLocaleString(), cards: cards.length, leads: meta.leads_total ?? (graph.ranked || []).length};
  $$('[data-stat]').forEach(e => { if (v[e.dataset.stat] != null) e.textContent = v[e.dataset.stat]; });
}

/* ---------- routing ---------- */
function setupNav() {
  $$('.nav-btn').forEach(b => b.onclick = () => { location.hash = '#' + b.dataset.view; });
  $$('[data-go]').forEach(b => b.onclick = () => { location.hash = '#' + b.dataset.go; });
}
function show(view) {
  const changed = !$('#' + view).classList.contains('active');
  $$('.view').forEach(v => v.classList.toggle('active', v.id === view));
  $$('.nav-btn').forEach(b => { const on = b.dataset.view === (view === 'paper' ? 'papers' : view); b.classList.toggle('active', on); b.setAttribute('aria-current', on ? 'page' : 'false'); });
  if (changed) window.scrollTo({top: 0});
}
function route() {
  const [view, ...rest] = location.hash.slice(1).split('/');
  const arg = decodeURIComponent(rest.join('/'));
  const v = VIEWS.includes(view) ? view : 'overview';
  show(v);
  if (v !== 'paper') document.title = 'Survey Gap Graph — Research Atlas';
  if (v === 'graph') {
    ensureGraph().then(ok => { if (!ok || !$('#graph').classList.contains('active')) return; cy.resize(); if (arg) showFocus(arg); else showMap(); });
  } else if (v === 'gaps') {
    if (arg && arg !== selectedCard) showGap(arg);
    else if (!arg && selectedCard) { selectedCard = null; renderGapList(); emptyGap(); }
  } else if (v === 'paper') {
    showPaper(arg);
  }
}

/* ---------- graph explorer ---------- */
// Default view is a precomputed "map" (papers + shared concepts, positions from export.py) so it paints instantly.
// Selecting a node and opening its neighbourhood builds a small graph on demand instead of laying out all 1,323 nodes.
const RECORD_TYPES = ['contribution', 'claim', 'limitation', 'question'];
const short = l => l.length > 52 ? l.slice(0, 50) + '…' : l;
let mapEls = null, selectedId = null;

async function ensureGraph() {
  if (cy) return true;
  if (cyFailed) return false;
  if (typeof cytoscape !== 'function') {
    cyFailed = true;
    $('#cy').innerHTML = '<div class="empty-detail"><strong>The graph library could not be loaded.</strong><p>The other views still work.</p></div>';
    $('#graph-visible-count').textContent = 'Unavailable';
    return false;
  }
  if (!mapData) {
    try { mapData = await fetch('data/graph_map.json').then(r => { if (!r.ok) throw Error(r.status); return r.json(); }); }
    catch (e) { cyFailed = true; $('#cy').innerHTML = '<div class="empty-detail"><strong>Graph data could not be loaded.</strong></div>'; return false; }
  }
  if (cy) return true;   // another call finished first
  cy = cytoscape({
    container: $('#cy'), elements: [], wheelSensitivity: .25, minZoom: .2, maxZoom: 4,
    hideEdgesOnViewport: true, pixelRatio: 1,
    style: [
      {selector: 'node', style: {'background-color': 'data(color)', 'label': '', 'font-family': 'DM Sans', 'font-size': 10, 'color': '#29414b', 'text-wrap': 'wrap', 'text-max-width': 120, 'width': 'data(size)', 'height': 'data(size)', 'border-width': 1, 'border-color': '#fff', 'text-valign': 'bottom', 'text-margin-y': 4, 'text-background-color': '#fbfcfb', 'text-background-opacity': .8, 'text-background-padding': 1}},
      {selector: 'node[type="paper"]', style: {'shape': 'round-rectangle'}},
      {selector: '.lbl', style: {'label': 'data(short)'}},
      {selector: '.big', style: {'label': 'data(short)', 'min-zoomed-font-size': 5, 'font-size': 11, 'font-weight': 600}},
      {selector: 'edge', style: {'width': 'data(width)', 'line-color': '#c9d5d7', 'curve-style': 'haystack', 'haystack-radius': 0, 'opacity': .35}},
      {selector: '.faded', style: {'opacity': .07, 'label': ''}},
      {selector: '.neighbor', style: {'label': 'data(short)', 'z-index': 9}},
      {selector: '.hover', style: {'label': 'data(short)', 'z-index': 20}},
      {selector: '.highlight', style: {'border-width': 3, 'border-color': '#163b4b', 'label': 'data(short)', 'font-weight': 700, 'z-index': 10}},
      {selector: '.edge-highlight', style: {'line-color': '#397d77', 'opacity': .9}},
      {selector: '.match', style: {'border-width': 3, 'border-color': '#bd8b43', 'label': 'data(short)'}},
    ],
  });
  cy.on('tap', 'node', ev => {
    const id = ev.target.id();
    if (mode === 'focus') location.hash = '#graph/' + encodeURIComponent(id); else selectMapNode(id);
  });
  cy.on('tap', ev => { if (ev.target === cy && mode === 'map') clearSelection(); });
  cy.on('mouseover', 'node', ev => { ev.target.addClass('hover'); $('#cy').style.cursor = 'pointer'; });
  cy.on('mouseout', 'node', ev => { ev.target.removeClass('hover'); $('#cy').style.cursor = ''; });
  $('#graph-search').oninput = debounce(runSearch, 150);
  $('#graph-search').onkeydown = ev => { if (ev.key === 'Enter') { const f = $('#search-results button'); if (f) f.click(); } };
  $('#reset-graph').onclick = () => { $('#graph-search').value = ''; runSearch(); if (location.hash === '#graph') showMap(); else location.hash = '#graph'; };
  return true;
}
const nodeSize = n => n.type === 'paper' ? 8 : Math.min(30, 9 + Math.sqrt(n.reach || 1) * 3.2);
function buildLegend(counts) {
  $('#legend').innerHTML = Object.keys(labels).filter(t => counts[t]).map(t => `<button class="legend-item ${hiddenTypes.has(t) ? 'off' : ''}" data-type="${t}"><i class="legend-dot" style="background:${colors[t]}"></i>${labels[t]}<span>${counts[t]}</span></button>`).join('');
  $$('#legend [data-type]').forEach(b => b.onclick = () => { const t = b.dataset.type; hiddenTypes.has(t) ? hiddenTypes.delete(t) : hiddenTypes.add(t); applyHidden(); buildLegend(counts); });
}
function applyHidden() {
  cy.batch(() => cy.nodes().forEach(n => n.style('display', hiddenTypes.has(n.data('type')) ? 'none' : 'element')));
  updateCounts();
}
function updateCounts() {
  const n = cy.nodes(':visible').length, e = cy.edges(':visible').length;
  $('#graph-visible-count').textContent = `${n.toLocaleString()} nodes · ${e.toLocaleString()} edges`;
}
function setCrumb(html) { $('#graph-crumb').innerHTML = html; }
function loadElements(nodes, edges, layout) {
  cy.batch(() => {
    cy.elements().remove();
    cy.add([...nodes, ...edges]);
  });
  if (layout) layout();
  const counts = {}; cy.nodes().forEach(n => counts[n.data('type')] = (counts[n.data('type')] || 0) + 1);
  buildLegend(counts); applyHidden();
}
function showMap() {
  mode = 'map'; selectedId = null;
  if (!mapEls) {
    mapEls = {
      nodes: mapData.nodes.map(n => ({data: {id: n.id, label: n.label, short: short(n.label), type: n.type, color: colors[n.type] || '#888', size: nodeSize(n)}, position: {x: n.x, y: n.y}, classes: n.type !== 'paper' && n.reach >= 12 ? 'big' : ''})),
      edges: mapData.edges.map((e, i) => ({data: {id: 'm' + i, source: e.s, target: e.t, width: Math.min(2.2, .5 + Math.log(e.w) * .6)}})),
    };
  }
  loadElements(mapEls.nodes, mapEls.edges, () => { cy.layout({name: 'preset', fit: true, padding: 30}).run(); });
  setCrumb('<i class="live-dot"></i> MAP · papers and shared concepts');
  $('#reset-graph').style.visibility = 'hidden';
  $('#node-detail').innerHTML = emptyNodeDetail(true);
  runSearch();
}
function clearSelection() {
  selectedId = null;
  cy.elements().removeClass('faded highlight neighbor edge-highlight');
  $('#node-detail').innerHTML = emptyNodeDetail(true);
}
function selectMapNode(id) {
  const n = cy.getElementById(id); if (!n.length) return;
  selectedId = id;
  cy.batch(() => {
    cy.elements().removeClass('highlight neighbor edge-highlight').addClass('faded');
    const hood = n.closedNeighborhood(); hood.removeClass('faded'); hood.nodes().addClass('neighbor'); n.addClass('highlight'); hood.edges().addClass('edge-highlight');
  });
  renderNodeDetail(id);
}
// Nodes shown when browsing outward from `id`.
function neighbourhood(id) {
  const d = nodeById.get(id), nodes = new Set([id]), edges = [];
  const addEdge = (a, b, wt) => edges.push({s: a, t: b, w: wt || 1});
  if (d.type === 'paper') {
    const pid = d.id.slice(6), recs = new Set(), q = [id];
    while (q.length) { const x = q.pop(); (adjacency.get(x) || []).forEach(e => { const o = e.source === x ? e.target : e.source, t = nodeById.get(o)?.type; if (RECORD_TYPES.includes(t) && paperOf(o) === pid && !recs.has(o)) { recs.add(o); q.push(o); } }); }
    recs.forEach(r => nodes.add(r));
    const all = new Set(nodes);
    nodes.forEach(r => (adjacency.get(r) || []).forEach(e => { const o = e.source === r ? e.target : e.source; if (nodeById.has(o) && (RECORD_TYPES.includes(nodeById.get(o).type) ? paperOf(o) === pid : true)) all.add(o); }));
    graph.edges.forEach(e => { if (all.has(e.source) && all.has(e.target)) addEdge(e.source, e.target); });
    return {ids: all, edges};
  }
  if (CONCEPT_TYPES.includes(d.type)) {
    const ids = new Set([id]);
    mapData.edges.forEach(e => { if (e.s === id || e.t === id) { ids.add(e.s); ids.add(e.t); addEdge(e.s, e.t, e.w); } });
    (adjacency.get(id) || []).forEach(e => { const o = e.source === id ? e.target : e.source; if (CONCEPT_TYPES.includes(nodeById.get(o)?.type)) { ids.add(o); addEdge(e.source, e.target); } });
    return {ids, edges};
  }
  const ids = new Set([id]);
  (adjacency.get(id) || []).forEach(e => { ids.add(e.source); ids.add(e.target); addEdge(e.source, e.target); });
  const pid = paperOf(id); if (pid && nodeById.has('paper:' + pid)) { ids.add('paper:' + pid); addEdge(id, 'paper:' + pid); }
  return {ids, edges};
}
function showFocus(id) {
  if (!nodeById.has(id)) { location.hash = '#graph'; return; }
  mode = 'focus'; selectedId = id;
  const {ids, edges} = neighbourhood(id);
  const nodes = [...ids].map(i => { const n = nodeById.get(i); return {data: {id: i, label: n.label, short: short(n.label), type: n.type, color: colors[n.type] || '#888', size: i === id ? 26 : (n.type === 'paper' ? 14 : 11)}, classes: 'lbl'}; });
  const seen = new Set();
  const els = edges.filter(e => ids.has(e.s) && ids.has(e.t)).map((e, i) => ({data: {id: 'f' + i, source: e.s, target: e.t, width: Math.min(2.4, .8 + Math.log(e.w) * .6)}}))
    .filter(e => { const k = e.data.source + '|' + e.data.target; if (seen.has(k)) return false; seen.add(k); return true; });
  // distance from the focus node within the shown subgraph -> concentric rings, focus in the middle
  const dist = new Map([[id, 0]]), qq = [id], nb = new Map();
  els.forEach(e => { (nb.get(e.data.source) || nb.set(e.data.source, []).get(e.data.source)).push(e.data.target); (nb.get(e.data.target) || nb.set(e.data.target, []).get(e.data.target)).push(e.data.source); });
  while (qq.length) { const x = qq.shift(); (nb.get(x) || []).forEach(o => { if (!dist.has(o)) { dist.set(o, dist.get(x) + 1); qq.push(o); } }); }
  const maxd = Math.max(...dist.values(), 1);
  nodes.forEach(n => { n.data.lvl = maxd - (dist.get(n.data.id) ?? maxd); });
  loadElements(nodes, els, () => {
    cy.layout({name: 'concentric', animate: false, fit: true, padding: 50, concentric: n => n.data('lvl'), levelWidth: () => 1, minNodeSpacing: nodes.length > 40 ? 26 : 40, spacingFactor: 1.15, avoidOverlap: true}).run();
  });
  const n = nodeById.get(id);
  cy.getElementById(id).addClass('highlight');
  cy.edges().addClass('edge-highlight');
  setCrumb(`<a href="#graph" class="crumb-back">← MAP</a> <span class="crumb-sep">/</span> <i class="legend-dot" style="background:${colors[n.type]}"></i> ${esc(labels[n.type] || n.type).toUpperCase()} · ${esc(short(n.label))}`);
  $('#reset-graph').style.visibility = 'visible';
  renderNodeDetail(id);
}
function emptyNodeDetail(isMap) {
  return `<div class="empty-detail"><div class="empty-glyph">◉</div><strong>Select a node</strong><p>${isMap ? 'Large nodes are shared concepts; small squares are papers. Select one to see its links.' : 'Node details and connected records will appear here.'}</p></div>`;
}
function renderNodeDetail(id) {
  const d = nodeById.get(id) || {};
  const groups = {};
  (adjacency.get(id) || []).forEach(e => { const other = nodeById.get(e.source === id ? e.target : e.source); if (other) (groups[e.relation] ??= []).push(other); });
  const total = Object.values(groups).reduce((a, g) => a + g.length, 0);
  const pid = d.type === 'paper' ? id.slice(6) : paperOf(id), paper = pid ? paperById.get(pid) : null;
  const relatedCards = pid ? cards.filter(c => (c.card.anchors || []).some(a => a.paper === pid && (d.type === 'paper' || id.endsWith(':' + a.ref)))) : [];
  const actions = [];
  if (mode === 'map') actions.push(`<a class="primary-link" href="#graph/${encodeURIComponent(id)}">Open neighbourhood →</a>`);
  if (pid && paper?.encoded) actions.push(`<a class="primary-link alt" href="#paper/${esc(pid)}">${d.type === 'paper' ? 'Open paper details →' : 'Open its paper →'}</a>`);
  if (d.reading_record) actions.push(`<a href="${esc(recordUrl(d.reading_record))}" target="_blank" rel="noopener">Reading record ↗</a>`);
  if (d.type === 'paper' && paper?.doi) actions.push(`<a href="${esc(doiUrl(paper.doi))}" target="_blank" rel="noopener">DOI ${esc(paper.doi)} ↗</a>`);
  const nav = x => mode === 'map' && !(mapData && mapEls && cy.getElementById(x.id).length) ? `href="#graph/${encodeURIComponent(x.id)}"` : `href="#graph/${encodeURIComponent(x.id)}"`;
  $('#node-detail').innerHTML = `
    <div class="detail-type"><i class="legend-dot" style="background:${colors[d.type] || '#999'}"></i>${esc(labels[d.type] || d.type)}</div>
    <div class="detail-title">${esc(d.label)}</div>
    <div class="detail-copy mono">${esc(id)}</div>
    ${actions.length ? `<div class="detail-section detail-links">${actions.join('')}</div>` : ''}
    ${pid && d.type !== 'paper' ? `<div class="detail-section"><h4>FROM PAPER</h4><a class="linkish" href="#graph/${encodeURIComponent('paper:' + pid)}">${esc(paperTitle(pid))}</a></div>` : ''}
    ${d.type === 'paper' && paper ? `<div class="detail-section"><h4>PUBLICATION</h4><p class="detail-copy">${esc(paper.authors || '')}<br>${esc(paper.journal || '')} · ${esc(paper.date || '')}</p></div>` : ''}
    ${d.status && !d.evidence ? `<div class="detail-section"><h4>VOCABULARY STATUS</h4><p class="detail-copy">${esc(d.status)}</p></div>` : ''}
    ${d.evidence ? `<div class="detail-section"><h4>EVIDENCE / CLAIM STATUS</h4><p class="detail-copy">${esc(d.evidence)} · ${esc(d.status || '')}</p></div>` : ''}
    ${relatedCards.length ? `<div class="detail-section"><h4>GAP CARDS ANCHORED HERE · ${relatedCards.length}</h4><div class="link-list">${relatedCards.map(c => `<a class="linkish" href="#gaps/${esc(c.id)}"><b>${esc(c.id)}</b> ${esc(c.title)}</a>`).join('')}</div></div>` : ''}
    <div class="detail-section"><h4>CONNECTED RECORDS · ${total}</h4><div class="link-list">${Object.entries(groups).sort((a, b) => b[1].length - a[1].length).map(([r, arr]) =>
      `<details class="rel-group" ${arr.length <= 8 ? 'open' : ''}><summary>${esc(r)} <span>${arr.length}</span></summary>${arr.slice(0, 80).map(x => `<a class="linkish" href="#graph/${encodeURIComponent(x.id)}"><i class="legend-dot" style="background:${colors[x.type] || '#999'}"></i>${esc(x.label)}</a>`).join('')}${arr.length > 80 ? `<div class="detail-copy">+${arr.length - 80} more</div>` : ''}</details>`).join('')}</div></div>`;
  $('#node-detail').scrollTop = 0;
}
// Search across all 1,323 nodes; results navigate to that node's neighbourhood.
function runSearch() {
  const q = $('#graph-search').value.toLowerCase().trim(), box = $('#search-results');
  if (cy && mode === 'map') cy.nodes().removeClass('match');
  if (!q) { box.hidden = true; box.innerHTML = ''; return; }
  const hits = graph.nodes.filter(n => n.label.toLowerCase().includes(q) || n.id.toLowerCase().includes(q));
  const rank = n => (n.type === 'paper' ? 0 : CONCEPT_TYPES.includes(n.type) ? 1 : 2);
  hits.sort((a, b) => rank(a) - rank(b));
  if (cy && mode === 'map') hits.forEach(n => { const m = cy.getElementById(n.id); if (m.length) m.addClass('match'); });
  box.hidden = false;
  box.innerHTML = `<div class="result-count">${hits.length} match${hits.length === 1 ? '' : 'es'}</div>` + hits.slice(0, 40).map(n => `<button data-node="${esc(n.id)}"><i class="legend-dot" style="background:${colors[n.type]}"></i><span>${esc(short(n.label))}</span><em>${esc(labels[n.type] || n.type)}</em></button>`).join('');
  $$('#search-results [data-node]').forEach(b => b.onclick = () => { location.hash = '#graph/' + encodeURIComponent(b.dataset.node); });
}

/* ---------- paper detail ---------- */
const SECTION_ORDER_NOTE = {'Reader notes': 'Reader judgments, not the authors’ claims'};
function inline(t) {
  return esc(t).replace(/`([^`]+)`/g, '<code>$1</code>').replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\[reader note\]/gi, '<span class="rn">reader note</span>');
}
function md(text) {
  const lines = text.split('\n'); let out = '', i = 0;
  while (i < lines.length) {
    const l = lines[i];
    if (!l.trim()) { i++; continue; }
    if (/^\s*([-*]|\d+\.)\s+/.test(l)) {
      const ordered = /^\s*\d+\./.test(l); const items = [];
      while (i < lines.length && lines[i].trim() && (/^\s*([-*]|\d+\.)\s+/.test(lines[i]) || /^\s+\S/.test(lines[i]))) {
        if (/^\s*([-*]|\d+\.)\s+/.test(lines[i])) items.push(lines[i].replace(/^\s*([-*]|\d+\.)\s+/, '')); else items[items.length - 1] += ' ' + lines[i].trim();
        i++;
      }
      out += `<${ordered ? 'ol' : 'ul'}>${items.map(x => `<li>${inline(x)}</li>`).join('')}</${ordered ? 'ol' : 'ul'}>`;
    } else if (l.includes('|') && (lines[i + 1] || '').match(/^\s*\|?[\s:-]+\|/)) {
      const rows = []; while (i < lines.length && lines[i].includes('|')) { rows.push(lines[i]); i++; }
      const cells = r => r.replace(/^\s*\||\|\s*$/g, '').split('|').map(c => c.trim());
      const head = cells(rows[0]), body = rows.slice(2).map(cells);
      out += `<div class="tbl"><table><thead><tr>${head.map(h => `<th>${inline(h)}</th>`).join('')}</tr></thead><tbody>${body.map(r => `<tr>${r.map(c => `<td>${inline(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
    } else {
      const para = []; while (i < lines.length && lines[i].trim() && !/^\s*([-*]|\d+\.)\s+/.test(lines[i])) { para.push(lines[i].trim()); i++; }
      out += `<p>${inline(para.join(' '))}</p>`;
    }
  }
  return out;
}
function claimsTable(text) {
  const rows = text.split('\n').map(l => l.replace(/^\s*[-*]\s+/, '').trim()).filter(Boolean).map(l => l.split(/\s+\|\s+/));
  if (!rows.every(r => r.length >= 2)) return md(text);
  return `<div class="tbl"><table><thead><tr><th>Claim</th><th>Support</th><th>Where</th></tr></thead><tbody>${rows.map(r => `<tr><td>${inline(r[0])}</td><td>${inline(r[1] || '')}</td><td>${inline(r.slice(2).join(' | '))}</td></tr>`).join('')}</tbody></table></div>`;
}
const slug = t => t.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const termIndex = () => termIndex.m ||= new Map(graph.nodes.filter(n => CONCEPT_TYPES.includes(n.type)).map(n => [n.id.slice(n.id.indexOf(':') + 1), n]));
function chips(terms, cls = '') {
  return (terms || []).map(t => { const n = termIndex().get(t); return n ? `<a class="chip ${cls}" href="#graph/${encodeURIComponent(n.id)}" title="${esc(labels[n.type])} · ${esc(t)}"><i class="legend-dot" style="background:${colors[n.type]}"></i>${esc(n.label)}</a>` : `<span class="chip ${cls}">${esc(t)}</span>`; }).join('');
}
const chipRow = (name, terms) => (terms && terms.length) ? `<div class="chip-row"><span class="chip-label">${name}</span>${chips(terms)}</div>` : '';
async function showPaper(arg) {
  const root = $('#paper-detail');
  let id = arg, row = null;
  if (id.startsWith('doi/')) { const doi = id.slice(4).toLowerCase(); row = papers.find(p => (p.doi || '').toLowerCase() === doi); id = row?.paper_id || ''; }
  else row = paperById.get(id) || null;
  if (!row && !id) { root.innerHTML = '<div class="empty-state">Paper not found. <a href="#papers">Back to papers</a></div>'; return; }
  root.innerHTML = '<div class="empty-state">Loading…</div>';
  let det = null;
  if (id && row?.encoded) {
    if (!detailCache.has(id)) { try { detailCache.set(id, await fetch(`data/papers/${id}.json`).then(r => { if (!r.ok) throw Error(r.status); return r.json(); })); } catch (e) { detailCache.set(id, null); } }
    det = detailCache.get(id);
    if (location.hash !== '#paper/' + arg && decodeURIComponent(location.hash.slice(7)) !== arg) return;   // navigated away while loading
  }
  document.title = (row?.title || 'Paper') + ' — Survey Gap Graph';
  const fm = det?.front || {}, enc = det?.encoding;
  const secs = det?.sections || [], get = n => secs.find(s => s[0].toLowerCase().startsWith(n))?.[1];
  const links = [];
  if (row?.doi) links.push(`<a href="${esc(doiUrl(row.doi))}" target="_blank" rel="noopener">DOI ↗</a>`);
  if (fm.source_url && /^https?:/.test(fm.source_url)) links.push(`<a href="${esc(fm.source_url)}" target="_blank" rel="noopener">Full text read ↗</a>`);
  if (row?.reading_record) links.push(`<a href="${esc(recordUrl(row.reading_record))}" target="_blank" rel="noopener">Reading record ↗</a>`);
  if (row?.encoded) links.push(`<a href="#graph/${encodeURIComponent('paper:' + id)}">Open in graph →</a>`);
  const relCards = cards.filter(c => (c.card.anchors || []).some(a => a.paper === id));
  const pidx = papers.filter(p => p.encoded), pos = pidx.findIndex(p => p.paper_id === id);
  const adj = pos >= 0 ? `<div class="paper-pager">${pos > 0 ? `<a href="#paper/${esc(pidx[pos - 1].paper_id)}">← ${esc(short(pidx[pos - 1].title))}</a>` : '<span></span>'}${pos < pidx.length - 1 ? `<a href="#paper/${esc(pidx[pos + 1].paper_id)}">${esc(short(pidx[pos + 1].title))} →</a>` : ''}</div>` : '';

  let body = '';
  if (!det) {
    body = `<div class="notice">This paper is in the catalogue but has not been ingested yet, so there are no extracted findings.${row?.pdf_status ? ` Full-text status: <b>${esc(row.pdf_status)}</b>.` : ''}</div>`;
  } else {
    const glance = [['Research question', get('research question')], ['Key results', get('key results')]].filter(x => x[1]);
    body += `<div class="glance">${glance.map(([t, x]) => `<div><h3>${t}</h3>${md(x)}</div>`).join('')}</div>`;
    if (enc) {
      body += `<section class="p-sec" id="s-extracted"><h2>What we extracted</h2><p class="sec-note">Structured encoding of this paper against the controlled vocabulary. Tags link into the graph.</p>
        ${(enc.contributions || []).map(c => `<div class="enc-card"><div class="enc-id">${esc(c.id)} · CONTRIBUTION</div><p class="enc-text">${esc(c.text)}</p>${chipRow('Error source', c.error_source)}${chipRow('Structure', c.structure)}${chipRow('Regime', c.regime)}${chipRow('Methods', c.methods)}${chipRow('Estimands', c.estimands)}${chipRow('Assumptions', c.assumptions)}${(c.datasets || []).length ? `<div class="chip-row"><span class="chip-label">Datasets</span>${c.datasets.map(d => `<span class="chip">${esc(d)}</span>`).join('')}</div>` : ''}</div>`).join('')}
        ${(enc.claims || []).length ? `<h3>Claims</h3>${enc.claims.map(c => `<div class="enc-card"><div class="enc-id">${esc(c.id)} · <span class="status st-${esc(c.status)}">${esc(c.status)}</span> · ${esc(c.evidence)}</div><p class="enc-text">${esc(c.text)}</p>${chipRow('Properties', c.properties)}</div>`).join('')}` : ''}
        ${(enc.limitations || []).length ? `<h3>Limitations</h3>${enc.limitations.map(c => `<div class="enc-card"><div class="enc-id">${esc(c.id)}</div><p class="enc-text">${esc(c.text)}</p>${chipRow('Concerns', c.concerns)}</div>`).join('')}` : ''}
        ${(enc.questions || []).length ? `<h3>Open questions this paper points to</h3><p class="sec-note">Each is checkable without a new survey (proof, simulation or reanalysis).</p>${enc.questions.map(q => `<div class="enc-card q"><div class="enc-id">${esc(q.id)} · QUESTION</div><p class="enc-text">${esc(q.text)}</p>${chipRow('Uses', q.uses)}${chipRow('Proves', q.proves)}${chipRow('Relaxes', q.relaxes)}${chipRow('Targets', q.targets)}${chipRow('Tests', q.tests)}${chipRow('Structure', q.structure)}</div>`).join('')}` : ''}</section>`;
    }
    if (relCards.length) body += `<section class="p-sec" id="s-cards"><h2>Gap cards anchored here <span class="count">${relCards.length}</span></h2><div class="link-list">${relCards.map(c => `<a class="gap-card" href="#gaps/${esc(c.id)}"><div class="gap-card-top"><span class="card-id">${esc(c.id)}</span><span class="tier-pill ${esc(c.tier.toLowerCase())}">${c.tier === 'reject' ? 'REJECT' : 'TIER ' + esc(c.tier.toUpperCase())}</span></div><strong>${esc(c.title)}</strong><p>${esc(c.card.result)}</p></a>`).join('')}</div></section>`;
    const isGlance = s => /^(research question|key results)/i.test(s[0]);
    body += secs.filter(s => !isGlance(s) && s[1]).map(([t, x]) =>
      `<section class="p-sec" id="s-${slug(t)}"><h2>${esc(t.replace(/ \(as stated.*\)/, ''))}</h2>${SECTION_ORDER_NOTE[t] ? `<p class="sec-note">${SECTION_ORDER_NOTE[t]}</p>` : ''}${t.toLowerCase().startsWith('claims and support') ? claimsTable(x) : md(x)}</section>`).join('');
    if (fm.gaps_in_reading && fm.gaps_in_reading !== '[]') body += `<p class="provenance">Not seen in reading: ${esc(fm.gaps_in_reading.replace(/^\[|\]$/g, ''))}</p>`;
    body += `<p class="provenance">Source read: ${esc(fm.source_version || '—')} · method: ${esc(fm.read_method || '—')} · read ${esc(fm.read_date || '—')}. Records are paraphrased summaries written for this project, not the paper’s text.</p>`;
  }
  const toc = det ? [['Overview', 'top'], ...(enc ? [['What we extracted', 's-extracted']] : []), ...(relCards.length ? [['Gap cards', 's-cards']] : []), ...secs.filter(s => !/^(research question|key results)/i.test(s[0]) && s[1]).map(s => [s[0].replace(/ \(as stated.*\)/, ''), 's-' + slug(s[0])])] : [];
  root.innerHTML = `<a class="back-link" href="#papers">← All papers</a>
    <header class="paper-head" id="top"><div class="eyebrow">${esc(row?.journal || fm.journal || '')} · ${esc(row?.date || fm.date || '')}</div><h1>${esc(row?.title || fm.title)}</h1><p class="byline">${esc(row?.authors || (fm.authors || '').replace(/^\[|\]$/g, ''))}</p>
    <div class="paper-links">${row?.encoded ? '<span class="status-tag">ENCODED</span>' : '<span class="status-tag no">CATALOGUE</span>'}${links.join('')}</div>${row?.tags ? `<div class="tag-row">${row.tags.split(';').map(t => `<span class="chip">${esc(t.trim())}</span>`).join('')}</div>` : ''}</header>
    <div class="paper-layout">${toc.length ? `<nav class="toc" aria-label="On this page">${toc.map(([t, a]) => `<a href="#paper/${esc(arg)}" data-anchor="${a}">${esc(t)}</a>`).join('')}</nav>` : '<span></span>'}<div class="paper-body">${body}${adj}</div></div>`;
  $$('#paper-detail .toc a').forEach(a => a.onclick = ev => { ev.preventDefault(); document.getElementById(a.dataset.anchor)?.scrollIntoView({behavior: 'smooth', block: 'start'}); });
  window.scrollTo({top: 0});
}

/* ---------- gap cards ---------- */
function setupGaps() {
  const kinds = [...new Set(cards.flatMap(c => c.kinds || []))].sort();
  $('#kind-filter').innerHTML = '<option value="all">All contribution types</option>' + kinds.map(k => `<option value="${esc(k)}">${esc(k.replaceAll('_', ' '))}</option>`).join('');
  $('#gap-search').addEventListener('input', debounce(renderGapList, 150));
  ['#tier-filter', '#kind-filter', '#shortlist-only', '#gap-sort'].forEach(s => $(s).addEventListener('change', renderGapList));
  renderGapList();
}
function renderGapList() {
  const q = $('#gap-search').value.toLowerCase().trim(), tier = $('#tier-filter').value, kind = $('#kind-filter').value, short = $('#shortlist-only').checked, sort = $('#gap-sort').value;
  const filtered = cards.filter(c => (tier === 'all' || c.tier === tier) && (kind === 'all' || (c.kinds || []).includes(kind)) && (!short || c.shortlisted) &&
    (!q || [c.id, c.title, c.card.result, c.card.setup?.estimand, ...(c.kinds || []), ...(c.papers || []), ...(c.card.anchors || []).map(a => a.paper)].join(' ').toLowerCase().includes(q)));
  if (sort === 'value') filtered.sort((a, b) => b.value - a.value || b.impact - a.impact);
  else if (sort === 'reach') filtered.sort((a, b) => b.impact - a.impact || b.value - a.value);
  else if (sort === 'id') filtered.sort((a, b) => a.id.localeCompare(b.id, undefined, {numeric: true}));
  $('#gap-results').textContent = `${filtered.length} of ${cards.length} cards`;
  $('#gap-list').innerHTML = filtered.map(c => `<a class="gap-card ${selectedCard === c.id ? 'selected' : ''}" href="#gaps/${esc(c.id)}">
      <div class="gap-card-top"><span class="card-id">${esc(c.id)}</span><span class="tier-pill ${esc(c.tier.toLowerCase())}">${c.tier === 'reject' ? 'REJECT' : 'TIER ' + esc(c.tier.toUpperCase())}</span>${c.shortlisted ? '<span class="shortlist-mark">★ SHORTLIST</span>' : ''}</div>
      <strong>${esc(c.title)}</strong><p>${esc(c.card.result)}</p>
      <div class="gap-card-foot"><span>VALUE ${c.value}</span><span>${c.impact} PAPERS</span><span>${esc((c.kinds || []).join(' / '))}</span></div></a>`).join('')
    || '<div class="empty-state">No cards match those filters.</div>';
}
function emptyGap() {
  $('#gap-detail').innerHTML = '<div class="empty-detail"><div class="empty-glyph">✳</div><strong>Choose a gap card</strong><p>Open a card to inspect its proposed result, anchors, proof route and checks.</p></div>';
}
function showGap(id) {
  const c = cards.find(x => x.id === id);
  if (!c) { emptyGap(); return; }
  selectedCard = id; renderGapList();
  const d = c.card;
  const checkNames = {anchored: 'Anchored to papers', single_result: 'Single result', fixed_setup: 'Fixed setup', proof_route: 'Proof route', verifiable: 'Verifiable', small: 'Small scope', novel: 'Novelty'};
  const list = a => esc((a || []).join(', ') || '—');
  $('#gap-detail').innerHTML = `
    <div class="gap-detail-head"><span class="card-id">${esc(c.id)}</span><span class="tier-pill ${esc(c.tier.toLowerCase())}">${c.tier === 'reject' ? 'REJECT' : 'TIER ' + esc(c.tier.toUpperCase())}</span>${c.shortlisted ? '<span class="shortlist-mark">★ CURRENT SHORTLIST</span>' : ''}<button class="copy-link" title="Copy a link to this card">Copy link</button></div>
    <h2>${esc(c.title)}</h2>
    <div class="gap-result">${esc(d.result)}</div>
    <div class="gap-meta"><span>${esc((d.contribution || '').replaceAll('_', ' '))}</span><span>VALUE ${c.value}</span><span>${c.impact} PAPERS REACHED</span>${(c.kinds || []).map(k => `<span>${esc(k.replaceAll('_', ' '))}</span>`).join('')}</div>
    <h3>Paper anchors</h3>
    ${(d.anchors || []).map(a => `<div class="anchor-row"><div><b>${esc(paperTitle(a.paper))}</b><span class="mono">${esc(a.paper)} · ${esc(a.ref)}</span></div><a href="#graph/${encodeURIComponent(anchorNode(a))}">Locate in graph ↗</a></div>`).join('') || '<p>No anchors supplied.</p>'}
    <h3>Research setup</h3>
    <dl class="setup"><dt>Estimand</dt><dd>${esc(d.setup?.estimand || '—')}</dd><dt>Assumptions</dt><dd>${list(d.setup?.assumptions)}</dd><dt>Relaxes</dt><dd>${list(d.setup?.relaxes)}</dd><dt>Transfers</dt><dd>${list(d.setup?.transfers)}</dd></dl>
    <h3>Proof route</h3>
    <ul>${(d.proof_route || []).map(x => `<li>${esc(x.technique)} <span class="muted">— ${esc(x.ref)}</span></li>`).join('') || '<li>Not specified</li>'}</ul>
    <h3>Verification plan</h3>
    <p><b>Mode:</b> ${esc(d.verification?.mode || '—')} · <b>New data required:</b> ${d.verification?.needs_new_data ? 'Yes' : 'No'}</p>
    ${d.verification?.also ? `<p>${esc(d.verification.also)}</p>` : ''}
    <h3>Novelty assessment</h3>
    <p><b>Status:</b> ${esc(d.novelty?.status || 'unchecked')} ${d.novelty?.checked ? '· checked ' + esc(d.novelty.checked) : ''}</p>
    ${d.novelty?.gap ? `<p>${esc(d.novelty.gap)}</p>` : ''}
    ${d.novelty?.refs?.length ? `<ul>${d.novelty.refs.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
    <h3>Progress</h3>
    <p>${esc(d.progress?.status || 'Progress not recorded')} · ${d.size?.open_lemmas ?? '—'} open lemma(s)</p>
    <h3>Closability checks</h3>
    <div class="check-grid">${Object.entries(c.checks).map(([k, v]) => `<div class="check-item ${v === true ? 'pass' : v === false ? 'fail' : 'pending'}"><b>${v === true ? '✓' : v === false ? '×' : '…'} ${esc(checkNames[k] || k)}</b>${esc(c.notes?.[k] || (v === true ? 'Passed' : v === false ? 'Failed' : 'Pending'))}</div>`).join('')}</div>`;
  $('#gap-detail .copy-link').onclick = ev => {
    const url = location.href;
    (navigator.clipboard?.writeText(url) || Promise.reject()).then(() => { ev.target.textContent = 'Copied ✓'; }, () => { ev.target.textContent = 'Copy failed'; });
  };
  if (window.matchMedia('(max-width:900px)').matches) $('#gap-detail').scrollIntoView({behavior: 'smooth', block: 'start'});
}
function anchorNode(a) {
  // Anchor refs are claim/limitation/question/assumption ids within a paper; fall back to the paper node.
  for (const t of ['question', 'limitation', 'claim', 'contribution']) { const id = `${t}:${a.paper}:${a.ref}`; if (nodeById.has(id)) return id; }
  return 'paper:' + a.paper;
}

/* ---------- papers ---------- */
function setupPapers() {
  const journals = [...new Set(papers.map(p => p.journal).filter(Boolean))].sort();
  $('#journal-filter').innerHTML = '<option value="all">All journals</option>' + journals.map(j => `<option>${esc(j)}</option>`).join('');
  $('#paper-search').oninput = debounce(renderPapers, 150);
  $('#journal-filter').onchange = renderPapers; $('#encoded-only').onchange = renderPapers; $('#paper-sort').onchange = renderPapers;
  papers.forEach(p => { p._text = [p.title, p.authors, p.journal, p.doi, p.tags, p.date].join(' ').toLowerCase(); });
  renderPapers();
}
function renderPapers() {
  const q = $('#paper-search').value.toLowerCase().trim(), j = $('#journal-filter').value, only = $('#encoded-only').checked, sort = $('#paper-sort').value;
  const rows = papers.filter(p => (j === 'all' || p.journal === j) && (!only || p.encoded) && (!q || p._text.includes(q)));
  if (sort === 'new') rows.sort((a, b) => (b.date || '').localeCompare(a.date || ''));
  else if (sort === 'old') rows.sort((a, b) => (a.date || '9').localeCompare(b.date || '9'));
  else if (sort === 'title') rows.sort((a, b) => (a.title || '').localeCompare(b.title || ''));
  $('#paper-results').textContent = `${rows.length} of ${papers.length} papers · ${rows.filter(p => p.encoded).length} encoded`;
  const href = p => p.encoded ? '#paper/' + p.paper_id : (p.doi ? '#paper/doi/' + p.doi : '');
  $('#paper-rows').innerHTML = rows.map(p => `<tr class="clickable" data-href="${esc(href(p))}">
      <td><div class="paper-title"><a href="${esc(href(p))}">${esc(p.title)}</a></div><div class="paper-sub">${esc(p.doi || 'DOI not listed')}</div></td>
      <td>${esc(p.journal || '—')}<div class="paper-sub">${esc(p.date || '')}</div></td>
      <td>${esc(p.authors || '—')}</td>
      <td>${p.encoded ? '<span class="status-tag">ENCODED</span>' : '<span class="status-tag no">CATALOGUE</span>'}</td>
      <td class="row-actions">${p.encoded ? `<a class="small-action" href="#graph/${encodeURIComponent('paper:' + p.paper_id)}">Graph</a>` : ''}</td></tr>`).join('');
  $$('#paper-rows tr.clickable').forEach(tr => tr.onclick = ev => { if (ev.target.closest('a') || !tr.dataset.href) return; location.hash = tr.dataset.href; });
  $('#paper-empty').hidden = rows.length > 0;
}

/* ---------- concepts ---------- */
function setupConcepts() {
  // Concept nodes link to contributions, claims, limitations and questions; each of those ids embeds its paper id.
  const ns = graph.nodes.filter(n => CONCEPT_TYPES.includes(n.type)).map(n => {
    const ps = new Set();
    (adjacency.get(n.id) || []).forEach(e => { const p = paperOf(e.source === n.id ? e.target : e.source); if (p) ps.add(p); });
    return {...n, reach: ps.size};
  });
  const maxReach = Math.max(1, ...ns.map(x => x.reach));
  $('#concept-count').textContent = ns.length;
  const types = [...new Set(ns.map(n => n.type))].sort();
  $('#concept-type').innerHTML = '<option value="all">All concept types</option>' + types.map(t => `<option value="${t}">${labels[t]}</option>`).join('');
  function render() {
    const q = $('#concept-search').value.toLowerCase().trim(), t = $('#concept-type').value, sort = $('#concept-sort').value;
    const arr = ns.filter(n => (t === 'all' || n.type === t) && (!q || n.label.toLowerCase().includes(q) || n.id.toLowerCase().includes(q)));
    arr.sort((a, b) => sort === 'alpha' ? a.label.localeCompare(b.label) : b.reach - a.reach || a.label.localeCompare(b.label));
    $('#concept-results').textContent = `${arr.length} of ${ns.length} concepts`;
    $('#concept-grid').innerHTML = arr.map(n => `<a class="concept-card" href="#graph/${encodeURIComponent(n.id)}">
        <div class="concept-top"><span class="concept-type"><i class="legend-dot" style="background:${colors[n.type]}"></i>${labels[n.type]}</span><span class="concept-status ${n.status === 'provisional' ? 'provisional' : ''}">${esc(n.status || 'active')}</span></div>
        <strong>${esc(n.label)}</strong><small>${n.reach} connected paper${n.reach === 1 ? '' : 's'} · ${esc(n.id)}</small>
        <div class="reach-bar"><i style="width:${(n.reach / maxReach * 100).toFixed(1)}%"></i></div></a>`).join('') || '<div class="empty-state">No concepts match.</div>';
  }
  $('#concept-search').oninput = debounce(render, 120); $('#concept-type').onchange = render; $('#concept-sort').onchange = render;
  render();
}

init();
