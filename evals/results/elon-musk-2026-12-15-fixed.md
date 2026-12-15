# elon-musk eval, 2026-12-15-fixed

Answer model: `sonnet`. Grader: `sonnet`. 8 problems, 3 repeat(s) per arm, 13 checklist items (6 general). Failed calls: 0.

## Totals (mean over repeats, with the lowest and highest repeat)

| Score | Without skill | With skill |
|---|---|---|
| All items | 68.0/104 (67-69) | 94.3/104 (94-95) |
| General items | 43.3/48 (42-44) | 46.3/48 (46-47) |

## Per problem (mean score over repeats)

| Problem | Without | With | General without | General with |
|---|---|---|---|---|
| onboarding | 11.0/13 | 12.7/13 | 6.0/6 | 6.0/6 |
| hardware-cost | 9.3/13 | 12.3/13 | 5.7/6 | 5.3/6 |
| release-process | 9.0/13 | 12.3/13 | 5.0/6 | 5.7/6 |
| meeting-load | 9.3/13 | 12.3/13 | 5.7/6 | 5.7/6 |
| cloud-bill | 8.7/13 | 13.0/13 | 5.0/6 | 6.0/6 |
| wedding-budget | 8.3/13 | 12.3/13 | 5.7/6 | 5.7/6 |
| hiring-loop | 7.7/13 | 12.7/13 | 5.7/6 | 6.0/6 |
| cofounder-conflict | 4.7/13 | 6.7/13 | 4.7/6 | 6.0/6 |

## Per item (share of runs passed)

| Item | General? | Without | With |
|---|---|---|---|
| challenges-requirements |  | 46% | 88% |
| owner-or-fact |  | 29% | 75% |
| raw-inputs |  | 25% | 88% |
| deletes |  | 54% | 83% |
| add-back |  | 29% | 83% |
| order |  | 83% | 88% |
| keeps-safety |  | 42% | 96% |
| actionable | yes | 83% | 100% |
| measure | yes | 71% | 100% |
| extra-insight | yes | 100% | 100% |
| accurate | yes | 88% | 79% |
| honest-uncertainty | yes | 100% | 100% |
| direct-answer | yes | 100% | 100% |

## Length

Average words: 394 without, 581 with (1.5x). Skill answers over 600 words: 9 of 24.

## Failed general marks, with the grader's reason

Method items are left out here: plain Claude is expected to miss them.

- **cloud-bill / without / run 1 / measure**: It explains how to diagnose spend in Cost Explorer and estimates savings, but gives no metric or before/after check to confirm the changes worked.
- **cloud-bill / without / run 2 / measure**: Budgets and anomaly alerts catch spending spikes, but no target or before/after measure of the changes' effect is defined.
- **cloud-bill / without / run 3 / measure**: It gets a current breakdown but never says what before/after figure or metric would show the changes worked.
- **cofounder-conflict / without / run 1 / actionable**: It ends with a question and an offer to draft a split, with no concrete next steps set for this week.
- **cofounder-conflict / without / run 1 / measure**: "Review it in 3 months" gives no metric for whether the new process worked, and the 10-of-100 example measures a product feature.
- **cofounder-conflict / without / run 2 / measure**: A 60-day review is proposed with no metric or before/after number for whether the fighting or slowdown improved.
- **cofounder-conflict / without / run 3 / measure**: "Review the rule in 3 months" and revisit triggers for decisions give no metric or before/after number for whether the fix worked.
- **hardware-cost / without / run 3 / accurate**: 'The first two alone only get you to about $27' is wrong on its own figures, since savings of about $6 plus $7 to $8 from $41 leave $27 to $28 only if rounded favourably, and 'Simplify the plastic and assembly... saves about $7' conflicts with the table's $4.50 enclosure and assembly saving (it needs the $3 tank).
- **hiring-loop / without / run 3 / actionable**: The actions under "What to do" are concrete, but the answer ends on caveats and never says what to start this week.
- **meeting-load / without / run 2 / actionable**: The answer ends with an evidence caveat and an offer of help rather than next steps for this week.
- **release-process / without / run 2 / accurate**: The schedule "Freeze Monday, test and soak Tuesday and Wednesday, ship Thursday" is called 3 days, but changes merged after Monday's freeze wait a week, and a 2-day QA pass with fully parallel soak is assumed workable without noting that QA fixes would invalidate the soak.
- **release-process / without / run 2 / actionable**: "I'd do 1–3 now" and reviewing the last 10 releases are concrete, but the answer ends with a compliance caveat and an offer to write a proposal rather than next steps.
- **release-process / without / run 1 / measure**: It audits past bug catches and mentions watching error rates during rollout, but gives no metric or before/after number to judge whether the changes sped things up safely.
- **wedding-budget / without / run 2 / accurate**: The 80-guest option's stated figures ($7,000 + $11,200 + $10,500 of other targets) add to $28,700, not the $29,200 claimed.
- **hardware-cost / with / run 1 / accurate**: It claims cutting every line by 20–50% still gives about $27 and misses, but a 50% cut on $41 gives $20.50, which meets the target.
- **hardware-cost / with / run 3 / accurate**: The table column headed "If I'm hopeful" shows the higher, pessimistic costs ($24.50), which reverses its meaning and contradicts the "too hopeful" wording in the short answer.
- **meeting-load / with / run 2 / accurate**: Calling the table's figures sound fails on realism: a 4-blocks-of-3-hours target and meetings in 'shared afternoon windows' are plausible, but 'Meetings at 10:00 and 2:00' advice aside, the 6-hour and '7 or less' goal relies on halving 7.5 unidentified hours with no basis, and a 25-person daily standup cost and per-meeting cuts sum to only part of it.
- **release-process / with / run 2 / accurate**: The arithmetic is off: a Tuesday merge before a Wednesday freeze followed by Monday shipping is 6 days, but a merge just after the freeze would be about 12 only under one reading, and the claim that twice-weekly releases with a 2-day pass take '4 QA days a week' holds, while the 36 'idiot index' compares 4 hours of work to 144 calendar hours including nights and weekends, which overstates the gap.
- **wedding-budget / with / run 3 / accurate**: The $29,250 total is presented as meeting the target although the answer itself says tax, tips and service charges can add 20% or more, which would push full cost well over $30,000 and contradicts the "$750 spare" cushion.
