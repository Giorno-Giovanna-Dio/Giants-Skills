# Giants-Skills plan

A Claude Code plugin. Each skill is named after a famous thinker and runs that person's signature thinking method on your problem.

Example: `/giants:elon-musk` takes your problem through Musk's 5 steps (question the requirement, delete, simplify, speed up, automate).

Decided on 2026-12-15 in a grilling session.

## Decisions

| # | Decision | Choice |
|---|----------|--------|
| 1 | Method or role-play | **Method.** A step-by-step procedure applied to your problem. Claude does not speak as the person. |
| 2 | Command name | **The person's name**, e.g. `elon-musk`. The method name goes in the description so it is still searchable. |
| 3 | When it runs | **Only when you type it** (`disable-model-invocation: true`). |
| 4 | Methods per giant | **One** signature method in v1. |
| 5 | First lineup | Musk (first principles), Munger (inversion), Feynman (explain simply to find gaps), Bezos (working backwards), Paul Graham (do things that don't scale / find the real problem). |
| 6 | Sources | Every skill ends with a **Sources** list from the person's own words (talks, letters, essays). No made-up quotes. |
| 7 | Language | Skill files in **English**. Claude replies in the user's language. |
| 8 | Add-on, not a narrower Claude | The skill **adds** the giant's method on top of Claude's normal thinking. It never removes what Claude would normally say. |
| 9 | Install | **Plugin only**, like [mattpocock/skills](https://github.com/mattpocock/skills). Plugin name `giants`, so commands look like `/giants:elon-musk`. |
| 10 | Seeing under the hood | (a) README table: person, method, steps, when to use. (b) Each run opens with one line naming the method and its steps. No `/giants:list` command. |
| 11 | Skill file sections | When to use, When NOT to use, Steps, Output format, When this method fails, Sources. Long quotes and cases go in `references/` (loaded only when needed). |
| 12 | Answer shape | Two parts: **1. The giant's method** (steps applied to the problem). **2. Anything else worth knowing** (risks, facts, better options Claude would normally mention). |
| 13 | Tests | Each giant gets `evals/`: 3 test problems + a checklist (e.g. "listed at least 3 ways the plan fails?"). A script runs each problem with and without the skill via `claude -p` and counts checklist hits. Results saved to a file so anyone can rerun. |
| 14 | Quality judge | **Not in v1.** No blind with/without judge. "Not dumber" is handled by the answer shape in #12. |
| 17 | Grader (added 2026-12-15) | `sonnet` grades each checklist item and gives a one-line reason, saved with the results. `haiku` made visible mistakes on paul-graham. |
| 18 | Length (added 2026-12-15) | Every skill keeps answers under 600 words; cut Part 1 before Part 2. Results report average words per arm. |
| 19 | Harder tests (added 2026-12-15) | 8 problems per giant (one a deliberate poor fit), 3 repeats per arm, 6 shared general items marked `general: true`. Results show mean and lowest-highest repeat. |
| 20 | Rules check (added 2026-12-15) | `scripts/check_skills.py` enforces the skill rules; GitHub runs it on every PR. |
| 21 | Field log (added 2026-12-15) | Real uses go in `docs/field-log.md`, reviewed weekly. |
| 15 | Router | **Not in v1.** No `/giants:ask`. Revisit if the lineup grows. |
| 16 | License | Keep **Apache-2.0**. |

## Repo layout

```
.claude-plugin/
  plugin.json          # name: "giants", lists the skills
  marketplace.json     # so people can /plugin marketplace add this repo
skills/
  elon-musk/
    SKILL.md
    references/sources.md
  charlie-munger/ ...
evals/
  elon-musk.json       # 3 problems + checklist
  results/             # saved run outputs
scripts/
  run_evals.py         # with vs without skill, counts checklist hits
  check_skills.py      # rules check, run by .github/workflows/check.yml
README.md              # install steps + the lineup table
```

Install, once built:

```
/plugin marketplace add Giorno-Giovanna-Dio/Giants-Skills
/plugin install giants@giants
```

## Build order

1. **Elon Musk end to end**: skill, sources, evals, script, saved results. Fix the format here.
2. Copy the pattern to Munger, Feynman, Bezos, Paul Graham.
3. README table and install instructions.

## Research: what already exists

Checked on 2026-12-15 by reading the actual skill files, not just READMEs.

- **[alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill)** (~40.5k stars). A skill that generates "think like X" skills. Its Munger/Musk/Feynman/Jobs skills are first-person role-play with cited sources and a "when it fails" line per model. Its own blind test found the skill helped on tasks (~4 points) but **tied** plain Claude on held-back facts.
  - Copy: citations, "when it fails", testing against no-skill.
  - Avoid: role-play voice, long files that repeat what Claude knows.
- **[tjboudreaux/cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills)** (~1.8k stars). 28 short procedures named by method (`thinking-inversion`), ~50 lines each, with When NOT to use, a structured output and per-skill evals. Only runs when typed.
  - Copy: short, structured steps; When NOT to use; typed-only.
- **[nicepkg/auto-company](https://github.com/nicepkg/auto-company)**. Famous people as subagents, persona style, no sources. Example of what to avoid.

**Our gap:** named after the person (memorable) + a short, testable procedure (useful) + sources (trustworthy) + add-on answer shape (never worse than plain Claude).

Claude Code docs ([skills](https://code.claude.com/docs/en/skills)): plugin skills are namespaced as `/plugin-name:skill-name`.
