# Journal harvest scripts

Scripts that list papers for the journals in the "Sources to Check" doc and merge them into the
AAPOR Paper Database (`papers.csv` in that artifact). They do not touch `data/queue.json`.

1. `python harvest/harvest.py <raw_dir> [journal ...]` pulls journal articles from the Crossref API by ISSN
   (default window 2025-01-01 to 2026-12-31; edit the `filter` line for other years) and writes one JSON file
   per journal to `<raw_dir>`. With no journal names it harvests all 24 journals in `JOURNALS`.
2. `python harvest/merge.py <existing.csv> <raw_dir> <out.csv> <report.json>` adds records not already in the
   CSV. It matches on DOI, then on normalised title within the same journal, and backfills DOIs into matched
   rows that lack one. Front matter, corrections and book reviews are kept but marked `include = No`.
   New rows get `list = "Crossref 2025-2026"` and `pdf_status = "Not yet checked"`.

Survey Research Methods and Survey Methodology (Statistics Canada) are not in Crossref. The 2025-2026 run
used OpenAlex (`api.openalex.org`, source `S2765010865`) to cross-check Survey Research Methods; OpenAlex has no
2025-2026 Survey Methodology records, and the Statistics Canada site refuses automated fetches.
