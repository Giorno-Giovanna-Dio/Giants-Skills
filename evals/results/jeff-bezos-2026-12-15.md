# jeff-bezos eval, 2026-12-15

Answer model: `sonnet`. Grader: `haiku`. Checklist: 10 items per problem.

| Problem | Without skill | With skill |
|---|---|---|
| ai-meal-planner | 5/10 | 10/10 |
| internal-dashboard | 7/10 | 10/10 |
| subscription-tier | 5/10 | 10/10 |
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

## Notes (read before trusting the numbers)

- **General items** (accurate, actionable, measure, extra-insight): **12/12 with the skill vs 11/12 without**. The skill is not behind on the "not dumber" check.
- **The checklist favours the skill**: items 1-6 describe the working-backwards steps. Plain Claude never wrote a press release or FAQ, and never separated hard-to-undo decisions (0/3 each). Both arms suggested a small first build (3/3), so that step adds little on its own.
- **Length is the main cost.** Skill answers are about 2.2x longer (about 5,400 vs 2,450 characters), the longest of the four giants so far.
- Spot-checked the internal-dashboard answer by hand. It narrows "managers" to a specific team lead with a Monday-morning job, writes a short release marked as invented, and recommends 2 weeks of proof before committing a quarter.
- One run each, 3 problems, graded by `haiku`. Noise between identical runs has been about 5 points.
