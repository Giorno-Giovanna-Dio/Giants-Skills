#!/usr/bin/env python3
"""Run a giant's evals: each problem with and without the skill, then grade both
answers against the same checklist and save everything to evals/results/.

Usage: python3 scripts/run_evals.py elon-musk [--repeats 3] [--tag v2] [-j 8]
Needs the `claude` CLI, logged in.
"""
import argparse
import datetime
import json
import pathlib
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent


def claude(prompt, model, plugin=False):
    cmd = ["claude", "-p", "--model", model, "--no-session-persistence"]
    if plugin:
        cmd += ["--plugin-dir", str(ROOT)]
    # Run from an empty folder so neither arm sees this repo's files.
    with tempfile.TemporaryDirectory() as cwd:
        out = subprocess.run(cmd + [prompt], cwd=cwd, capture_output=True, text=True, timeout=900)
    if out.returncode != 0:
        raise RuntimeError(out.stderr or out.stdout)
    return out.stdout.strip()


def grade(answer, problem, checklist, model):
    items = "\n".join(f'- "{c["id"]}": {c["text"]}' for c in checklist)
    prompt = (
        "You are grading an answer against a checklist. Be strict: an item passes only if "
        "the answer clearly does it. Read the whole answer before marking.\n\n"
        f"PROBLEM:\n{problem}\n\nANSWER:\n{answer}\n\nCHECKLIST:\n{items}\n\n"
        "Reply with only a JSON object mapping each item id to "
        '{"pass": true or false, "reason": "<one short sentence pointing to the part of the answer that decides it>"}.'
    )
    raw = claude(prompt, model)
    raw = raw[raw.find("{"): raw.rfind("}") + 1]
    marks = json.loads(raw)
    out = {}
    for c in checklist:
        m = marks.get(c["id"], {})
        out[c["id"]] = {"pass": bool(m.get("pass", False)), "reason": str(m.get("reason", "no reason given"))}
    return out


def run_one(spec, problem, arm, rep, args):
    prompt = problem["prompt"]
    if arm == "skill":
        prompt = f"/giants:{spec['skill']} {prompt}"
    answer = claude(prompt, args.model, plugin=(arm == "skill"))
    marks = grade(answer, problem["prompt"], spec["checklist"], args.grader)
    general = {c["id"] for c in spec["checklist"] if c.get("general")}
    return {
        "problem": problem["id"], "arm": arm, "repeat": rep, "answer": answer,
        "words": len(answer.split()), "marks": marks,
        "score": sum(m["pass"] for m in marks.values()),
        "general": sum(m["pass"] for cid, m in marks.items() if cid in general),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skill")
    ap.add_argument("--model", default="sonnet", help="model that answers")
    ap.add_argument("--grader", default="sonnet", help="model that grades the checklist")
    ap.add_argument("--repeats", type=int, default=1, help="times to run every problem in each arm")
    ap.add_argument("-j", "--jobs", type=int, default=6, help="runs at once")
    ap.add_argument("--tag", default="", help="label added to the results file name, e.g. v2")
    ap.add_argument("--only", default="", help="comma-separated problem ids, for a quick smoke test")
    args = ap.parse_args()

    spec = json.loads((ROOT / "evals" / f"{args.skill}.json").read_text())
    if args.only:
        keep = set(args.only.split(","))
        spec["problems"] = [p for p in spec["problems"] if p["id"] in keep]
    jobs = [(p, arm, rep) for rep in range(args.repeats) for p in spec["problems"] for arm in ("baseline", "skill")]

    def safe(job):
        try:
            return run_one(spec, *job, args)
        except Exception as e:  # noqa: BLE001  one failed call shouldn't sink the whole run
            return {"problem": job[0]["id"], "arm": job[1], "repeat": job[2], "error": str(e)[:300]}

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        runs = list(pool.map(safe, jobs))
    errors = [r for r in runs if "error" in r]
    runs = [r for r in runs if "error" not in r]

    checklist = spec["checklist"]
    n, ng = len(checklist), sum(1 for c in checklist if c.get("general"))
    np_ = len(spec["problems"])
    label = {"baseline": "without", "skill": "with"}

    def mean(xs):
        return sum(xs) / len(xs) if xs else 0.0

    def per_repeat(arm, key):
        # total over all problems for each repeat, so we can see run-to-run spread
        return [sum(r[key] for r in runs if r["arm"] == arm and r["repeat"] == k) for k in range(args.repeats)]

    stamp = datetime.date.today().isoformat() + (f"-{args.tag}" if args.tag else "")
    lines = [
        f"# {args.skill} eval, {stamp}",
        "",
        f"Answer model: `{args.model}`. Grader: `{args.grader}`. {np_} problems, {args.repeats} repeat(s) per arm, "
        f"{n} checklist items ({ng} general). Failed calls: {len(errors)}.",
        "",
        "## Totals (mean over repeats, with the lowest and highest repeat)",
        "",
        "| Score | Without skill | With skill |",
        "|---|---|---|",
    ]
    for key, out_of, name in (("score", n * np_, "All items"), ("general", ng * np_, "General items")):
        cells = []
        for arm in ("baseline", "skill"):
            xs = per_repeat(arm, key)
            cells.append(f"{mean(xs):.1f}/{out_of} ({min(xs)}-{max(xs)})")
        lines.append(f"| {name} | {cells[0]} | {cells[1]} |")

    lines += ["", "## Per problem (mean score over repeats)", "", "| Problem | Without | With | General without | General with |", "|---|---|---|---|---|"]
    for p in spec["problems"]:
        row = []
        for key in ("score", "general"):
            for arm in ("baseline", "skill"):
                row.append(f"{mean([r[key] for r in runs if r['problem'] == p['id'] and r['arm'] == arm]):.1f}")
        lines.append(f"| {p['id']} | {row[0]}/{n} | {row[1]}/{n} | {row[2]}/{ng} | {row[3]}/{ng} |")

    lines += ["", "## Per item (share of runs passed)", "", "| Item | General? | Without | With |", "|---|---|---|---|"]
    for c in checklist:
        rates = []
        for arm in ("baseline", "skill"):
            xs = [r["marks"][c["id"]]["pass"] for r in runs if r["arm"] == arm]
            rates.append(f"{100 * mean(xs):.0f}%")
        lines.append(f"| {c['id']} | {'yes' if c.get('general') else ''} | {rates[0]} | {rates[1]} |")

    b = round(mean([r["words"] for r in runs if r["arm"] == "baseline"]))
    s = round(mean([r["words"] for r in runs if r["arm"] == "skill"]))
    over = sum(1 for r in runs if r["arm"] == "skill" and r["words"] > 600)
    skill_runs = sum(1 for r in runs if r["arm"] == "skill")
    lines += ["", "## Length", "", f"Average words: {b} without, {s} with ({s / max(b, 1):.1f}x). "
              f"Skill answers over 600 words: {over} of {skill_runs}."]

    general = {c["id"] for c in checklist if c.get("general")}
    lines += ["", "## Failed general marks, with the grader's reason", "",
              "Method items are left out here: plain Claude is expected to miss them.", ""]
    fails = [(r, cid, m) for r in runs for cid, m in r["marks"].items() if not m["pass"] and cid in general]
    if not fails:
        lines.append("None.")
    for r, cid, m in sorted(fails, key=lambda f: (f[0]["arm"], f[0]["problem"], f[1])):
        lines.append(f"- **{r['problem']} / {label[r['arm']]} / run {r['repeat'] + 1} / {cid}**: {m['reason']}")
    if errors:
        lines += ["", "## Failed calls", ""] + [f"- {e['problem']} / {label[e['arm']]} / run {e['repeat'] + 1}: {e['error']}" for e in errors]

    out_dir = ROOT / "evals" / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{args.skill}-{stamp}.md").write_text("\n".join(lines) + "\n")
    (out_dir / f"{args.skill}-{stamp}.json").write_text(json.dumps(runs + errors, indent=2, ensure_ascii=False) + "\n")
    print("\n".join(lines[:12]))


if __name__ == "__main__":
    main()
