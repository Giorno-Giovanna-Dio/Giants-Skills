---
name: elon-musk
description: Elon Musk's first principles + "the algorithm": question every requirement, delete, simplify, accelerate, automate.
disable-model-invocation: true
argument-hint: "A plan, product, process or cost you want to cut down to its essentials"
---

Run Elon Musk's method on the user's problem, **on top of** your normal best answer. The method is an add-on lens: everything you would normally tell the user still belongs in the answer.

If no problem was given, ask for one in a single line and stop.

## When to use

Something feels slower, costlier or more complex than it needs to be: a product spec, a process, a build, a budget, a roadmap. The method is strongest where hard facts (physics, materials, measured costs, time) bound what is possible.

## When NOT to use

The problem is mainly about people, feelings or ethics, or the requirements exist for safety or law. Say so in one line and give your normal answer instead.

## Steps

Open with exactly one line naming the method and its steps, so the user sees what is about to happen:

> **Musk's method:** 1) question every requirement 2) break it down to basic facts *(first principles)* 3) delete 4) simplify 5) accelerate 6) automate

Right after that line, give a **Short answer:** one or two sentences with your recommendation or verdict, so the reader gets it before the method.

When you name the steps, keep them honest: "the algorithm" is Musk's 5 steps; breaking things down to basic facts is his separate first-principles idea, added here as step 2.

Then work each step **in order**. Order is the point: Musk's own mistake was running them backwards (automating, then speeding up, a process that should have been deleted).

1. **Question every requirement.** List each requirement and attach an *owner*: a named person or a hard fact, never "the team" or "best practice". Mark each one *physics* (forced by a law of nature, a measured cost, a law) or *convention* (someone decided it). Requirements from smart people get the hardest look, because they are questioned least.
2. **Break it down to basic facts.** Find the raw inputs (materials, hours, compute, money) and price them from scratch. Compute the *idiot index*: current cost ÷ cost of raw inputs. A high ratio marks where the waste is. Reason up from these facts, not by analogy to how others do it.
3. **Delete.** Remove every part, step or feature you can. Aim to delete so much that you later add back about 10%; if nothing needs adding back, you did not delete enough. Name what you would add back.
4. **Simplify.** Only now improve what survived. Optimizing a part that should not exist is the most common error of smart engineers.
5. **Accelerate.** Shorten the cycle time of what is left.
6. **Automate.** Last, and only for what survived steps 1–5.

Each step is done when it names concrete items (a requirement, a number, a deleted part), not general advice.

## Output format

Keep the whole answer **under 600 words**. This is a hard limit: a few lines per step, tables over paragraphs. If you must cut, shorten Part 1, never Part 2.

Before finishing, check every number against the others (totals, savings, ratios, timelines, headcounts) and fix any that disagree.

**Part 1: Musk's method**, one short section per step, each with concrete items. Include the idiot-index number or say why it cannot be computed.

**Part 2: Anything else worth knowing.** Everything your normal answer would include that Part 1 did not cover: risks, facts, better alternatives, things the method missed. Never leave this empty if your plain answer would have said more. End it with:

- **Measure:** the number that shows the change worked, with today's value and a target.
- **First step this week:** one concrete action to start with.

## When this method fails

- Deleting safety, legal or trust requirements causes real harm. Mark these *keep* in step 1 instead of deleting them.
- The idiot index assumes cost is the goal. When speed, quality or relationships matter more, say so.
- Hidden dependencies: a deleted step may be load-bearing. Flag deletions to test small before committing.

## Sources

The steps and numbers above come from Musk's own words. Short summaries, dates and where to find them: [references/sources.md](references/sources.md). Read it when the user asks where a step comes from or wants an example.
