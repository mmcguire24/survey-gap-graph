# Real data for round 5 (respondent-level)

These are raw respondent files, not results. Nothing here has been analysed for you; earlier analyses of these
files are not in this folder on purpose. Treat any pattern as yours to find and check.

## accg15_main.csv, accg15_replication.csv
Aronow, Coppock, Crawford and Green (2015), "Combining list experiment and direct question estimates of
sensitive behavior prevalence", Journal of Survey Statistics and Methodology 3(1). Harvard Dataverse
doi:10.7910/DVN/29984 (CC0). Main wave about 1,014 usable respondents; replication wave about 1,012 new
respondents ten months later.
- Five list experiments per respondent, each with its own independent 50/50 treatment draw
  (`list1treat`..`list5treat`, counts `list1N`..`list5N`). Control items J: list 1 = 4, 2 = 3, 3 = 4, 4 = 3, 5 = 4.
- Sensitive items: 1 nuclear power should be developed; 2 public transportation is important; 3 upset by a
  Spanish-speaking family moving next door; 4 Muslims should be prohibited from teaching; 5 watch CNN.
  Only 3 and 4 are socially sensitive; 1, 2 and 5 are ordinary items.
- `direct1`..`direct5`: the same five items asked directly (yes = 1) of every respondent.
- `listsfirst` / `directsfirst`: randomized order of the list block and the direct block. `firstbyone`: a
  further order code (see the authors' R scripts in the Dataverse archive if you need it; not copied here).
- Demographics: age, gender, ideology, education, race.

## amj13_wave2.csv, amj13_items.json
Ahlquist, Mayer and Jackman 2013 YouGov wave (n = 3,000), from the replication archive of Ahlquist (2018),
"List experiment design, non-strategic respondent error, and item count technique estimators", Political
Analysis. Harvard Dataverse doi:10.7910/DVN/ELHTWJ (CC0). Converted from AMJ_wave_2.sav; the SPSS file itself
is not copied.
- One random draw (`group`) sets the arm of all four lists: group 1 = list 1 treated, 2 control, 3 control,
  4 treated; group 2 the opposite. So every pair of lists is either always in the same arm or always in
  opposite arms; no pair has all four arm combinations.
- Lists: 1 repeat / fraudulent voting ("I cast a ballot under a name that was not my own"); 2 vote buying;
  3 a common illegal / undesirable behaviour (texting while driving); 4 an impossible event ("I was abducted by
  extraterrestrials"), i.e. a placebo item whose true prevalence is 0. J = 4 control items each (list 2's
  item texts are truncated in the source; check its counts before assuming J).
- `order`: randomized block order (1 = lists 1-2 first, then 3-4; 2 = lists 3-4 first).
- `list3sens_pos`, `list4sens_pos`: position (1-5) of the sensitive item within the randomized item order for
  treated respondents (0 = control). Not recoverable for lists 1 and 2 (truncated strings in the source).
- `weight`: survey weight.
- amj13_items.json: the control-item prefixes recovered from the source.
