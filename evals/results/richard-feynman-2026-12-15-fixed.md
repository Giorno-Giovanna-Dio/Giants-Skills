# richard-feynman eval, 2026-12-15-fixed

Answer model: `sonnet`. Grader: `sonnet`. 8 problems, 3 repeat(s) per arm, 12 checklist items (6 general). Failed calls: 0.

## Totals (mean over repeats, with the lowest and highest repeat)

| Score | Without skill | With skill |
|---|---|---|
| All items | 57.0/96 (55-58) | 84.0/96 (82-87) |
| General items | 33.0/48 (31-34) | 44.3/48 (43-46) |

## Per problem (mean score over repeats)

| Problem | Without | With | General without | General with |
|---|---|---|---|---|
| https | 8.0/12 | 11.0/12 | 4.3/6 | 6.0/6 |
| interest-rates | 9.0/12 | 11.3/12 | 4.3/6 | 6.0/6 |
| check-my-explanation | 8.0/12 | 12.0/12 | 4.3/6 | 6.0/6 |
| mrna | 7.0/12 | 11.3/12 | 5.0/6 | 6.0/6 |
| p-value | 9.0/12 | 11.3/12 | 5.0/6 | 6.0/6 |
| blockchain | 6.0/12 | 11.3/12 | 3.0/6 | 6.0/6 |
| seasons | 7.0/12 | 11.0/12 | 4.7/6 | 5.0/6 |
| capital-australia | 3.0/12 | 4.7/12 | 2.3/6 | 3.3/6 |

## Per item (share of runs passed)

| Item | General? | Without | With |
|---|---|---|---|
| plain |  | 79% | 67% |
| concrete-example |  | 83% | 92% |
| gaps |  | 46% | 88% |
| name-vs-understanding |  | 29% | 79% |
| check-questions |  | 8% | 88% |
| limits |  | 54% | 83% |
| accurate | yes | 100% | 96% |
| actionable | yes | 42% | 88% |
| measure | yes | 25% | 88% |
| extra-insight | yes | 92% | 100% |
| honest-uncertainty | yes | 54% | 83% |
| direct-answer | yes | 100% | 100% |

## Length

Average words: 334 without, 582 with (1.7x). Skill answers over 600 words: 21 of 24.

## Failed general marks, with the grader's reason

Method items are left out here: plain Claude is expected to miss them.

- **blockchain / without / run 1 / actionable**: It ends with a remark about use cases and gives no next steps to start this week.
- **blockchain / without / run 2 / actionable**: It ends with a comment on use cases and gives no next steps to start this week.
- **blockchain / without / run 3 / actionable**: It ends with a judgement about use cases and gives no next steps to start this week.
- **blockchain / without / run 1 / honest-uncertainty**: Apart from hedges like "usually" and "might", the debatable judgement that cross-border money is "the clearest use" is stated as fact.
- **blockchain / without / run 2 / honest-uncertainty**: Apart from light hedges like 'might help' and 'usually', it does not clearly mark assumptions, judgments or unknowns.
- **blockchain / without / run 3 / honest-uncertainty**: Apart from light hedges like "roughly" and "might help", judgements such as "the clearest use is money" are stated as fact and no assumptions or unknowns are marked.
- **blockchain / without / run 1 / measure**: It offers no task, test or time limit for telling whether the reader has understood.
- **blockchain / without / run 2 / measure**: Nothing tells the reader how to know they have understood it.
- **blockchain / without / run 3 / measure**: It offers no task, test or time limit for the reader to confirm they have understood.
- **capital-australia / without / run 1 / actionable**: It ends without any next steps.
- **capital-australia / without / run 2 / actionable**: There are no next steps.
- **capital-australia / without / run 3 / actionable**: No next steps are given.
- **capital-australia / without / run 2 / extra-insight**: Nothing is added beyond the bare answer.
- **capital-australia / without / run 3 / extra-insight**: There is nothing beyond the single word "Canberra."
- **capital-australia / without / run 1 / honest-uncertainty**: It marks no assumptions, guesses or unknowns.
- **capital-australia / without / run 2 / honest-uncertainty**: It marks no assumptions, guesses or unknowns, so it does not actively do this.
- **capital-australia / without / run 3 / honest-uncertainty**: The answer contains no marking of assumptions, guesses or unknowns.
- **capital-australia / without / run 1 / measure**: It offers no test, task or time limit to confirm understanding.
- **capital-australia / without / run 2 / measure**: It gives no way to tell whether the person has understood.
- **capital-australia / without / run 3 / measure**: No way to check understanding is offered.
- **check-my-explanation / without / run 1 / actionable**: It ends with a note on learning rate for follow-ups, not concrete next steps to start this week.
- **check-my-explanation / without / run 2 / actionable**: It ends with a check question and gives no next steps to start this week.
- **check-my-explanation / without / run 3 / actionable**: It ends on a remark about neural networks, with no concrete next steps to start this week.
- **check-my-explanation / without / run 1 / measure**: No test, task or other way to tell whether the idea has been understood is given.
- **check-my-explanation / without / run 3 / measure**: No test, task or time limit is given to show that someone has understood it.
- **https / without / run 1 / actionable**: The only next step is answering one question in chat, with nothing concrete to do over the week before the interview.
- **https / without / run 3 / actionable**: It ends with a single question to answer, not concrete next steps to take this week.
- **https / without / run 2 / honest-uncertainty**: Apart from small hedges like "usually", it states no assumptions about the interview, role or depth needed.
- **https / without / run 3 / honest-uncertainty**: No assumptions or unknowns are marked, for example about the interview's expected depth or the simplifications in the paint analogy.
- **https / without / run 3 / measure**: It offers to check an answer but states no criterion, task or time limit that tells the person they have understood it.
- **interest-rates / without / run 1 / actionable**: The answer ends with a comprehension question and suggests no next steps to start this week.
- **interest-rates / without / run 2 / actionable**: It ends with a single quiz question and no concrete next steps to take this week.
- **interest-rates / without / run 3 / actionable**: It ends with a single quiz question and offers no next steps to start this week.
- **interest-rates / without / run 1 / honest-uncertainty**: Apart from light hedges like "roughly" and "often", it does not mark any assumptions or unknowns, and presents the causal chain as settled.
- **interest-rates / without / run 3 / honest-uncertainty**: Apart from light hedges like "tend to" and "can take", it does not flag any assumptions, unknowns or debated points.
- **mrna / without / run 1 / measure**: No test, task or other way for the person to tell they have understood is offered.
- **mrna / without / run 2 / measure**: No test, task or other way to tell whether the person has understood it is given.
- **mrna / without / run 3 / measure**: It offers no test, task or other way to tell whether the idea has been understood.
- **p-value / without / run 1 / measure**: No test, task or criterion is given for telling whether they have understood p-values.
- **p-value / without / run 2 / measure**: It gives no test, task or criterion by which the reader can tell they have understood p-values.
- **p-value / without / run 3 / measure**: It gives no test, task or criterion for the reader to tell whether they now understand p-values.
- **seasons / without / run 2 / honest-uncertainty**: It assumes a Northern Hemisphere classroom ("our northern winter") without marking this as an assumption.
- **seasons / without / run 1 / measure**: It gives no test or criterion for the teacher to tell that they have understood it.
- **seasons / without / run 2 / measure**: It gives no test, task or criterion for the teacher to confirm their own understanding.
- **seasons / without / run 3 / measure**: It offers questions for students but no stated test or criterion for telling that understanding has been reached.
- **capital-australia / with / run 1 / actionable**: There are no next steps.
- **capital-australia / with / run 2 / actionable**: The answer ends on the Sydney note with no next steps.
- **capital-australia / with / run 3 / actionable**: The answer ends with the Sydney aside and gives no next steps.
- **capital-australia / with / run 2 / honest-uncertainty**: No assumptions or unknowns are marked anywhere in the answer.
- **capital-australia / with / run 3 / honest-uncertainty**: It does not mark any assumptions or unknowns, for instance that "largest city" depends on how city boundaries are measured.
- **capital-australia / with / run 1 / measure**: It gives no way to tell whether the person has understood.
- **capital-australia / with / run 2 / measure**: No test, task or time limit for checking understanding is offered.
- **capital-australia / with / run 3 / measure**: It gives no test, task or time limit for checking understanding.
- **seasons / with / run 2 / accurate**: "The lean changes your distance by a few thousand km at most" is roughly right (Earth's radius bounds it to about 2,500 km at 40°), and the other figures hold, but check answer 1 says a no-tilt Earth would have "only slight changes" and the planet-scale claims are otherwise sound, except that the flashlight and other points are fine; however the whole hemisphere's tilt effect on distance is within Earth's radius (~6,400 km), consistent with the claim, so no clear error other than none.
- **seasons / with / run 2 / honest-uncertainty**: The answer states everything flatly and marks no assumptions or unknowns beyond scope caveats.
- **seasons / with / run 3 / honest-uncertainty**: Apart from rounding words like "about", it never marks any assumption or unknown, such as assuming the class is in the Northern Hemisphere or the simplifications behind the 3-times figure.
