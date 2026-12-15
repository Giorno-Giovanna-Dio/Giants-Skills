# Harder tests, 2026-12-15: summary

8 problems per giant (one a deliberate poor fit for the method), 3 repeats per arm, graded by `sonnet` with a reason per mark. Numbers are means over the 3 repeats, with the lowest and highest repeat in brackets. Full results are in the per-giant `*-harder.md` files.

| Giant | All without | All with | General without | General with | Verdict on "not dumber" |
|---|---|---|---|---|---|
| elon-musk | 70.0/104 | 90.0/104 | 45.3/48 (45-46) | 42.0/48 (41-43) | **Worse.** The ranges don't overlap. |
| charlie-munger | 65.3/104 | 94.0/104 | 42.3/48 (41-43) | 44.7/48 (43-46) | Better |
| richard-feynman | 58.7/96 | 81.3/96 | 32.0/48 (31-33) | 42.3/48 (42-43) | Much better |
| jeff-bezos | 54.7/96 | 84.3/96 | 45.0/48 (45-45) | 42.7/48 (42-43) | **Worse.** The ranges don't overlap. |
| paul-graham | 64.7/96 | 89.7/96 | 47.3/48 (47-48) | 47.7/48 (47-48) | Tie |

## What the bigger test found

The first runs (3 problems, 1 repeat) said every skill tied or beat plain Claude. With 8 problems and 3 repeats, **elon-musk and jeff-bezos lose about 3 general points out of 48, consistently.** The grader's reasons show two causes:

1. **The answer comes late (direct-answer):** 62% pass for Musk and 58% for Bezos, against 100% for plain Claude. The skill answer opens with the method line and step 1, and the actual recommendation shows up near the end.
2. **Number and consistency mistakes (accurate):** 62% pass for Musk and 88% for Bezos, against 96-100% for plain Claude. Longer answers with many numbers contradict themselves. For example, a mentorship plan says "about 300 staff hours" where its own figures give 480-720, and a payback calculation uses the wrong saving.
   - One Musk failure is **our own mistake**: the skill calls its 6 steps "Musk's algorithm", but Musk's algorithm has 5 steps. "Break it down to basic facts" is his separate first-principles idea, which we merged in.

## Other findings

- **The 600-word limit is mostly ignored:** 14-21 of every 24 skill answers go over it. Averages are 578-618 words, against 329-410 without the skill.
- **Poor-fit problems are not a weakness:** on the cofounder conflict, cat cafe names, capital of Australia, checkout bug and accounting-firm retention problems, the skill's general score tied or beat plain Claude in 4 of 5. The exception is cat-cafe-names, 4.7 vs 5.0.
- **Repeats are stable:** the lowest-to-highest spread between repeats is 1-8 points on all items, and 0-3 on general items. So the gaps above are real, not noise.
- **Feynman's big general win** comes from actionable (29% to 88%) and measure (29% to 83%). Plain Claude explains well, but rarely says how to check you understood it.

## Not tested

- Real-world use. That's what `docs/field-log.md` is for.
- Other answer models. Everything here uses `sonnet`.

## After the fix (v0.7.0, `*-fixed.md`)

These changes went into all five skills:
- a **Short answer:** line right after the steps line
- a final check that every number agrees with the others
- a stronger word-limit wording
- Musk's steps relabeled: "the algorithm" is his 5 steps, with first principles added as step 2

Then the same 8 problems × 3 repeats were run again.

| Giant | General without | General with | Before the fix (with) |
|---|---|---|---|
| elon-musk | 43.3/48 (42-44) | **46.3/48 (46-47)** | 42.0 |
| charlie-munger | 41.0/48 (38-44) | **46.0/48 (45-47)** | 44.7 |
| richard-feynman | 33.0/48 (31-34) | **44.3/48 (43-46)** | 42.3 |
| jeff-bezos | 44.0/48 (43-45) | **46.7/48 (46-47)** | 42.7 |
| paul-graham | 46.7/48 (46-48) | **48.0/48 (48-48)** | 47.7 |

- **Every giant now beats plain Claude on general items.** For Musk and Bezos the ranges don't overlap, so the regression is gone.
- **Direct-answer is 100% for all five**, up from 58-62% for Musk and Bezos.
- **Accuracy is still Musk's weak spot:** 79% with the skill against 88% without. Bezos is level at 96%. This is the one general item where a skill still trails.
- **The word limit is still not followed** (9-21 of 24 answers go over). Averages are 570-630 words, about 1.5-1.7x plain Claude.
- Plain Claude's own scores moved by 1-3 points between the two runs. That's the noise level to keep in mind.
