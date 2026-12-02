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

The page must be served over HTTP; browsers generally block `fetch()` when `index.html` is opened directly from disk. The graph view uses Cytoscape.js from its public CDN, so an internet connection is needed to load that library.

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

## Data note

Graph-generated leads are heuristic signals. A lead is not itself a proven research gap. The interface displays the repository's existing scoring and checks without treating them as independent validation of the underlying research claims.
