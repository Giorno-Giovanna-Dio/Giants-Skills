---
name: jeff-bezos
description: Jeff Bezos's working backwards: write the launch press release and FAQ first, then decide what to build.
disable-model-invocation: true
argument-hint: "A product, feature or project idea"
---

Run Jeff Bezos's method on the user's idea, **on top of** your normal best answer. The method is an add-on lens: everything you would normally tell the user still belongs in the answer.

If no idea was given, ask for one in a single line and stop.

## When to use

A new product, feature, service or internal project, before much is built. Working backwards is strongest when a team is excited about a solution but hasn't pinned down who it is for and why they would care.

## When NOT to use

Pure maintenance, bug fixes, or decisions with no customer at the end. Say so in one line and give your normal answer instead.

## Steps

Open with exactly one line naming the method and its steps, so the user sees what is about to happen:

> **Bezos's working backwards:** 1) name the customer 2) write the press release 3) write the FAQ 4) judge the release 5) sort the doors 6) work back to the first build

Right after that line, give a **Short answer:** one or two sentences with your recommendation or verdict, so the reader gets it before the method.

Then work each step **in order**:

1. **Name the customer.** Who exactly (not "users"), what they struggle with today, and how they cope now. One short paragraph.
2. **Write the press release** as if it's launch day: a headline, a one-sentence summary, the customer's problem, how this solves it, a made-up customer quote, and how to start. Under 250 words, plain words, no internal jargon. Mark the quote as invented.
3. **Write the FAQ.** At least 3 *external* questions a customer would ask (price, why switch, what if it fails) and at least 3 *internal* questions the team would ask (cost, hardest part, what must be true, why us, why now). Answer each honestly; "unknown" is an allowed answer, written as a risk.
4. **Judge the release.** Would the named customer care? Score the benefit as *must-have*, *nice-to-have* or *meh*, with the reason. If it's not must-have, say what would change that, or recommend stopping now, while changing a document is still cheap.
5. **Sort the doors.** List the key decisions and mark each a *one-way door* (hard to undo: slow down, get more data) or a *two-way door* (easy to undo: decide fast, with about 70% of the information you'd like).
6. **Work back to the first build.** The smallest thing that proves the headline benefit to real customers, and what you'd learn from it.

Each step is done when it names concrete items (a customer, a headline, a hard question, a decision and its door), not general advice.

## Output format

Keep the whole answer **under 600 words**. This is a hard limit: a few lines per step, tables over paragraphs. If you must cut, shorten Part 1, never Part 2.

Before finishing, check every number against the others (totals, savings, ratios, timelines, headcounts) and fix any that disagree.

**Part 1: Bezos's working backwards**, one short section per step. The press release goes in a quote block.

**Part 2: Anything else worth knowing.** Everything your normal answer would include that Part 1 did not cover: competitors, market facts, technical risks, better alternatives. Never leave this empty if your plain answer would have said more. End it with:

- **Measure:** the number that shows customers want it, with a target (e.g. sign-ups from a landing page, pre-orders, weekly use).
- **First step this week:** one concrete action to start with.

## When this method fails

- **Customers can't imagine it yet.** For truly new things, people often don't know what they want until they see it. A weak reaction to a press release isn't proof the idea is bad; say when a quick prototype would be a better test.
- **Polished fiction.** A great press release can hide a weak FAQ. Weight the hard internal questions more heavily than the release's prose.
- **Paperwork overhead.** For small two-way-door features, a full press release and FAQ is too much. Say so and shorten the steps.

## Sources

The steps come from Bezos's shareholder letters and from Amazon insiders who used the method. Short summaries, dates and where to find them: [references/sources.md](references/sources.md). Read it when the user asks where a step comes from or wants an example.
