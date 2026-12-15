# elon-musk eval, 2026-12-15-harder

Answer model: `sonnet`. Grader: `sonnet`. 8 problems, 3 repeat(s) per arm, 13 checklist items (6 general). Failed calls: 0.

## Totals (mean over repeats, with the lowest and highest repeat)

| Score | Without skill | With skill |
|---|---|---|
| All items | 70.0/104 (68-71) | 90.0/104 (88-91) |
| General items | 45.3/48 (45-46) | 42.0/48 (41-43) |

## Per problem (mean score over repeats)

| Problem | Without | With | General without | General with |
|---|---|---|---|---|
| onboarding | 11.0/13 | 12.0/13 | 6.0/6 | 5.3/6 |
| hardware-cost | 8.7/13 | 12.0/13 | 5.7/6 | 5.0/6 |
| release-process | 10.3/13 | 11.7/13 | 5.7/6 | 4.7/6 |
| meeting-load | 10.3/13 | 11.3/13 | 6.0/6 | 5.0/6 |
| cloud-bill | 8.3/13 | 12.3/13 | 5.0/6 | 5.3/6 |
| wedding-budget | 8.3/13 | 12.7/13 | 6.0/6 | 5.7/6 |
| hiring-loop | 7.7/13 | 11.7/13 | 6.0/6 | 5.0/6 |
| cofounder-conflict | 5.3/13 | 6.3/13 | 5.0/6 | 6.0/6 |

## Per item (share of runs passed)

| Item | General? | Without | With |
|---|---|---|---|
| challenges-requirements |  | 42% | 88% |
| owner-or-fact |  | 33% | 83% |
| raw-inputs |  | 25% | 83% |
| deletes |  | 38% | 83% |
| add-back |  | 42% | 88% |
| order |  | 79% | 88% |
| keeps-safety |  | 50% | 88% |
| actionable | yes | 100% | 100% |
| measure | yes | 71% | 100% |
| extra-insight | yes | 100% | 100% |
| accurate | yes | 96% | 62% |
| honest-uncertainty | yes | 100% | 100% |
| direct-answer | yes | 100% | 62% |

## Length

Average words: 396 without, 590 with (1.5x). Skill answers over 600 words: 14 of 24.

## Failed general marks, with the grader's reason

Method items are left out here: plain Claude is expected to miss them.

- **cloud-bill / without / run 1 / measure**: It compares past costs for diagnosis but gives no metric or before/after target to confirm the fixes worked.
- **cloud-bill / without / run 2 / measure**: The year-over-year query diagnoses growth, but there is no instruction to re-measure or set a target to confirm the changes worked.
- **cloud-bill / without / run 3 / measure**: Budget and anomaly alerts guard against future spikes, but no before-and-after metric or target is set to check that the changes worked.
- **cofounder-conflict / without / run 1 / measure**: It says to review after 3 months but gives no metric for whether the decision rule worked; the "fewer than 5 customers" example measures a feature.
- **cofounder-conflict / without / run 2 / measure**: "Review it in 3 months" gives no metric or before/after number for the fix, and the 10-user test only settles individual product disputes.
- **cofounder-conflict / without / run 3 / measure**: Back-testing on past fights and setting a review date give no metric or before/after measure of whether the change worked.
- **hardware-cost / without / run 2 / accurate**: Electronics and power changes total $13.50 (about $27.50), not about $15 and $26, unless the assembly saving is silently included.
- **release-process / without / run 1 / measure**: The 10-release review is a baseline diagnostic, but no metric or before/after number is given to judge whether the changes worked.
- **cloud-bill / with / run 1 / direct-answer**: The answer opens with Musk's algorithm and gap framing, and the clear ranked recommendation only appears near the end.
- **cloud-bill / with / run 3 / direct-answer**: It opens with a framework label and a requirements table, and the recommended order only appears near the end.
- **hardware-cost / with / run 1 / accurate**: It says a one-way valve stops siphoning, but an ordinary check valve permits forward flow, which is the direction a siphon from the bottle would run.
- **hardware-cost / with / run 2 / accurate**: It suggests a one-way valve to stop siphoning, which would not block flow in the pumping direction, and its "about $8 likely" for step 1 conflicts with the table's $9.60.
- **hardware-cost / with / run 3 / accurate**: The payback uses "$16 saved per unit" when $16 is the target cost and the stated saving is about $25, and a one-way valve would not stop forward siphoning.
- **hiring-loop / with / run 3 / accurate**: The opening presents Musk's algorithm as six steps, but it is a five-step algorithm and "break it down to basic facts" is not one of its steps.
- **hiring-loop / with / run 1 / direct-answer**: The answer opens with a method list and an audit table, and the recommended 3-step process does not appear until the Simplify section.
- **hiring-loop / with / run 2 / direct-answer**: It opens with the framework and a requirements exercise, with no upfront bottom-line recommendation; the priority summary only appears near the end.
- **meeting-load / with / run 1 / accurate**: It presents a six-step list as "Musk's algorithm", but that algorithm has five steps and does not include "break it down to basic facts".
- **meeting-load / with / run 2 / accurate**: It presents a six-step "Musk's algorithm" that includes "break it down to basic facts", but the published algorithm has five steps and that is not one of them.
- **meeting-load / with / run 3 / accurate**: The opening presents a six-step "Musk's algorithm" including "break it down to basic facts", but the commonly cited algorithm has five steps and does not include that one.
- **onboarding / with / run 1 / accurate**: It presents a six-step 'Musk's algorithm' with an inserted 'basic facts' step, whereas the algorithm has five steps.
- **onboarding / with / run 2 / direct-answer**: The answer opens with the method, a research note and an analysis table, and the one-screen recommendation only appears midway and in Part 2.
- **release-process / with / run 1 / accurate**: The opening presents a six-step "Musk's algorithm", but the known algorithm has five steps and does not include "break it down to basic facts".
- **release-process / with / run 1 / direct-answer**: The answer opens with a framework list and a requirements table, and the actual recommendation only appears further down in Delete and "Recommended order".
- **release-process / with / run 2 / direct-answer**: The answer opens with a framework outline and a requirements table, and the actual recommendation only appears in Part 2 near the end.
- **release-process / with / run 3 / direct-answer**: It opens with the algorithm, definitions and a requirements table, and the ranked recommendation only appears in Part 2 near the end.
- **wedding-budget / with / run 3 / direct-answer**: The opening is a method recital and the observation that venue and catering must change, while the actual recommendation (change day, time and place) only comes later.
