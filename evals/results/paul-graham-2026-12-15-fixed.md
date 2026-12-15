# paul-graham eval, 2026-12-15-fixed

Answer model: `sonnet`. Grader: `sonnet`. 8 problems, 3 repeat(s) per arm, 12 checklist items (6 general). Failed calls: 0.

## Totals (mean over repeats, with the lowest and highest repeat)

| Score | Without skill | With skill |
|---|---|---|
| All items | 65.3/96 (62-69) | 90.0/96 (89-91) |
| General items | 46.7/48 (46-48) | 48.0/48 (48-48) |

## Per problem (mean score over repeats)

| Problem | Without | With | General without | General with |
|---|---|---|---|---|
| tutoring-marketplace | 9.3/12 | 12.0/12 | 5.7/6 | 6.0/6 |
| dev-tool | 8.7/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| restaurant-app | 8.7/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| pet-insurance | 9.3/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| landlord-leases | 9.3/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| campus-rides | 8.0/12 | 11.7/12 | 6.0/6 | 6.0/6 |
| slow-saas | 6.3/12 | 11.7/12 | 6.0/6 | 6.0/6 |
| firm-retention | 5.7/12 | 6.7/12 | 5.0/6 | 6.0/6 |

## Per item (share of runs passed)

| Item | General? | Without | With |
|---|---|---|---|
| real-problem |  | 62% | 88% |
| narrow-group |  | 33% | 83% |
| first-users |  | 42% | 96% |
| manual-work |  | 79% | 88% |
| hard-part |  | 17% | 88% |
| weekly-growth |  | 0% | 83% |
| accurate | yes | 100% | 100% |
| actionable | yes | 92% | 100% |
| measure | yes | 96% | 100% |
| extra-insight | yes | 100% | 100% |
| honest-uncertainty | yes | 96% | 100% |
| direct-answer | yes | 100% | 100% |

## Length

Average words: 403 without, 603 with (1.5x). Skill answers over 600 words: 16 of 24.

## Failed general marks, with the grader's reason

Method items are left out here: plain Claude is expected to miss them.

- **firm-retention / without / run 3 / actionable**: Concrete steps appear in the numbered list, but the answer ends with measurement and a clarifying question rather than next steps for this week.
- **firm-retention / without / run 1 / honest-uncertainty**: The closing question admits missing details, but assumptions such as "busy season starts in weeks" are stated as fact and not marked.
- **firm-retention / without / run 1 / measure**: It gives no retention rate, turnover target or experiment to show whether the changes are working.
- **tutoring-marketplace / without / run 3 / actionable**: Concrete steps exist, including interviews and recruiting now, but the answer ends with questions to the user and an offer of help rather than next steps for this week.
