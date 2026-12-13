# Statements (claims graph)

One JSON file per statement, grouped by set: `statements/<set>/<id>.json`. Schema and status rules are in the
docstring of `kg/statements.py`, which reads this folder after `build.py` and `gapcards.py`. Ids are unique across
sets. Link a statement to the cards it answers (`links.cards`), the vocabulary terms of its setup (`links.setup`),
and the encoding items it rests on (`links.anchors`). The folder is empty on purpose until the first set is added;
the tests in `kg/tests/` use synthetic statements.
