// Survey Gap Graph — Research Atlas (static client).
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const REPO = 'https://github.com/mmcguire24/survey-gap-graph/blob/main/';
const colors = {paper:'#254e60',contribution:'#c28b4c',claim:'#7e9eaa',limitation:'#c4776d',question:'#4e9389',dataset:'#a6a18b',method:'#477b9a',assumption:'#b18c50',problem:'#bd716b',property:'#7e8bba',estimand:'#6c9d83',structure:'#8c78a9',regime:'#9b8c7c'};
const labels = {paper:'Paper',contribution:'Contribution',claim:'Claim',limitation:'Limitation',question:'Question',dataset:'Dataset',method:'Method',assumption:'Assumption',problem:'Error source',property:'Property',estimand:'Estimand',structure:'Structure',regime:'Regime'};
const CONCEPT_TYPES = ['method','assumption','problem','property','estimand','structure','regime'];
const VIEWS = ['overview','graph','gaps','papers','concepts'];

let graph, cards, papers, meta = {}, cy = null, cyFailed = false, selectedCard = null;
let nodeById, adjacency, paperById, updateGraphFilter = () => {};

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
  renderStats(); setupNav(); setupGaps(); setupPapers(); setupConcepts();
  route();
  window.addEventListener('hashchange', route);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && location.hash.startsWith('#graph/')) location.hash = '#graph'; });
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

/* ---------- routing ---------- */
function setupNav() {
  $$('.nav-btn').forEach(b => b.onclick = () => { location.hash = '#' + b.dataset.view; });
  $$('[data-go]').forEach(b => b.onclick = () => { location.hash = '#' + b.dataset.go; });
}
function show(view) {
  const changed = !$('#' + view).classList.contains('active');
  $$('.view').forEach(v => v.classList.toggle('active', v.id === view));
  $$('.nav-btn').forEach(b => { b.classList.toggle('active', b.dataset.view === view); b.setAttribute('aria-current', b.dataset.view === view ? 'page' : 'false'); });
  if (changed) window.scrollTo({top: 0});
}
function route() {
  const [view, ...rest] = location.hash.slice(1).split('/');
  const arg = decodeURIComponent(rest.join('/'));
  const v = VIEWS.includes(view) ? view : 'overview';
  show(v);
  if (v === 'graph') {
    if (!ensureGraph()) return;
    cy.resize();
    if (arg) focusNode(arg); else clearNode();
  } else if (v === 'gaps') {
    if (arg && arg !== selectedCard) showGap(arg);
    else if (!arg && selectedCard) { selectedCard = null; renderGapList(); emptyGap(); }
  }
}

/* ---------- graph explorer ---------- */
function ensureGraph() {
  if (cy) return true;
  if (cyFailed) return false;
  if (typeof cytoscape !== 'function') {
    cyFailed = true;
    $('#cy').innerHTML = '<div class="empty-detail"><strong>The graph library could not be loaded.</strong><p>The other views still work.</p></div>';
    $('#graph-visible-count').textContent = 'Unavailable';
    return false;
  }
  const types = [...new Set(graph.nodes.map(n => n.type))].sort();
  $('#type-filter').innerHTML = '<option value="all">All node types</option>' + types.map(t => `<option value="${t}">${labels[t] || t}</option>`).join('');
  const rels = [...new Set(graph.edges.map(e => e.relation))].sort();
  $('#relation-filter').innerHTML = '<option value="all">All relationships</option>' + rels.map(r => `<option>${esc(r)}</option>`).join('');
  $('#legend').innerHTML = types.map(t => `<button class="legend-item" data-type="${t}"><i class="legend-dot" style="background:${colors[t] || '#999'}"></i>${labels[t] || t}<span>${graph.nodes.filter(n => n.type === t).length}</span></button>`).join('');
  $$('#legend [data-type]').forEach(b => b.onclick = () => { const sel = $('#type-filter'); sel.value = sel.value === b.dataset.type ? 'all' : b.dataset.type; update(true); });

  $('#graph-visible-count').textContent = 'Laying out network…';
  cy = cytoscape({
    container: $('#cy'), elements: [], wheelSensitivity: .22, minZoom: .05, maxZoom: 4,
    hideEdgesOnViewport: true, textureOnViewport: false, pixelRatio: 'auto',
    style: [
      {selector: 'node', style: {'background-color': 'data(color)', 'label': 'data(short)', 'font-family': 'DM Sans', 'font-size': 9, 'color': '#29414b', 'text-wrap': 'ellipsis', 'text-max-width': 110, 'min-zoomed-font-size': 7, 'width': 'mapData(degree,1,60,8,30)', 'height': 'mapData(degree,1,60,8,30)', 'border-width': 1, 'border-color': '#fff', 'text-valign': 'bottom', 'text-margin-y': 4, 'text-background-color': '#fbfcfb', 'text-background-opacity': .75, 'text-background-padding': 1}},
      {selector: 'node[type="paper"]', style: {'shape': 'round-rectangle'}},
      {selector: 'edge', style: {'width': .6, 'line-color': '#c9d5d7', 'curve-style': 'haystack', 'opacity': .45}},
      {selector: '.faded', style: {'opacity': .08, 'text-opacity': 0}},
      {selector: '.highlight', style: {'border-width': 3, 'border-color': '#163b4b', 'opacity': 1, 'z-index': 10, 'min-zoomed-font-size': 0, 'font-weight': 700}},
      {selector: '.neighbor', style: {'min-zoomed-font-size': 0, 'z-index': 9}},
      {selector: '.edge-highlight', style: {'line-color': '#397d77', 'width': 1.6, 'opacity': .9}},
      {selector: '.match', style: {'border-width': 3, 'border-color': '#bd8b43'}},
    ],
  });
  const degree = id => (adjacency.get(id) || []).length || 1;
  cy.add([
    ...graph.nodes.map(n => ({data: {id: n.id, label: n.label, short: n.label.length > 48 ? n.label.slice(0, 46) + '…' : n.label, type: n.type, color: colors[n.type] || '#888', degree: degree(n.id)}})),
    ...graph.edges.map((e, i) => ({data: {id: 'e' + i, source: e.source, target: e.target, relation: e.relation}})),
  ]);
  cy.layout({name: 'cose', animate: false, fit: true, padding: 35, nodeRepulsion: 9000, idealEdgeLength: 60, edgeElasticity: 80, gravity: .3, numIter: 600, randomize: true}).run();
  cy.on('tap', 'node', ev => { location.hash = '#graph/' + encodeURIComponent(ev.target.id()); });
  cy.on('tap', ev => { if (ev.target === cy) location.hash = '#graph'; });
  cy.on('mouseover', 'node', ev => { $('#cy').title = ev.target.data('label'); });
  cy.on('mouseout', 'node', () => { $('#cy').title = ''; });

  function update(refit) {
    const type = $('#type-filter').value, rel = $('#relation-filter').value, q = $('#graph-search').value.toLowerCase().trim();
    let visible = new Set(graph.nodes.filter(n => type === 'all' || n.type === type).map(n => n.id));
    const matches = q ? new Set(graph.nodes.filter(n => visible.has(n.id) && (n.label.toLowerCase().includes(q) || n.id.toLowerCase().includes(q))).map(n => n.id)) : null;
    if (matches) {
      // keep matches plus their direct neighbours so a search shows context, not isolated dots
      const ctx = new Set(matches);
      matches.forEach(id => (adjacency.get(id) || []).forEach(e => { ctx.add(e.source); ctx.add(e.target); }));
      visible = type === 'all' ? ctx : new Set([...ctx].filter(id => visible.has(id)));
    }
    let edges = graph.edges.filter(e => visible.has(e.source) && visible.has(e.target) && (rel === 'all' || e.relation === rel));
    if (rel !== 'all') { const inc = new Set(); edges.forEach(e => { inc.add(e.source); inc.add(e.target); }); visible = inc; }
    const edgeIds = new Set(); edges.forEach(e => edgeIds.add(e.source + '\u0000' + e.target + '\u0000' + e.relation));
    cy.batch(() => {
      cy.elements().removeClass('match');
      cy.nodes().forEach(n => { n.style('display', visible.has(n.id()) ? 'element' : 'none'); if (matches?.has(n.id())) n.addClass('match'); });
      cy.edges().forEach(e => e.style('display', edgeIds.has(e.data('source') + '\u0000' + e.data('target') + '\u0000' + e.data('relation')) ? 'element' : 'none'));
    });
    $$('#legend [data-type]').forEach(b => b.classList.toggle('off', type !== 'all' && b.dataset.type !== type));
    $('#graph-visible-count').textContent = `${visible.size.toLocaleString()} nodes · ${edges.length.toLocaleString()} edges` + (matches ? ` · ${matches.size} match${matches.size === 1 ? '' : 'es'}` : '');
    if (refit) { const vis = cy.nodes(':visible'); if (vis.length) cy.animate({fit: {eles: vis, padding: 40}, duration: 300}); }
  }
  updateGraphFilter = update;
  ['#type-filter', '#relation-filter'].forEach(s => $(s).onchange = () => update(true));
  $('#graph-search').oninput = debounce(() => update(true), 220);
  $('#reset-graph').onclick = () => { resetFilters(); location.hash = '#graph'; cy.fit(undefined, 35); };
  update(false);
  return true;
}
function resetFilters() {
  $('#type-filter').value = 'all'; $('#relation-filter').value = 'all'; $('#graph-search').value = '';
  updateGraphFilter(false);
}
function focusNode(id) {
  let n = cy.getElementById(id);
  if (!n.length) { clearNode(); return; }
  if (n.style('display') === 'none') { resetFilters(); n = cy.getElementById(id); }
  cy.animate({center: {eles: n}, zoom: Math.max(cy.zoom(), 1.3), duration: 400});
  selectNode(n);
}
function emptyNodeDetail() {
  return '<div class="empty-detail"><div class="empty-glyph">◉</div><strong>Select a node</strong><p>Node details and connected records will appear here.</p></div>';
}
function clearNode() {
  if (cy) cy.elements().removeClass('faded highlight neighbor edge-highlight');
  $('#node-detail').innerHTML = emptyNodeDetail();
}
function selectNode(n) {
  cy.batch(() => {
    cy.elements().removeClass('highlight neighbor edge-highlight').addClass('faded');
    const hood = n.closedNeighborhood();
    hood.removeClass('faded'); hood.nodes().addClass('neighbor'); n.addClass('highlight'); hood.edges().addClass('edge-highlight');
  });
  const d = nodeById.get(n.id()) || {}, id = d.id;
  const groups = {};
  (adjacency.get(id) || []).forEach(e => {
    const other = nodeById.get(e.source === id ? e.target : e.source);
    if (other) (groups[e.relation] ??= []).push(other);
  });
  const total = Object.values(groups).reduce((a, g) => a + g.length, 0);
  const pid = paperOf(id), paper = pid ? paperById.get(pid) : null;
  const links = [];
  if (d.reading_record) links.push(`<a href="${esc(recordUrl(d.reading_record))}" target="_blank" rel="noopener">Reading record ↗</a>`);
  if (d.type === 'paper' && paper?.doi) links.push(`<a href="${esc(doiUrl(paper.doi))}" target="_blank" rel="noopener">DOI ${esc(paper.doi)} ↗</a>`);
  const relatedCards = pid ? cards.filter(c => (c.card.anchors || []).some(a => a.paper === pid && (d.type === 'paper' || id.endsWith(':' + a.ref)))) : [];
  $('#node-detail').innerHTML = `
    <div class="detail-type"><i class="legend-dot" style="background:${colors[d.type] || '#999'}"></i>${esc(labels[d.type] || d.type)}</div>
    <div class="detail-title">${esc(d.label)}</div>
    <div class="detail-copy mono">${esc(id)}</div>
    ${pid && d.type !== 'paper' ? `<div class="detail-section"><h4>FROM PAPER</h4><button class="linkish" data-node="paper:${esc(pid)}">${esc(paperTitle(pid))}</button></div>` : ''}
    ${d.type === 'paper' && paper ? `<div class="detail-section"><h4>PUBLICATION</h4><p class="detail-copy">${esc(paper.title)}<br>${esc(paper.authors || '')}<br>${esc(paper.journal || '')} · ${esc(paper.date || '')}</p></div>` : ''}
    ${links.length ? `<div class="detail-section detail-links">${links.join('')}</div>` : ''}
    ${d.status && !d.evidence ? `<div class="detail-section"><h4>VOCABULARY STATUS</h4><p class="detail-copy">${esc(d.status)}</p></div>` : ''}
    ${d.evidence ? `<div class="detail-section"><h4>EVIDENCE / CLAIM STATUS</h4><p class="detail-copy">${esc(d.evidence)} · ${esc(d.status || '')}</p></div>` : ''}
    ${relatedCards.length ? `<div class="detail-section"><h4>GAP CARDS ANCHORED HERE · ${relatedCards.length}</h4><div class="link-list">${relatedCards.map(c => `<a class="linkish" href="#gaps/${esc(c.id)}"><b>${esc(c.id)}</b> ${esc(c.title)}</a>`).join('')}</div></div>` : ''}
    <div class="detail-section"><h4>CONNECTED RECORDS · ${total}</h4><div class="link-list">${Object.entries(groups).sort((a, b) => b[1].length - a[1].length).map(([r, arr]) =>
      `<details class="rel-group" ${arr.length <= 12 ? 'open' : ''}><summary>${esc(r)} <span>${arr.length}</span></summary>${arr.map(x => `<button class="linkish" data-node="${esc(x.id)}"><i class="legend-dot" style="background:${colors[x.type] || '#999'}"></i>${esc(x.label)}</button>`).join('')}</details>`).join('')}</div></div>`;
  $$('#node-detail [data-node]').forEach(b => b.onclick = () => { location.hash = '#graph/' + encodeURIComponent(b.dataset.node); });
  $('#node-detail').scrollTop = 0;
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
  $('#paper-rows').innerHTML = rows.map(p => `<tr>
      <td><div class="paper-title">${p.doi ? `<a href="${esc(doiUrl(p.doi))}" target="_blank" rel="noopener">${esc(p.title)}</a>` : esc(p.title)}</div><div class="paper-sub">${esc(p.doi || 'DOI not listed')}</div></td>
      <td>${esc(p.journal || '—')}<div class="paper-sub">${esc(p.date || '')}</div></td>
      <td>${esc(p.authors || '—')}</td>
      <td>${p.encoded ? '<span class="status-tag">ENCODED</span>' : '<span class="status-tag no">CATALOGUE</span>'}</td>
      <td class="row-actions">${p.encoded ? `<a class="small-action" href="#graph/${encodeURIComponent('paper:' + p.paper_id)}">Graph</a>${p.reading_record ? `<a class="small-action" href="${esc(recordUrl(p.reading_record))}" target="_blank" rel="noopener">Record ↗</a>` : ''}` : ''}</td></tr>`).join('');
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
