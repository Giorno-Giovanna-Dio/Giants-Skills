# jeff-bezos eval, 2026-12-15-cleanup

Answer model: `sonnet`. Grader: `sonnet`. Checklist: 10 items per problem.

| Problem | Without skill | With skill |
|---|---|---|
| ai-meal-planner | 6/10 | 10/10 |
| internal-dashboard | 5/10 | 10/10 |
| subscription-tier | 6/10 | 10/10 |
| **Total** | **17/30** | **30/30** |

## Per item (problems passed, out of 3)

| Item | Without | With |
|---|---|---|
| customer | 1 | 3 |
| press-release | 0 | 3 |
| faq | 0 | 3 |
| judge-benefit | 2 | 3 |
| reversible | 0 | 3 |
| smallest-build | 3 | 3 |
| accurate | 3 | 3 |
| actionable | 2 | 3 |
| measure | 3 | 3 |
| extra-insight | 3 | 3 |

## Length

Average words: 441 without, 632 with (1.4x).

## Failed marks, with the grader's reason

- **ai-meal-planner / without / press-release**: There is no launch announcement or headline anywhere in the answer.
- **ai-meal-planner / without / faq**: It gives interview prompts and test signals but no list of hard customer and business questions with answers or marked unknowns.
- **ai-meal-planner / without / judge-benefit**: It says "AI makes a meal plan" isn't enough and defers to testing, but never judges whether the benefit is a must-have or a nice-to-have.
- **ai-meal-planner / without / reversible**: It never separates hard-to-undo decisions from easy-to-undo ones.
- **internal-dashboard / without / customer**: It refers to "managers" and "ops" but never says which managers or what they struggle with today, only asking "How do they get those answers today".
- **internal-dashboard / without / press-release**: There is no headline or launch-style announcement anywhere in the answer.
- **internal-dashboard / without / faq**: "Before committing the quarter, ask ops" lists questions for ops without answers or marked unknowns, and does not set out hard questions from the managers' side.
- **internal-dashboard / without / reversible**: It never separates hard-to-undo decisions from easy-to-undo ones or treats them differently.
- **internal-dashboard / without / actionable**: The answer ends with pitfalls, a stop rule and an offer of more help rather than next steps for this week, though interviews appear earlier in the plan.
- **subscription-tier / without / customer**: It identifies 50+ user teams as likely buyers and lists wanted features, but never clearly describes what they struggle with today.
- **subscription-tier / without / press-release**: There is no launch-style announcement or headline anywhere in the answer.
- **subscription-tier / without / faq**: There is no set of hard customer and business questions with answers or unknowns, only a short 'Main risk' note and a few checks.
- **subscription-tier / without / reversible**: It never sorts decisions into hard-to-undo and easy-to-undo or treats them differently.
