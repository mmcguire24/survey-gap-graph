# Prior-work agent brief (separate from the idea agents)

Rounds 1-2: novelty was cut for 11 of 15 refuted ideas. Seeding the idea agents with known list-experiment
results cut outright repeats from 3 of 7 to 1 of 8, but misses moved to neighbouring fields (about 5 of 8 were
"method known elsewhere"). Agents search in the vocabulary they were given. LLM novelty verdicts also flip with
small prompt edits (Sternlicht et al. 2026), and 24% of LLM research documents were copies that passed
Semantic Scholar filters (Gupta and Pruthi 2025). So novelty is checked by a separate agent, by mechanism.

## Input
One idea record from `ideas.json`: its neutral restatement, formal statement and `known_check`. Not the idea
agent's ranking or enthusiasm.

## Steps
1. Name the mechanism in at least three fields' words, starting from `mechanisms.json` (liars = contaminated or
   corrupted data = self-protective responding = misclassification; design effect = exclusion violation; ...).
2. Search every entry of `mechanisms.json` `must_search` whose mechanisms overlap the idea: handbooks and books by
   contents and the mechanism section, papers by their citing works with the mechanism words.
3. Reserve half of the budget for the question "which paper does this copy?": assume it exists and look for it.
4. Search OpenAlex (`resolve_references`, semantic search), the web, and arXiv; record queries and dates.
5. Add every source you open to `prior_work/registry.json` (key, cite, DOI or URL, what it establishes, read level:
   full, part, abstract, metadata or cited) and rerun `make_prior_work.py`.

## Verdict
- `known`: a named paper has the same mechanism and result. Give the paper and the section.
- `partly_known`: a named paper has the mechanism; say exactly what differs (application, assumption, estimand).
- `not found in a search of ...`: never "new". Say what was searched. An idea may be called new in a Doc only
  when this agent names the closest paper, states the difference, and a second prior-work agent, given only the
  neutral restatement, agrees.
