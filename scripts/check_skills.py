#!/usr/bin/env python3
"""Check that every giant follows the house rules from docs/plan.md.

Runs in CI on every pull request, and locally with: python3 scripts/check_skills.py
Exits 1 and lists every problem if any rule is broken. No dependencies.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIN_PROBLEMS = 8
MIN_GENERAL_ITEMS = 6

# Text every SKILL.md must contain, and why.
REQUIRED_TEXT = {
    "## When to use": "says when the method fits",
    "## When NOT to use": "says when to fall back to a normal answer",
    "## Steps": "has the method's steps",
    "Open with exactly one line naming the method": "shows the steps up front (see-under-the-hood rule)",
    "**on top of** your normal best answer": "is an add-on, not a replacement",
    "under 600 words": "has the length limit",
    "**Short answer:**": "gives the recommendation before the method (direct-answer fix)",
    "check every number against the others": "checks its own numbers (accuracy fix)",
    "**Part 1:": "has the method part",
    "**Part 2: Anything else worth knowing.**": "keeps what plain Claude would say",
    "**Measure:**": "ends Part 2 with a measure",
    "**First step this week:**": "ends Part 2 with a first step",
    "## When this method fails": "admits where the method breaks",
    "## Sources": "points to its sources",
    "references/sources.md": "links the sources file",
}

errors = []


def err(msg):
    errors.append(msg)


def load_json(path):
    try:
        return json.loads(path.read_text())
    except Exception as e:  # noqa: BLE001
        err(f"{path.relative_to(ROOT)}: not valid JSON ({e})")
        return None


plugin = load_json(ROOT / ".claude-plugin" / "plugin.json") or {}
market = load_json(ROOT / ".claude-plugin" / "marketplace.json") or {}
readme = (ROOT / "README.md").read_text()

if plugin.get("name") != "giants":
    err("plugin.json: name must be 'giants' (so commands are /giants:<person>)")
if not re.fullmatch(r"\d+\.\d+\.\d+", str(plugin.get("version", ""))):
    err("plugin.json: version must look like 1.2.3")
if not any(p.get("name") == "giants" for p in market.get("plugins", [])):
    err("marketplace.json: must list the 'giants' plugin")

listed = {pathlib.PurePosixPath(s).name for s in plugin.get("skills", [])}
on_disk = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
for name in sorted(on_disk - listed):
    err(f"skills/{name}: folder exists but is not listed in plugin.json")
for name in sorted(listed - on_disk):
    err(f"plugin.json lists skills/{name}, but the folder is missing")

for name in sorted(on_disk):
    skill = ROOT / "skills" / name
    md_path = skill / "SKILL.md"
    if not md_path.exists():
        err(f"skills/{name}: missing SKILL.md")
        continue
    md = md_path.read_text()

    front = re.match(r"---\n(.*?)\n---\n", md, re.S)
    if not front:
        err(f"skills/{name}/SKILL.md: missing frontmatter")
    else:
        fm = front.group(1)
        if f"name: {name}\n" not in fm + "\n":
            err(f"skills/{name}/SKILL.md: frontmatter name must be '{name}'")
        if "disable-model-invocation: true" not in fm:
            err(f"skills/{name}/SKILL.md: must set disable-model-invocation: true (runs only when typed)")
        if not re.search(r"^description: \S", fm, re.M):
            err(f"skills/{name}/SKILL.md: needs a description")

    for text, why in REQUIRED_TEXT.items():
        if text not in md:
            err(f"skills/{name}/SKILL.md: missing '{text}' (rule: {why})")

    if not (skill / "references" / "sources.md").exists():
        err(f"skills/{name}: missing references/sources.md")

    if f"`/giants:{name}`" not in readme:
        err(f"README.md: the giants table has no row for /giants:{name}")

    ev_path = ROOT / "evals" / f"{name}.json"
    if not ev_path.exists():
        err(f"evals/{name}.json: missing (every giant needs tests)")
        continue
    ev = load_json(ev_path)
    if not ev:
        continue
    if ev.get("skill") != name:
        err(f"evals/{name}.json: 'skill' must be '{name}'")
    problems = ev.get("problems", [])
    if len(problems) < MIN_PROBLEMS:
        err(f"evals/{name}.json: has {len(problems)} problems, needs at least {MIN_PROBLEMS}")
    ids = [p.get("id") for p in problems]
    if len(ids) != len(set(ids)):
        err(f"evals/{name}.json: problem ids must be unique")
    general = [c for c in ev.get("checklist", []) if c.get("general")]
    if len(general) < MIN_GENERAL_ITEMS:
        err(f"evals/{name}.json: has {len(general)} general checklist items, needs at least {MIN_GENERAL_ITEMS}")

if errors:
    print(f"{len(errors)} problem(s):")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print(f"All {len(on_disk)} giants follow the rules.")
