# Claims from the list-experiment ideas (2026-12-13)

Not pushed: attaching the repo with push access was refused in this session, so the work is here instead.

- patches/: two commits on top of claude/charming-allen-jalwul at 3f20ee3.
  0001 adds the bounds engine (bounds/), 0002 adds 177 statements (kg/statements/list_ideas/),
  fields/list_experiments/statements_check.py and 33 check scripts (fields/list_experiments/checks/claims/).
- list-claims.bundle: the same two commits as a git bundle (branch claude/list-claims).
  To push from a clone: git fetch <path>/list-claims.bundle claude/list-claims:claude/list-claims
  then git push origin claude/list-claims. Or: git checkout -b claude/list-claims origin/claude/charming-allen-jalwul
  and git am patches/*.patch.
- holdout/: 40 statements about the joint sharp set (no liars and no design effect relaxed together),
  kept out of the repo by the field's blind-test rule.
- reports/findings.md: what held up, what didn't, and the graph fixes.

Checks run on 2026-12-13: statements_check.py 177 statements, 0 errors, 9 warnings (computed claims with no
re-run attached); bounds/check_statements.py 30 engine checks, 0 failed; bounds tests 12 pass; all 33 scripts run.
