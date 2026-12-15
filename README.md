# Giants-Skills

Stand on the shoulders of giants. A Claude Code plugin where each skill runs one famous thinker's signature method on your problem.

```
/giants:elon-musk Our signup has 9 screens and only 22% of people finish it.
```

Each skill:

- **Teaches a method, not a voice.** Claude follows the person's steps on your problem; it does not pretend to be them.
- **Adds, never replaces.** Every answer has two parts: the giant's method, then "anything else worth knowing" (what plain Claude would have told you anyway).
- **Comes from their own words.** Each skill has a `references/sources.md` with where every step comes from.
- **Runs only when you type it.** It never switches on by itself.
- **Is tested.** Each giant has problems in `evals/` that are run with and without the skill, with results in `evals/results/`.

## Install

In Claude Code:

```
/plugin marketplace add Giorno-Giovanna-Dio/Giants-Skills
/plugin install giants@giants
```

## The giants

| Command | Method | Steps | Use it when |
|---|---|---|---|
| `/giants:elon-musk` | First principles + "the algorithm" | 1) question every requirement 2) break it down to basic facts 3) delete 4) simplify 5) accelerate 6) automate | Something is slower, costlier or more complex than it should be |
| `/giants:charlie-munger` | Inversion | 1) state the goal 2) invert: how would we guarantee failure? 3) rank the failures 4) write the avoid list 5) check for misjudgment 6) turn back forward | A plan or decision where failure is costly |
| `/giants:richard-feynman` | Explain it simply, don't fool yourself | 1) say what it's for 2) explain it plainly 3) mark the gaps 4) test it on a real case 5) fill the gaps 6) don't fool yourself | You want to really understand something, or check your own explanation |
| `/giants:jeff-bezos` | Working backwards | 1) name the customer 2) write the press release 3) write the FAQ 4) judge the release 5) sort the doors 6) work back to the first build | You have a product or project idea and haven't built much yet |
| `/giants:paul-graham` | Do things that don't scale | 1) find the real problem 2) find the well 3) recruit users by hand 4) delight them by hand 5) look for the schlep 6) pick one weekly growth number | A startup or side project with few or no users |

All five giants from the first lineup are in. See [docs/plan.md](docs/plan.md) for how they were chosen.

## Results

Latest run (2026-12-15). Each giant gets 3 problems, each answered with and without the skill, and graded on a 10-item checklist. "General" counts only the checklist items that aren't about the giant's method (accurate, actionable, measure, extra insight), so it's the "is it dumber?" check.

| Giant | All items without | All items with | General without | General with | Words without | Words with |
|---|---|---|---|---|---|---|
| elon-musk | 20/30 | 29/30 | 9/9 | 9/9 | 422 | 587 |
| charlie-munger | 17/30 | 30/30 | 10/12 | 12/12 | 425 | 615 |
| richard-feynman | 21/30 | 29/30 | 8/12 | 12/12 | 380 | 619 |
| jeff-bezos | 17/30 | 30/30 | 11/12 | 12/12 | 441 | 632 |
| paul-graham | 21/30 | 30/30 | 12/12 | 12/12 | 418 | 579 |

Caveats: most checklist items describe the method, so the "all items" totals favour the skill. Each arm runs once, and scores move about 5 points between identical runs. Full answers and the grader's reason for every failed mark are in `evals/results/`.

## Run the tests

```
python3 scripts/run_evals.py elon-musk
```

Needs the `claude` CLI, logged in. It answers each problem twice (with and without the skill), grades both against the same checklist, and saves the answers and scores to `evals/results/`.

## License

Apache-2.0
