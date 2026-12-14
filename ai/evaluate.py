"""Evaluate the assistant on ai/eval_questions.csv.

Run from the project folder:
    python ai/evaluate.py                 all questions
    python ai/evaluate.py --only fees     only categories containing 'fees'
    python ai/evaluate.py --limit 10      first 10 questions
    python ai/evaluate.py --file heldout_questions.csv   a different question file

Each question is checked automatically:
  must_contain      groups separated by ';'  (every group must match); inside a group, alternatives are separated by '|'
  must_not_contain  alternatives separated by '|' (none may appear)
Numbers are compared without commas (10,000 == 10000). Results are saved to ai/eval_results.csv.
Every answered question uses one Gemini request; a pause keeps us under the free-tier per-minute limit.
"""
import argparse
import csv
import json
import os
import re
import statistics
import sys
import time
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
os.environ.setdefault("AI_CACHE", "0")

from ai import rag  # noqa: E402


def norm(text):
    t = (text or "").lower().replace("\u2019", "'").replace("\u2018", "'")
    t = re.sub(r"(?<=\d),(?=\d)", "", t)          # 10,000 -> 10000
    return t


def check(answer, must, must_not):
    """Return a list of problems (empty list = pass)."""
    a = norm(answer)
    problems = []
    for group in [g.strip() for g in (must or "").split(";") if g.strip()]:
        alts = [norm(x).strip() for x in group.split("|") if x.strip()]
        if not any(x in a for x in alts):
            problems.append("missing: " + group)
    for x in [norm(x).strip() for x in (must_not or "").split("|") if x.strip()]:
        if x in a:
            problems.append("should not contain: " + x)
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="eval_questions.csv", help="question file inside ai/ (default eval_questions.csv)")
    ap.add_argument("--only", default="", help="run only categories containing this text")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--pause", type=float, default=4.5, help="seconds to wait after a question that used Gemini")
    args = ap.parse_args()

    with open(os.path.join(HERE, args.file), encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if args.only:
        rows = [r for r in rows if args.only.lower() in r["category"].lower()]
    if args.limit:
        rows = rows[: args.limit]
    if not rows:
        print("No questions selected.")
        return 1

    results, times = [], []
    by_cat = OrderedDict()
    for n, r in enumerate(rows, 1):
        hist = json.loads(r["history_json"]) if r["history_json"].strip() else []
        t0 = time.time()
        ans = rag.answer(r["question"], hist)
        dt = time.time() - t0
        problems = check(ans, r["must_contain"], r["must_not_contain"])
        ok = not problems
        times.append(dt)
        by_cat.setdefault(r["category"], []).append(ok)
        results.append({"id": r["id"], "category": r["category"], "question": r["question"], "passed": "PASS" if ok else "FAIL",
                        "seconds": round(dt, 2), "problems": "; ".join(problems), "expected": r["expected_answer"], "answer": ans})
        print(f"[{n}/{len(rows)}] {'PASS' if ok else 'FAIL'} ({dt:.1f}s) {r['category']}: {r['question'][:60]}")
        if not ok:
            print("      ", "; ".join(problems))
        if dt > 0.3 and n < len(rows):
            time.sleep(args.pause)

    stem = os.path.splitext(os.path.basename(args.file))[0]
    out_path = os.path.join(HERE, "eval_results.csv" if args.file == "eval_questions.csv" else f"{stem}_results.csv")
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        w.writeheader()
        w.writerows(results)

    total = len(results)
    passed = sum(1 for x in results if x["passed"] == "PASS")
    print("\n" + "=" * 70)
    print(f"OVERALL: {passed}/{total} passed = {100 * passed / total:.1f}%")
    print("-" * 70)
    for cat, oks in by_cat.items():
        print(f"{cat:<16} {sum(oks)}/{len(oks)}")
    print("-" * 70)
    ts = sorted(times)
    print(f"Response time: average {statistics.mean(ts):.1f}s, median {statistics.median(ts):.1f}s, "
          f"95th percentile {ts[min(len(ts) - 1, int(0.95 * len(ts)))]:.1f}s, slowest {ts[-1]:.1f}s")
    fails = [x for x in results if x["passed"] == "FAIL"]
    if fails:
        print(f"\n{len(fails)} failed. Open {os.path.basename(out_path)} (inside ai/) to read the full answers.")
    print(f"Saved: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
