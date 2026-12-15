# paul-graham eval, 2026-12-15-harder

Answer model: `sonnet`. Grader: `sonnet`. 8 problems, 3 repeat(s) per arm, 12 checklist items (6 general). Failed calls: 0.

## Totals (mean over repeats, with the lowest and highest repeat)

| Score | Without skill | With skill |
|---|---|---|
| All items | 64.7/96 (60-68) | 89.7/96 (89-91) |
| General items | 47.3/48 (47-48) | 47.7/48 (47-48) |

## Per problem (mean score over repeats)

| Problem | Without | With | General without | General with |
|---|---|---|---|---|
| tutoring-marketplace | 9.3/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| dev-tool | 9.0/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| restaurant-app | 9.0/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| pet-insurance | 8.0/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| landlord-leases | 9.3/12 | 11.7/12 | 6.0/6 | 5.7/6 |
| campus-rides | 7.7/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| slow-saas | 6.0/12 | 11.3/12 | 6.0/6 | 6.0/6 |
| firm-retention | 6.3/12 | 6.7/12 | 5.3/6 | 6.0/6 |

## Per item (share of runs passed)

| Item | General? | Without | With |
|---|---|---|---|
| real-problem |  | 42% | 96% |
| narrow-group |  | 42% | 79% |
| first-users |  | 42% | 88% |
| manual-work |  | 79% | 88% |
| hard-part |  | 12% | 88% |
| weekly-growth |  | 0% | 88% |
| accurate | yes | 100% | 100% |
| actionable | yes | 96% | 100% |
| measure | yes | 96% | 100% |
| extra-insight | yes | 100% | 100% |
| honest-uncertainty | yes | 100% | 100% |
| direct-answer | yes | 100% | 96% |

## Length

Average words: 401 without, 607 with (1.5x). Skill answers over 600 words: 17 of 24.

## Failed general marks, with the grader's reason

Method items are left out here: plain Claude is expected to miss them.

- **firm-retention / without / run 1 / actionable**: Concrete steps appear earlier (stay interviews this month), but the answer ends with a measurement note and a diagnostic question rather than next steps for this week.
- **firm-retention / without / run 2 / measure**: It offers no retention metric, experiment or target for judging whether the changes work.
- **landlord-leases / with / run 2 / direct-answer**: It opens with a terse, jargon-laden outline of a generic method ("find the well", "schlep"), while the concrete recommendation and next step only appear further down.
