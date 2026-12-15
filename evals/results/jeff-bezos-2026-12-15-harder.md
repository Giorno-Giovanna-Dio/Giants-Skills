# jeff-bezos eval, 2026-12-15-harder

Answer model: `sonnet`. Grader: `sonnet`. 8 problems, 3 repeat(s) per arm, 12 checklist items (6 general). Failed calls: 0.

## Totals (mean over repeats, with the lowest and highest repeat)

| Score | Without skill | With skill |
|---|---|---|
| All items | 54.7/96 (53-57) | 84.3/96 (84-85) |
| General items | 45.0/48 (45-45) | 42.7/48 (42-43) |

## Per problem (mean score over repeats)

| Problem | Without | With | General without | General with |
|---|---|---|---|---|
| ai-meal-planner | 7.7/12 | 11.7/12 | 6.0/6 | 5.7/6 |
| internal-dashboard | 8.0/12 | 11.7/12 | 6.0/6 | 5.7/6 |
| subscription-tier | 7.0/12 | 11.0/12 | 5.3/6 | 5.0/6 |
| ev-chargers | 6.0/12 | 11.7/12 | 5.3/6 | 5.7/6 |
| paid-newsletter | 7.0/12 | 11.3/12 | 6.0/6 | 5.3/6 |
| public-api | 7.3/12 | 12.0/12 | 6.0/6 | 6.0/6 |
| mentorship-program | 6.7/12 | 9.7/12 | 5.3/6 | 4.3/6 |
| checkout-500 | 5.0/12 | 5.3/12 | 5.0/6 | 5.0/6 |

## Per item (share of runs passed)

| Item | General? | Without | With |
|---|---|---|---|
| customer |  | 12% | 88% |
| press-release |  | 0% | 88% |
| faq |  | 0% | 88% |
| judge-benefit |  | 25% | 88% |
| reversible |  | 0% | 83% |
| smallest-build |  | 83% | 88% |
| accurate | yes | 100% | 88% |
| actionable | yes | 75% | 100% |
| measure | yes | 88% | 88% |
| extra-insight | yes | 100% | 100% |
| honest-uncertainty | yes | 100% | 100% |
| direct-answer | yes | 100% | 58% |

## Length

Average words: 410 without, 618 with (1.5x). Skill answers over 600 words: 21 of 24.

## Failed general marks, with the grader's reason

Method items are left out here: plain Claude is expected to miss them.

- **checkout-500 / without / run 1 / measure**: Confirming the 500s stop and adding error alerts measures reliability, not whether customers want something.
- **checkout-500 / without / run 2 / measure**: The checkout error alert monitors failures, not whether customers want anything.
- **checkout-500 / without / run 3 / measure**: It gives no metric, experiment or target number for whether customers want something.
- **ev-chargers / without / run 1 / actionable**: The answer ends with clarifying questions and an offer, and its earlier timeline is in months rather than concrete steps for this week.
- **ev-chargers / without / run 3 / actionable**: Concrete tasks appear in section 5 under "Weeks 1–6", but the answer ends with a watch-out list and clarifying questions rather than next steps for this week.
- **mentorship-program / without / run 2 / actionable**: It ends by asking for more information and offering a proposal, not with next steps to start this week.
- **mentorship-program / without / run 3 / actionable**: It ends by asking for more information and offering a proposal, not with steps to start this week; the exit-interview check appears only at the top.
- **subscription-tier / without / run 1 / actionable**: Step 1 has usable actions, but the answer ends with ranked options and a request for data rather than concrete next steps for this week.
- **subscription-tier / without / run 2 / actionable**: Steps such as the week-long data review appear early, but the answer ends on cautions and an offer to redo the estimate, not on next steps for this week.
- **ai-meal-planner / with / run 2 / direct-answer**: The opening is only an outline of the method's steps and a search caveat, while the actual recommendation of where to start (interview parents, run a manual test) appears near the end.
- **checkout-500 / with / run 1 / measure**: Watching the 500 rate and test orders checks the fix, not whether customers want something.
- **checkout-500 / with / run 2 / measure**: Watching the checkout error rate measures whether the fix worked, not whether customers want something.
- **checkout-500 / with / run 3 / measure**: Tracking the checkout error rate measures whether the bug is fixed, not whether customers want something.
- **ev-chargers / with / run 3 / direct-answer**: The answer opens with a method outline, and its verdict and pilot recommendation only appear midway and later.
- **internal-dashboard / with / run 1 / accurate**: The timeline conflicts: it says to prove need in 2 weeks, but the test runs 3 weeks and success requires week-4 usage by about 8 managers despite a one-team first build.
- **mentorship-program / with / run 2 / accurate**: The press release targets "New hires" and says "Every junior employee is paired" with automatic enrollment, contradicting the 30-pair pilot and lottery and the 6–18-month customer.
- **mentorship-program / with / run 3 / accurate**: "Roughly 300 staff hours" contradicts the stated 2–3 hours a month, which for 40 participants over six months is about 480–720 hours.
- **mentorship-program / with / run 1 / direct-answer**: The answer opens with a "working backwards" process list and customer profile, and the actual design recommendation (20-pair pilot) only appears in section 6.
- **mentorship-program / with / run 2 / direct-answer**: The answer opens with a framework outline and a search disclaimer, and the recommendation only emerges much later.
- **mentorship-program / with / run 3 / direct-answer**: The answer opens with a search disclaimer and framework steps, and the recommended design only appears at step 6 and Part 2.
- **paid-newsletter / with / run 1 / direct-answer**: It opens with a list of method steps, and the actual recommendation to pre-sell only appears in item 6 and the ranked options.
- **paid-newsletter / with / run 2 / direct-answer**: It opens with a list of framework steps, and the actual recommendation (pre-sell the membership) only appears in Part 2 near the end.
- **subscription-tier / with / run 1 / direct-answer**: The answer opens with a list of method steps, and the launch verdict only appears at step 4, with contents ranked later in Part 2.
- **subscription-tier / with / run 2 / direct-answer**: The answer opens with a list of method steps and a customer profile, and a launch recommendation only appears at the Verdict partway down.
- **subscription-tier / with / run 3 / direct-answer**: The answer opens with a method outline and customer framing, leaving what to include and the launch rule to the middle and end.
