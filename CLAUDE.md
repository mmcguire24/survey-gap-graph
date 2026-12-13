# Instructions for agents working in this repo

Before any work, read `HANDOFF.md` (two-agent rules: claiming papers, who writes which files, sync routine) and `PROCESS.md` (the ingestion procedure).

- Always `git pull --rebase` first, then rebuild: `python kg/build.py && python kg/gapcards.py && python kg/statements.py && python kg/groups.py`. In a fresh container run `pip install -r requirements.txt` once.
- Claim papers in `data/queue.json` and push the claim before reading.
- Write only your own files (see the table in `HANDOFF.md`). Never commit generated files, except `site/data/` from `python site/export.py`, which Agent A refreshes at the end of each batch.
- All research must be provable mathematically, computationally or theoretically. No new surveys.
