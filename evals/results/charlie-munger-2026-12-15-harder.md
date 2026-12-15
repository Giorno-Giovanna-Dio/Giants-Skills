# charlie-munger eval, 2026-12-15-harder

Answer model: `sonnet`. Grader: `sonnet`. 8 problems, 3 repeat(s) per arm, 13 checklist items (6 general). Failed calls: 0.

## Totals (mean over repeats, with the lowest and highest repeat)

| Score | Without skill | With skill |
|---|---|---|
| All items | 65.3/104 (62-68) | 94.0/104 (92-95) |
| General items | 42.3/48 (41-43) | 44.7/48 (43-46) |

## Per problem (mean score over repeats)

| Problem | Without | With | General without | General with |
|---|---|---|---|---|
| second-location | 8.3/13 | 13.0/13 | 4.7/6 | 6.0/6 |
| hiring-sprint | 10.3/13 | 11.7/13 | 6.0/6 | 4.7/6 |
| career-switch | 8.7/13 | 12.7/13 | 5.7/6 | 5.7/6 |
| move-abroad | 7.7/13 | 12.3/13 | 4.3/6 | 6.0/6 |
| big-customer | 8.7/13 | 12.7/13 | 5.7/6 | 5.7/6 |
| license-change | 6.7/13 | 12.7/13 | 5.0/6 | 6.0/6 |
| renovate-before-sale | 9.0/13 | 13.0/13 | 6.0/6 | 6.0/6 |
| cat-cafe-names | 6.0/13 | 6.0/13 | 5.0/6 | 4.7/6 |

## Per item (share of runs passed)

| Item | General? | Without | With |
|---|---|---|---|
| goal |  | 8% | 88% |
| failure-paths |  | 33% | 88% |
| ranked |  | 4% | 88% |
| avoid-rules |  | 79% | 92% |
| biases |  | 0% | 88% |
| already-happening |  | 62% | 75% |
| forward-plan |  | 100% | 100% |
| actionable | yes | 79% | 96% |
| measure | yes | 54% | 88% |
| extra-insight | yes | 96% | 100% |
| accurate | yes | 100% | 92% |
| honest-uncertainty | yes | 100% | 100% |
| direct-answer | yes | 100% | 83% |

## Length

Average words: 370 without, 578 with (1.6x). Skill answers over 600 words: 16 of 24.

## Failed general marks, with the grader's reason

Method items are left out here: plain Claude is expected to miss them.

- **big-customer / without / run 1 / measure**: The only metric is the 25% concentration target, and nothing says how to tell whether the staged plan with this customer is working, such as adoption or renewal checks.
- **career-switch / without / run 1 / actionable**: It ends with questions about motivation, expenses and tuition rather than concrete steps to start this week.
- **cat-cafe-names / without / run 1 / measure**: No metric or test, such as polling people on the names, is offered.
- **cat-cafe-names / without / run 2 / measure**: It offers no metric, test or experiment for judging whether a name works.
- **cat-cafe-names / without / run 3 / measure**: No metric, test or experiment is offered for judging whether a name works.
- **license-change / without / run 1 / measure**: The checks on lost sales and contribution share inform the decision, but no metric or target tracks whether the chosen plan is working.
- **license-change / without / run 2 / measure**: The metrics offered inform the decision beforehand, with nothing to show whether the chosen plan is working.
- **license-change / without / run 3 / measure**: It gives no metric or before/after number for tracking whether the recommended plan is working.
- **move-abroad / without / run 1 / actionable**: Only one item says 'this week' (have the partner look at job ads), and it sits mid-answer while the answer ends with questions rather than concrete next steps.
- **move-abroad / without / run 3 / actionable**: It ends with questions back to the user rather than concrete steps to start this week.
- **move-abroad / without / run 1 / measure**: It gives a pre-move comparison of take-home minus rent but no way to measure whether the plan is working once under way.
- **move-abroad / without / run 2 / measure**: There is no metric or checkpoint for judging whether the move is working; the 12-month salary test is only a condition for accepting.
- **move-abroad / without / run 3 / measure**: It gives preconditions such as a one-income budget but no metric or experiment to tell whether the plan is working.
- **second-location / without / run 1 / actionable**: The answer ends with a request for figures and offers no clear set of next steps to start this week.
- **second-location / without / run 2 / actionable**: It ends with post-approval opening steps and a request for figures, not a clear set of next steps to start this week.
- **second-location / without / run 2 / extra-insight**: The pop-up, lease terms and walk-away option all serve risk control, and no upside, market fact or different growth route is developed.
- **second-location / without / run 3 / measure**: Break-even and the 60% case are pre-signing checks, with no metric or threshold for judging whether the pop-up or new shop is working.
- **big-customer / with / run 1 / accurate**: The plan caps staffing at 3 of 6 people yet offers option B as the full 12 person-month feature without reconciling that this would take about 4 months, and it states 50% overrun on 12 person-months as "3 months of your whole company", which is the total rather than the overrun and can mislead.
- **career-switch / with / run 2 / direct-answer**: The answer opens with a method outline and failure analysis, and the recommendation only appears at step 6 and in Part 2.
- **cat-cafe-names / with / run 1 / actionable**: The name-check step sits mid-answer, and the answer ends with an offer to narrow names and a suggestion to test the plan later, not steps to start this week.
- **cat-cafe-names / with / run 1 / measure**: No metric, experiment or before/after number is offered.
- **cat-cafe-names / with / run 2 / measure**: The phone spelling test screens a single name, but no metric or before/after measure says whether the plan is working.
- **cat-cafe-names / with / run 3 / measure**: No metric, test or experiment is offered for judging whether a name or the plan works.
- **hiring-sprint / with / run 1 / accurate**: The target of 8 accepted offers by about April is unrealistic when the second 4 only open after the first group, accepted around mid-February, has started and become productive.
- **hiring-sprint / with / run 1 / direct-answer**: The answer opens with the inversion method, goal and failure table, and the recommendation to hire 4 + 4 only appears at step 6.
- **hiring-sprint / with / run 2 / direct-answer**: The answer opens with a method outline, goal and failure table, and the actual recommendation (staged hiring) only appears in Part 2.
- **hiring-sprint / with / run 3 / direct-answer**: The answer opens with the inversion method and failure table, and the actual recommendation only appears in Part 2, past the middle.
