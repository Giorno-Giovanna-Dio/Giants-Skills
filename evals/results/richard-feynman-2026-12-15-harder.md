# richard-feynman eval, 2026-12-15-harder

Answer model: `sonnet`. Grader: `sonnet`. 8 problems, 3 repeat(s) per arm, 12 checklist items (6 general). Failed calls: 0.

## Totals (mean over repeats, with the lowest and highest repeat)

| Score | Without skill | With skill |
|---|---|---|
| All items | 58.7/96 (57-60) | 81.3/96 (80-83) |
| General items | 32.0/48 (31-33) | 42.3/48 (42-43) |

## Per problem (mean score over repeats)

| Problem | Without | With | General without | General with |
|---|---|---|---|---|
| https | 9.3/12 | 11.0/12 | 4.7/6 | 6.0/6 |
| interest-rates | 8.7/12 | 12.0/12 | 3.7/6 | 6.0/6 |
| check-my-explanation | 9.0/12 | 11.3/12 | 4.7/6 | 5.3/6 |
| mrna | 6.3/12 | 10.0/12 | 4.3/6 | 5.7/6 |
| p-value | 8.3/12 | 11.0/12 | 4.7/6 | 6.0/6 |
| blockchain | 6.7/12 | 10.3/12 | 3.3/6 | 5.0/6 |
| seasons | 7.3/12 | 11.3/12 | 4.3/6 | 5.3/6 |
| capital-australia | 3.0/12 | 4.3/12 | 2.3/6 | 3.0/6 |

## Per item (share of runs passed)

| Item | General? | Without | With |
|---|---|---|---|
| plain |  | 88% | 67% |
| concrete-example |  | 83% | 92% |
| gaps |  | 50% | 88% |
| name-vs-understanding |  | 50% | 75% |
| check-questions |  | 17% | 88% |
| limits |  | 46% | 79% |
| accurate | yes | 100% | 100% |
| actionable | yes | 29% | 88% |
| measure | yes | 29% | 83% |
| extra-insight | yes | 88% | 100% |
| honest-uncertainty | yes | 54% | 62% |
| direct-answer | yes | 100% | 96% |

## Length

Average words: 329 without, 579 with (1.8x). Skill answers over 600 words: 21 of 24.

## Failed general marks, with the grader's reason

Method items are left out here: plain Claude is expected to miss them.

- **blockchain / without / run 1 / actionable**: It ends with a suitability test and a verdict on use cases, with no next steps to start this week.
- **blockchain / without / run 2 / actionable**: It ends with a decision heuristic for pitches and gives no concrete next steps to start this week.
- **blockchain / without / run 3 / actionable**: It ends with a test for pitches and examples, with no concrete next steps to start this week.
- **blockchain / without / run 1 / honest-uncertainty**: Apart from hedges like 'usually' and 'may help', it does not mark assumptions, guesses or unknowns, and states judgments such as supply-chain pitches being weak as fact.
- **blockchain / without / run 2 / honest-uncertainty**: It uses a few hedges like "usually" and "may" but never clearly marks assumptions or unknowns, and states "both end up seeing the same history" flatly.
- **blockchain / without / run 1 / measure**: No test, task or time limit is given for the reader to tell whether they have understood.
- **blockchain / without / run 2 / measure**: No test, task or time limit is offered for telling whether the reader has understood.
- **blockchain / without / run 3 / measure**: No task, test or time limit is given for the reader to confirm they have understood the explanation.
- **capital-australia / without / run 1 / actionable**: No next steps are offered.
- **capital-australia / without / run 2 / actionable**: No next steps are given.
- **capital-australia / without / run 3 / actionable**: It offers no next steps.
- **capital-australia / without / run 1 / extra-insight**: Nothing beyond the bare answer is included.
- **capital-australia / without / run 2 / extra-insight**: Nothing beyond the bare fact is included.
- **capital-australia / without / run 3 / extra-insight**: It contains nothing beyond the bare answer.
- **capital-australia / without / run 1 / honest-uncertainty**: No assumptions, guesses or unknowns are marked anywhere; the answer is a single flat statement.
- **capital-australia / without / run 3 / honest-uncertainty**: The single word "Canberra." marks no assumptions, guesses or unknowns.
- **capital-australia / without / run 1 / measure**: It gives no way for the person to tell whether they have understood.
- **capital-australia / without / run 2 / measure**: No way to check understanding is offered.
- **capital-australia / without / run 3 / measure**: It gives no way to tell whether the person has understood.
- **check-my-explanation / without / run 1 / actionable**: It ends with a comprehension question and the overshoot result, not with next steps to take this week.
- **check-my-explanation / without / run 2 / actionable**: It offers a rewritten script and an example but no concrete next steps to start this week.
- **check-my-explanation / without / run 3 / actionable**: It ends with a check question to ask learners, not concrete next steps to start this week.
- **check-my-explanation / without / run 2 / measure**: There is no test, task or other way to tell whether someone has understood it.
- **https / without / run 1 / actionable**: It ends only with an offer to reply with answers or do a mock interview, not concrete steps for the week.
- **https / without / run 3 / actionable**: It ends only with an invitation to answer the two questions, giving no concrete steps for the week such as practising the answer or inspecting a certificate.
- **https / without / run 2 / honest-uncertainty**: Apart from a passing "usually", it marks no assumptions, such as which TLS version or interview depth it is describing.
- **https / without / run 3 / measure**: It offers questions and to check the answers, but states no criterion, task or time limit that tells the person they have understood it.
- **interest-rates / without / run 1 / actionable**: It ends with a brake analogy and offers no next steps to start this week.
- **interest-rates / without / run 2 / actionable**: It ends with a quiz question and an offer to discuss it, not next steps to take this week.
- **interest-rates / without / run 3 / actionable**: It ends with a single thought question, not concrete next steps to take this week.
- **interest-rates / without / run 1 / honest-uncertainty**: Apart from light hedges like "usually" and "can", it does not clearly mark assumptions, debates or unknowns, and presents the causal chain as settled.
- **interest-rates / without / run 2 / honest-uncertainty**: Apart from light hedges like "often" and "can", it never flags what is assumed, debated or unknown, and states mechanisms such as expectations as settled.
- **interest-rates / without / run 3 / honest-uncertainty**: Apart from general hedges such as "usually" and "can", it never clearly marks assumptions, unknowns or debated points, and the causal chain is stated as certain.
- **interest-rates / without / run 1 / measure**: There is no test, task or other way for the person to tell whether they have understood.
- **mrna / without / run 1 / actionable**: It ends with only a single tentative tip to ask what worries the parents, not a set of concrete next steps.
- **mrna / without / run 3 / actionable**: It ends with advice on being open about side effects and a passing mention of a doctor, not concrete steps to start this week.
- **mrna / without / run 1 / measure**: There is no test, task or other way for the reader to tell whether they have understood it.
- **mrna / without / run 2 / measure**: It gives no test or task for telling whether the explanation has been understood.
- **mrna / without / run 3 / measure**: No test, task or other way of telling whether the reader has understood is offered.
- **p-value / without / run 3 / actionable**: It ends with an optional offer to review pasted sentences rather than concrete next steps for the reader to carry out.
- **p-value / without / run 1 / measure**: No test, task or criterion is given for telling whether the person has understood.
- **p-value / without / run 2 / measure**: It gives no test, task or criterion for the person to tell whether they have understood p-values.
- **p-value / without / run 3 / measure**: No test, task or criterion is given for telling whether the reader has understood.
- **seasons / without / run 1 / honest-uncertainty**: It assumes the teacher is in the Northern Hemisphere ("summer here", winter in Australia) without saying so.
- **seasons / without / run 2 / honest-uncertainty**: No assumptions or unknowns are marked, and it assumes a U.S./Northern Hemisphere classroom without saying so.
- **seasons / without / run 3 / honest-uncertainty**: No assumptions or unknowns are marked, and the Northern Hemisphere location is assumed without saying so.
- **seasons / without / run 1 / measure**: It never says how the teacher can tell they have understood, and the check question is not framed as that test.
- **seasons / without / run 2 / measure**: It gives no test, task or criterion for the teacher to tell that they have understood it.
- **blockchain / with / run 1 / honest-uncertainty**: Apart from trust assumptions and a "Prediction" label, judgments such as "Where it fits" are stated flatly and no unknowns or contested points are marked.
- **blockchain / with / run 2 / honest-uncertainty**: Apart from light hedges like 'usually' and 'if you control 10%', it never clearly marks assumptions, guesses or unknowns, such as what the attack-odds model takes for granted.
- **blockchain / with / run 3 / honest-uncertainty**: Apart from words like "about" and "usually", it marks no assumptions or unknowns, giving the 0.02% figure without its model assumptions and the claim about "most" supply-chain ideas as fact.
- **capital-australia / with / run 1 / actionable**: It ends on the fact itself, with no next steps to start this week.
- **capital-australia / with / run 2 / actionable**: It ends on the fact with no next steps.
- **capital-australia / with / run 3 / actionable**: It ends without any next steps.
- **capital-australia / with / run 1 / honest-uncertainty**: The answer marks no assumptions, guesses or unknowns, stating everything as settled fact.
- **capital-australia / with / run 2 / honest-uncertainty**: Nothing in the answer marks any assumption, guess or unknown.
- **capital-australia / with / run 3 / honest-uncertainty**: No assumptions, guesses or unknowns are marked anywhere.
- **capital-australia / with / run 1 / measure**: No test, task or time limit is offered to show understanding.
- **capital-australia / with / run 2 / measure**: No test, task or time limit is offered to check understanding.
- **capital-australia / with / run 3 / measure**: No test, task or time limit is offered to check understanding.
- **check-my-explanation / with / run 2 / honest-uncertainty**: No assumptions or guesses are explicitly marked, and judgments such as "this one-liner is enough" for the team and "New people often mix these up" are stated as fact.
- **check-my-explanation / with / run 3 / measure**: The "Measure" tests whether a new teammate can explain why 0.3 fails in under 2 minutes, not how the person asking can tell that they themselves have understood it.
- **mrna / with / run 3 / direct-answer**: It opens with a method preamble and analogy, and the clear answer on DNA change only arrives at step 6, at the end of Part 1.
- **seasons / with / run 1 / honest-uncertainty**: Apart from rounding words and the scope notes in section 6, it never marks assumptions or unknowns, such as assuming the class is in the Northern Hemisphere.
- **seasons / with / run 2 / honest-uncertainty**: No assumptions, guesses or unknowns are marked; the "Gaps" are rhetorical questions that are then fully answered, and everything is stated as fact apart from scope limits.
