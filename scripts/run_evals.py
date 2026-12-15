#!/usr/bin/env python3
"""Run a giant's evals: each problem with and without the skill, then grade both
answers against the same checklist and save everything to evals/results/.

Usage: python3 scripts/run_evals.py elon-musk [--model sonnet] [--grader haiku]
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
        "the answer clearly does it.\n\n"
        f"PROBLEM:\n{problem}\n\nANSWER:\n{answer}\n\nCHECKLIST:\n{items}\n\n"
        'Reply with only a JSON object mapping each item id to true or false, e.g. {"deletes": true}.'
    )
    raw = claude(prompt, model)
    raw = raw[raw.find("{"): raw.rfind("}") + 1]
    marks = json.loads(raw)
    return {c["id"]: bool(marks.get(c["id"], False)) for c in checklist}


def run_one(spec, problem, arm, args):
    prompt = problem["prompt"]
    if arm == "skill":
        prompt = f"/giants:{spec['skill']} {prompt}"
    answer = claude(prompt, args.model, plugin=(arm == "skill"))
    marks = grade(answer, problem["prompt"], spec["checklist"], args.grader)
    return {"problem": problem["id"], "arm": arm, "answer": answer, "marks": marks, "score": sum(marks.values())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skill")
    ap.add_argument("--model", default="sonnet", help="model that answers")
    ap.add_argument("--grader", default="haiku", help="model that grades the checklist")
    args = ap.parse_args()

    spec = json.loads((ROOT / "evals" / f"{args.skill}.json").read_text())
    jobs = [(p, arm) for p in spec["problems"] for arm in ("baseline", "skill")]
    with ThreadPoolExecutor(max_workers=6) as pool:
        runs = list(pool.map(lambda j: run_one(spec, j[0], j[1], args), jobs))

    n = len(spec["checklist"])
    stamp = datetime.date.today().isoformat()
    lines = [
        f"# {args.skill} eval, {stamp}",
        "",
        f"Answer model: `{args.model}`. Grader: `{args.grader}`. Checklist: {n} items per problem.",
        "",
        "| Problem | Without skill | With skill |",
        "|---|---|---|",
    ]
    totals = {"baseline": 0, "skill": 0}
    for p in spec["problems"]:
        row = {r["arm"]: r["score"] for r in runs if r["problem"] == p["id"]}
        totals["baseline"] += row["baseline"]
        totals["skill"] += row["skill"]
        lines.append(f"| {p['id']} | {row['baseline']}/{n} | {row['skill']}/{n} |")
    total_n = n * len(spec["problems"])
    lines.append(f"| **Total** | **{totals['baseline']}/{total_n}** | **{totals['skill']}/{total_n}** |")
    lines += ["", "## Per item (problems passed, out of 3)", "", "| Item | Without | With |", "|---|---|---|"]
    for c in spec["checklist"]:
        b = sum(r["marks"][c["id"]] for r in runs if r["arm"] == "baseline")
        s = sum(r["marks"][c["id"]] for r in runs if r["arm"] == "skill")
        lines.append(f"| {c['id']} | {b} | {s} |")

    out_dir = ROOT / "evals" / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{args.skill}-{stamp}.md").write_text("\n".join(lines) + "\n")
    (out_dir / f"{args.skill}-{stamp}.json").write_text(json.dumps(runs, indent=2, ensure_ascii=False) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
