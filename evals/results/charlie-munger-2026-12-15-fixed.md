# charlie-munger eval, 2026-12-15-fixed

Answer model: `sonnet`. Grader: `sonnet`. 8 problems, 3 repeat(s) per arm, 13 checklist items (6 general). Failed calls: 0.

## Totals (mean over repeats, with the lowest and highest repeat)

| Score | Without skill | With skill |
|---|---|---|
| All items | 64.7/104 (62-67) | 95.0/104 (94-96) |
| General items | 41.0/48 (38-44) | 46.0/48 (45-47) |

## Per problem (mean score over repeats)

| Problem | Without | With | General without | General with |
|---|---|---|---|---|
| second-location | 9.3/13 | 13.0/13 | 5.7/6 | 6.0/6 |
| hiring-sprint | 9.7/13 | 12.3/13 | 5.7/6 | 5.3/6 |
| career-switch | 8.3/13 | 13.0/13 | 4.7/6 | 6.0/6 |
| move-abroad | 9.0/13 | 13.0/13 | 4.7/6 | 6.0/6 |
| big-customer | 8.3/13 | 13.0/13 | 5.3/6 | 6.0/6 |
| license-change | 5.3/13 | 12.0/13 | 4.3/6 | 6.0/6 |
| renovate-before-sale | 8.7/13 | 13.0/13 | 5.7/6 | 6.0/6 |
| cat-cafe-names | 6.0/13 | 5.7/13 | 5.0/6 | 4.7/6 |

## Per item (share of runs passed)

| Item | General? | Without | With |
|---|---|---|---|
| goal |  | 4% | 88% |
| failure-paths |  | 42% | 88% |
| ranked |  | 12% | 88% |
| avoid-rules |  | 75% | 88% |
| biases |  | 0% | 88% |
| already-happening |  | 62% | 75% |
| forward-plan |  | 100% | 100% |
| actionable | yes | 62% | 96% |
| measure | yes | 54% | 88% |
| extra-insight | yes | 100% | 100% |
| accurate | yes | 96% | 92% |
| honest-uncertainty | yes | 100% | 100% |
| direct-answer | yes | 100% | 100% |

## Length

Average words: 368 without, 570 with (1.5x). Skill answers over 600 words: 17 of 24.

## Failed general marks, with the grader's reason

Method items are left out here: plain Claude is expected to miss them.

- **big-customer / without / run 2 / actionable**: The concrete "this week" steps come near the start, while the answer ends with a long-term target and an offer to narrow the plan.
- **big-customer / without / run 1 / measure**: It gives a runway calculation for the downside but no metric or checkpoint to judge whether the plan is working.
- **career-switch / without / run 1 / actionable**: The steps span months with nothing specific to start this week, and the answer ends on a question.
- **career-switch / without / run 2 / actionable**: It ends with a reflective question and a request for numbers, while the course-and-project steps sit mid-answer with no this-week starting action.
- **career-switch / without / run 3 / actionable**: It suggests studying 10 hours a week and building a tool, but it ends with questions and an offer of data rather than concrete steps to start this week.
- **career-switch / without / run 1 / measure**: "100+ hours and still like it" is a readiness gate, and no metric or checkpoint is given for tracking whether the recommended plan is working.
- **cat-cafe-names / without / run 1 / measure**: No metric or test, such as polling people on the names, is given to judge whether a name works.
- **cat-cafe-names / without / run 2 / measure**: No metric, experiment or before/after number is offered for judging whether a name or plan works.
- **cat-cafe-names / without / run 3 / measure**: No metric, test or experiment for judging whether a name works is offered.
- **hiring-sprint / without / run 1 / measure**: The funnel table estimates volumes but never says to track any metric or checkpoint to tell whether the plan is working.
- **license-change / without / run 2 / actionable**: It ends mainly with questions back to the user, a lawyer check on one item and an offer of a memo, not a set of next steps for this week.
- **license-change / without / run 3 / actionable**: It ends with questions and a memory caveat rather than concrete steps to start this week.
- **license-change / without / run 1 / measure**: The four checks inform the decision, but no metric or before/after number tracks whether the chosen plan is working.
- **license-change / without / run 2 / measure**: No metric, experiment or before/after number is given for judging whether the chosen path works.
- **license-change / without / run 3 / measure**: No metric, experiment or before/after number is given for checking whether the plan works.
- **move-abroad / without / run 1 / actionable**: It ends with follow-up questions rather than next steps, and the actions earlier in the answer are not framed as something to start now or this week.
- **move-abroad / without / run 2 / actionable**: The answer ends with clarifying questions rather than concrete next steps, and nothing is framed as something to start this week.
- **move-abroad / without / run 1 / measure**: Comparing monthly money left after tax and rent helps make the decision, but no metric or trial is given for judging whether the move is working.
- **move-abroad / without / run 2 / measure**: The 18-month return point has no metric or threshold for judging whether the move is working.
- **renovate-before-sale / without / run 1 / accurate**: The "lose about $38,000" figure at 50% omits the table's $6,000 overrun; with the stated assumptions the loss is about $44,000.
- **second-location / without / run 1 / actionable**: It ends with an offer to calculate if figures are sent, not a clear set of next steps to start this week.
- **cat-cafe-names / with / run 2 / actionable**: The search advice is a usable step, but the answer ends on an offer about Munger's method rather than concrete next steps to start this week.
- **cat-cafe-names / with / run 1 / measure**: No metric, experiment or before/after number is offered to judge whether a name or plan works.
- **cat-cafe-names / with / run 2 / measure**: No metric, experiment or comparison is given for judging whether a name or plan works.
- **cat-cafe-names / with / run 3 / measure**: The say-it-aloud test is an informal check with no metric, number or defined way to tell whether the plan is working.
- **hiring-sprint / with / run 2 / accurate**: The timeline is unrealistic: after saying holidays and notice periods make 4 hires by mid-March tight, it expects 4 more to be hired in the roughly 2 months or less left after the 30-day checkpoint to reach 12 by June.
- **hiring-sprint / with / run 3 / accurate**: The plan sets 'offers accepted by Week 8: 3 (about February 9)', but week 8 from December 15 is about February 9 only with holidays counted, and it then gates wave 2 ('newcomers are shipping') with acceptances due by month 4 despite its own note that notice periods delay starts, making the gate timing unrealistically tight.
