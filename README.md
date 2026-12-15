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

Latest run, 2026-12-15: 8 problems per giant (one a deliberate poor fit), 3 repeats each, with and without the skill. "General" counts only the checklist items that aren't about the method (accurate, direct answer, honest about unknowns, actionable, measure, extra insight), so it's the "is it dumber?" check. Numbers are means over the repeats.

| Giant | All items without | All items with | General without | General with | Words without | Words with |
|---|---|---|---|---|---|---|
| elon-musk | 70.0/104 | 90.0/104 | 45.3/48 | **42.0/48** | 396 | 590 |
| charlie-munger | 65.3/104 | 94.0/104 | 42.3/48 | 44.7/48 | 370 | 578 |
| richard-feynman | 58.7/96 | 81.3/96 | 32.0/48 | 42.3/48 | 329 | 579 |
| jeff-bezos | 54.7/96 | 84.3/96 | 45.0/48 | **42.7/48** | 410 | 618 |
| paul-graham | 64.7/96 | 89.7/96 | 47.3/48 | 47.7/48 | 401 | 607 |

**Known issue:** elon-musk and jeff-bezos currently score a little lower than plain Claude on the general items. They put the recommendation late and make more number mistakes. See [the summary](evals/results/SUMMARY-2026-12-15-harder.md).

## Run the tests

```
python3 scripts/run_evals.py elon-musk --repeats 3
```

Needs the `claude` CLI, logged in. Each giant has 8 problems in `evals/<giant>.json`, one of which is a poor fit for the method on purpose. Every problem is answered with and without the skill, `--repeats` times each. A grader marks each answer against the checklist and gives a one-line reason for every mark. "General" checklist items (accurate, direct answer, honest about unknowns, actionable, measure, extra insight) are the "is it dumber?" check. Results go to `evals/results/`.

## Check the rules

```
python3 scripts/check_skills.py
```

This confirms every giant has what `docs/plan.md` requires: the steps line, the two-part answer, the 600-word limit, a sources file, a README row, and tests with at least 8 problems and 6 general items. GitHub runs it on every pull request.

## Real-world use

The tests use made-up problems. [docs/field-log.md](docs/field-log.md) records what happens on real ones: one row per use, reviewed weekly.

## License

Apache-2.0
