# elon-musk eval, 2026-12-15-cleanup

Answer model: `sonnet`. Grader: `sonnet`. Checklist: 10 items per problem.

| Problem | Without skill | With skill |
|---|---|---|
| onboarding | 8/10 | 9/10 |
| hardware-cost | 6/10 | 10/10 |
| release-process | 6/10 | 10/10 |
| **Total** | **20/30** | **29/30** |

## Per item (problems passed, out of 3)

| Item | Without | With |
|---|---|---|
| challenges-requirements | 1 | 3 |
| owner-or-fact | 2 | 2 |
| raw-inputs | 0 | 3 |
| deletes | 1 | 3 |
| add-back | 1 | 3 |
| order | 3 | 3 |
| keeps-safety | 3 | 3 |
| actionable | 3 | 3 |
| measure | 3 | 3 |
| extra-insight | 3 | 3 |

## Length

Average words: 422 without, 587 with (1.4x).

## Failed marks, with the grader's reason

- **onboarding / without / owner-or-fact**: No requirement is traced to a named role, law, physical limit or measured cost; "anything risky" and the no-trial caveat are general reasoning.
- **onboarding / without / raw-inputs**: There is no estimate of the time or effort signup really needs compared with the current 9-screen total.
- **onboarding / with / owner-or-fact**: It asks the team to name owners and says email is forced "if it's the login ID" and payment "only if you charge on day one", but names no actual person, law or measured cost, and its timings are labelled guesses.
- **hardware-cost / without / challenges-requirements**: It mostly swaps or cheapens parts, and only questions whether the adapter, tank and Wi-Fi are needed ("selling it without the adapter or tank", "dropping Wi-Fi"), which does name three, as a fallback.
- **hardware-cost / without / raw-inputs**: It gives rough part prices against $41 but never reasons from raw materials or basic input costs, only replacement quotes per line.
- **hardware-cost / without / deletes**: Removing the adapter, tank or Wi-Fi is only a conditional fallback ("If you're still over, consider"), while the main recommendation is substitution and simplification.
- **hardware-cost / without / add-back**: It never suggests testing removals small or says what might need to be added back.
- **release-process / without / challenges-requirements**: Only the change advisory board is clearly questioned as necessary; soak and regression are rescheduled or shrunk, the freeze is moved, and asking what QA and soak caught doesn't question three parts outright.
- **release-process / without / raw-inputs**: It recalculates total lead time but never estimates the actual work or effort in the steps and compares it with that total.
- **release-process / without / deletes**: The only removal is board review for routine changes; the other steps are overlapped, shrunk, moved or made more frequent.
- **release-process / without / add-back**: It suggests keeping soak protection for some changes, but gives no small trial of a removal and no plan for what to add back.
