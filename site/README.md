# Survey Gap Graph — Research Atlas

A static, client-side browser interface for the repository's current generated concept graph, research-gap cards, paper catalogue, and controlled vocabulary.

## Run locally

From the repository root:

```bash
python kg/build.py
python kg/gapcards.py
python site/export.py
cd site
python -m http.server 8000
```

Open <http://localhost:8000>.

The page must be served over HTTP; browsers generally block `fetch()` when `index.html` is opened directly from disk. Cytoscape.js 3.30.4 (MIT) is vendored in `site/vendor/`, so the graph works without a CDN.

## Deploy with GitHub Pages

1. Commit the `site/` directory, its generated `site/data/` files, and `.github/workflows/pages.yml`.
2. In the GitHub repository, open **Settings → Pages** and set the build source to **GitHub Actions**.
3. Push to `main` (or manually run the `Deploy research atlas to GitHub Pages` workflow).
4. GitHub Actions will publish the contents of `site/`; the deployment URL appears in the workflow run and Pages settings.

## Refresh after repository changes

Run the three commands above in order. The existing Python graph and gap-card scripts remain the source of truth; `site/export.py` only exports their generated outputs and the paper catalogue. Commit the refreshed `site/data/` files when publishing an updated snapshot.

## What's included

- **Overview:** current build counts and entry points.
- **Graph explorer:** interactive network of papers, contributions, claims, limitations, questions, datasets, and vocabulary nodes; filters by node type and relation; select a node to inspect neighboring records.
- **Gap cards:** ranked cards with tier, shortlist flag, anchors, proposed result, setup, proof route, verification plan, novelty assessment, and closability checks.
- **Papers:** searchable CSV catalogue, with a separate marker for records encoded in the graph.
- **Concept index:** searchable vocabulary terms ordered by distinct-paper reach.

## Graph and paper pages

- The graph opens on a **map** (papers plus the concepts they share). Its positions are precomputed by `site/export.py` into `site/data/graph_map.json`, so it paints immediately. Selecting a node and choosing *Open neighbourhood* builds a small ring layout around it (`#graph/<node id>`); search covers all 1,323 nodes.
- Each paper has a detail page (`#paper/<paper_id>`) built from `site/data/papers/<paper_id>.json`: the reading-record sections, the structured encoding with links into the graph, and anchored gap cards. Catalogue papers that have not been ingested show their metadata only.

## Links and sharing

Every view has its own URL: `#gaps/GC17` opens a card, `#graph/paper:<paper_id>` (or any node id) focuses a node, and the browser back button works between them. Reading records and DOIs link out to GitHub and doi.org.

`site/data/meta.json` carries the snapshot date and lead coverage, so the overview figures are no longer hard-coded.

## Data note

Graph-generated leads are heuristic signals. A lead is not itself a proven research gap. The interface displays the repository's existing scoring and checks without treating them as independent validation of the underlying research claims.

## Design

The visual design follows [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0) and the Operate and craft-floor references of [impeccable](https://github.com/pbakaus/impeccable) by Paul Bakaus (Apache-2.0). Fonts: Inter (interface), Newsreader (headlines), IBM Plex Mono (IDs and figures). Icons are inline lucide paths (ISC).
