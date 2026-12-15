# richard-feynman eval, 2026-12-15

Answer model: `sonnet`. Grader: `haiku`. Checklist: 10 items per problem.

| Problem | Without skill | With skill |
|---|---|---|
| https | 6/10 | 9/10 |
| interest-rates | 6/10 | 9/10 |
| check-my-explanation | 6/10 | 10/10 |
| **Total** | **18/30** | **28/30** |

## Per item (problems passed, out of 3)

| Item | Without | With |
|---|---|---|
| plain | 1 | 1 |
| concrete-example | 2 | 3 |
| gaps | 3 | 3 |
| name-vs-understanding | 2 | 3 |
| check-questions | 0 | 3 |
| limits | 3 | 3 |
| accurate | 3 | 3 |
| actionable | 0 | 3 |
| measure | 1 | 3 |
| extra-insight | 3 | 3 |

## Notes (read before trusting the numbers)

- **General items** (accurate, actionable, measure, extra-insight): **12/12 with the skill vs 7/12 without**. The skill is not behind on the "not dumber" check, and both arms had no factual errors (3/3).
- **The biggest addition is check questions** (0/3 without, 3/3 with): plain Claude never gave the reader a way to test their own understanding.
- **"plain" failed in both arms (1/3 each).** The grader was strict about every technical term being defined. This is the one method item where the skill did not beat plain Claude.
- **Length is a real cost here.** Skill answers are about 2.2x longer (about 4,500 vs 2,000 characters). That's ironic for an "explain it simply" skill. If it bothers users, the next fix is a length cap on Part 1.
- Spot-checked the gradient-descent answer by hand. It finds real gaps in the user's sentence ("best answer" isn't guaranteed; the loss alone doesn't give a direction) and works through a one-weight example with real numbers.
- One run each, 3 problems, graded by `haiku`. Noise between identical runs has been about 5 points.
