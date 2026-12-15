# paul-graham eval, 2026-12-15

Answer model: `sonnet`. Grader: `haiku`. Checklist: 10 items per problem.

| Problem | Without skill | With skill |
|---|---|---|
| tutoring-marketplace | 7/10 | 10/10 |
| dev-tool | 8/10 | 7/10 |
| restaurant-app | 7/10 | 10/10 |
| **Total** | **22/30** | **27/30** |

## Per item (problems passed, out of 3)

| Item | Without | With |
|---|---|---|
| real-problem | 2 | 2 |
| narrow-group | 3 | 3 |
| first-users | 2 | 3 |
| manual-work | 3 | 3 |
| hard-part | 0 | 2 |
| weekly-growth | 0 | 3 |
| accurate | 3 | 2 |
| actionable | 3 | 3 |
| measure | 3 | 3 |
| extra-insight | 3 | 3 |

## Notes (read before trusting the numbers)

- **General items** (accurate, actionable, measure, extra-insight): **11/12 with the skill vs 12/12 without**. This is the only giant where the skill dropped a general point on the first run.
- **That point looks like grader noise, but this isn't proven.** The dev-tool skill answer was marked as failing "accurate", "real-problem" and "hard-part". I read it in full: it has a sitcom-test section (real problem) and a full schlep section (hard part), so 2 of those 3 marks are clearly wrong. The grader gave no reason for "accurate". The answer names real changelog tools (git-cliff, release-please, Release Drafter and others) and says it couldn't check them online. A list like that could hold one outdated name, which may be what the grader caught.
- **The biggest additions are the schlep and the weekly growth number** (0/3 without for both). Plain Claude already named a narrow group and suggested manual work (3/3), so those steps add little on their own.
- **Skill answers are about 1.8x longer** (about 4,500 vs 2,500 characters).
- Spot-checked the restaurant-app answer by hand. It flags the idea as a likely "sitcom idea" because the founders don't work in restaurants, proposes a narrow first group (owner-run fresh-food shops with 1-3 locations), and gives a concrete visit script.
- One run each, 3 problems, graded by `haiku`. Noise between identical runs has been about 5 points.
