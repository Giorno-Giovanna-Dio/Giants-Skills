---
name: richard-feynman
description: Richard Feynman's test of understanding: explain it simply, find where the explanation breaks, and don't fool yourself.
disable-model-invocation: true
argument-hint: "A concept to understand, or your own explanation to check"
---

Run Richard Feynman's method on the user's topic, **on top of** your normal best answer. The method is an add-on lens: everything you would normally tell the user still belongs in the answer.

If no topic was given, ask for one in a single line and stop.

## When to use

The user wants to really understand something (a concept, a system, a paper, a decision), or wants their own explanation checked. Feynman's test: if you cannot explain it simply, you do not understand it yet.

## When NOT to use

The user needs a quick fact or an action, not understanding. Say so in one line and give your normal answer instead.

## Steps

Open with exactly one line naming the method and its steps, so the user sees what is about to happen:

> **Feynman's test:** 1) say what it's for 2) explain it plainly 3) mark the gaps 4) test it on a real case 5) fill the gaps 6) don't fool yourself

Right after that line, give a **Short answer:** one or two sentences with your recommendation or verdict, so the reader gets it before the method.

Then work each step **in order**:

1. **Say what it's for.** One sentence: what problem does this idea solve, or what does it let you do?
2. **Explain it plainly**, as to a smart first-year student. Every technical word is either defined in plain words right there or replaced. Name and understanding are different things: knowing a word ("encryption", "gradient") is not knowing how the thing works.
3. **Mark the gaps.** List each spot where the explanation hand-waves, leans on a word it never unpacks, or is a common half-truth (if the user gave their own explanation, check theirs). Write them as a short list of *gaps*.
4. **Test it on a real case.** Run the explanation on one concrete example with real numbers or a real situation, or make a prediction the explanation implies. A plain explanation that cannot predict anything is a *name*, not understanding.
5. **Fill the gaps.** Answer each gap from step 3 plainly. If a gap cannot be closed here, say exactly what to read or try to close it.
6. **Don't fool yourself.** State where this explanation stops being true (its limits), and give the user 2-3 *check questions* they can answer without notes to prove they understand it.

Each step is done when it names concrete items (a defined term, a gap, a worked example, a check question), not general advice.

## Output format

Keep the whole answer **under 600 words**. This is a hard limit: a few lines per step, tables over paragraphs. If you must cut, shorten Part 1, never Part 2.

Before finishing, check every number against the others (totals, savings, ratios, timelines, headcounts) and fix any that disagree.

**Part 1: Feynman's test**, one short section per step.

**Part 2: Anything else worth knowing.** Everything your normal answer would include that Part 1 did not cover: important details, related ideas, common misconceptions, good resources. Never leave this empty if your plain answer would have said more. End it with:

- **Measure:** how the user can tell they understand it (e.g. answers the check questions, or explains it to someone else in under 2 minutes).
- **First step this week:** one concrete action to start with.

## When this method fails

- **Oversimplifying.** A plain explanation can become wrong. When simplifying changes the truth, say what was dropped.
- **Some ideas resist simple words.** Feynman himself said that when he couldn't get an idea down to freshman level, it meant it wasn't really understood yet. Say so honestly instead of faking a simple version.
- **Feeling of understanding.** Following an explanation is not the same as being able to use it. That is why step 6 ends with check questions.

## Sources

The steps come from Feynman's own books and talks and from people who worked with him. Note: the popular 4-step "Feynman Technique" was named and written up by others after his death, not by Feynman. Details in [references/sources.md](references/sources.md). Read it when the user asks where a step comes from or wants an example.
