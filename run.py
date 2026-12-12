#!/usr/bin/env python3
"""
Mock interview runner. Uses only the standard library.

    python run.py list                          list every problem
    python run.py start <problem>               print the problem and start the timer
    python run.py show  <problem>               print the problem (no timer)
    python run.py test  <problem> [--part N] [-k NAME]
                                                run the official tests
    python run.py reset <problem>               restart the timer
    python run.py new   <slug> --title "Two Sum" [--difficulty Easy] [--minutes 30]
                                                scaffold a new problem from templates/problem

<problem> can be the full folder name or any unique prefix of it, e.g. "expr".
"""

import argparse
import json
import re
import shutil
import sys
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROBLEMS = ROOT / "problems"
TEMPLATE = ROOT / "templates" / "problem"


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def all_problems():
    return sorted(p for p in PROBLEMS.iterdir() if p.is_dir() and (p / "problem.json").exists())


def find_problem(name):
    problems = all_problems()
    exact = [p for p in problems if p.name == name]
    matches = exact or [p for p in problems if p.name.startswith(name)]
    if len(matches) == 1:
        return matches[0]
    if not matches:
        sys.exit(f"No problem matches {name!r}. Try: python run.py list")
    sys.exit(f"{name!r} is ambiguous: {', '.join(p.name for p in matches)}")


def meta(problem):
    return json.loads((problem / "problem.json").read_text())


def fmt_minutes(seconds):
    return f"{int(seconds // 60)}m {int(seconds % 60):02d}s"


def timer_line(problem):
    stamp = problem / ".started"
    if not stamp.exists():
        return None
    elapsed = time.time() - float(stamp.read_text())
    limit = meta(problem).get("minutes")
    line = f"Elapsed: {fmt_minutes(elapsed)}"
    if limit:
        over = elapsed - limit * 60
        line += f" / {limit}m budget" + (f"  (OVER by {fmt_minutes(over)})" if over > 0 else "")
    return line


def iter_tests(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from iter_tests(item)
        else:
            yield item


# ---------------------------------------------------------------------------
# commands
# ---------------------------------------------------------------------------
def cmd_list(_args):
    rows = [(p.name, meta(p)) for p in all_problems()]
    if not rows:
        print("No problems yet. Create one with: python run.py new <slug> --title '...'")
        return
    width = max(len(name) for name, _ in rows)
    for name, m in rows:
        topics = ", ".join(m.get("topics", []))
        print(f"{name:<{width}}  {m.get('difficulty', '?'):<12} {str(m.get('minutes', '?')) + 'm':<5} {m['title']}  [{topics}]")


def cmd_show(args):
    problem = find_problem(args.problem)
    print((problem / "README.md").read_text())


def cmd_start(args):
    problem = find_problem(args.problem)
    stamp = problem / ".started"
    if stamp.exists() and not args.restart:
        print(f"(Timer already running. Use `python run.py reset {problem.name}` to restart it.)\n")
    else:
        stamp.write_text(str(time.time()))
    print((problem / "README.md").read_text())
    print("-" * 70)
    print(f"Write your code in: {(problem / 'solution.py').relative_to(ROOT)}")
    print(f"Run the tests with: python run.py test {problem.name}")
    print(timer_line(problem))


def cmd_reset(args):
    problem = find_problem(args.problem)
    (problem / ".started").write_text(str(time.time()))
    print(f"Timer restarted for {problem.name}.")


def cmd_test(args):
    problem = find_problem(args.problem)
    sys.path.insert(0, str(ROOT))
    loader = unittest.TestLoader()
    if args.k:
        loader.testNamePatterns = [f"*{args.k}*"]
    suite = loader.loadTestsFromName(f"problems.{problem.name}.test_solution")

    tests = list(iter_tests(suite))
    if args.part:
        # Part N = classes named TestPart<N>... ; TestRules always runs.
        part_re = re.compile(rf"^TestPart{args.part}(?!\d)")
        tests = [t for t in tests if part_re.match(type(t).__name__) or type(t).__name__ == "TestRules"]
    if not tests:
        sys.exit("No tests selected.")

    result = unittest.TextTestRunner(verbosity=args.verbosity).run(unittest.TestSuite(tests))

    # per-class scoreboard
    # subTest failures are reported on a _SubTest wrapper; map them back to their test
    bad = {id(getattr(t, "test_case", t)) for t, _ in result.failures + result.errors}
    skipped = {id(getattr(t, "test_case", t)) for t, _ in result.skipped}
    board = {}
    for t in tests:
        total, ok, skip = board.get(type(t).__name__, (0, 0, 0))
        board[type(t).__name__] = (total + 1, ok + (id(t) not in bad and id(t) not in skipped), skip + (id(t) in skipped))
    print("\nScoreboard")
    for cls, (total, ok, skip) in board.items():
        if skip == total:
            print(f"  ⏸️  {cls:<22} not implemented yet")
            continue
        mark = "✅" if ok == total else ("❌" if ok == 0 else "🟡")
        print(f"  {mark} {cls:<22} {ok}/{total}")
    line = timer_line(problem)
    if line:
        print(f"\n{line}")
    sys.exit(0 if result.wasSuccessful() and not skipped else 1)


def cmd_new(args):
    slug = args.slug
    if not re.fullmatch(r"[a-z][a-z0-9_]*", slug):
        sys.exit("Slug must be a valid Python identifier in snake_case, e.g. two_sum or lru_cache")
    dest = PROBLEMS / slug
    if dest.exists():
        sys.exit(f"{dest.relative_to(ROOT)} already exists")
    shutil.copytree(TEMPLATE, dest, ignore=shutil.ignore_patterns("__pycache__", ".started"))
    values = {
        "{{TITLE}}": args.title,
        "{{SLUG}}": slug,
        "{{DIFFICULTY}}": args.difficulty,
        "{{MINUTES}}": str(args.minutes),
    }
    for f in dest.rglob("*"):
        if f.is_file():
            text = f.read_text()
            for key, val in values.items():
                text = text.replace(key, val)
            f.write_text(text)
    print(f"Created {dest.relative_to(ROOT)}/")
    for f in sorted(dest.iterdir()):
        print(f"  {f.name}")
    print("\nNext: write README.md and test_solution.py, put stubs in solution.py, then run")
    print(f"  python run.py test {slug}")


def main():
    parser = argparse.ArgumentParser(description="Mock interview runner")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="list problems").set_defaults(fn=cmd_list)

    p = sub.add_parser("show", help="print a problem")
    p.add_argument("problem")
    p.set_defaults(fn=cmd_show)

    p = sub.add_parser("start", help="print a problem and start its timer")
    p.add_argument("problem")
    p.add_argument("--restart", action="store_true", help="restart the timer if already running")
    p.set_defaults(fn=cmd_start)

    p = sub.add_parser("reset", help="restart a problem's timer")
    p.add_argument("problem")
    p.set_defaults(fn=cmd_reset)

    p = sub.add_parser("test", help="run a problem's official tests")
    p.add_argument("problem")
    p.add_argument("--part", type=int, help="only run TestPart<N>* classes")
    p.add_argument("-k", help="only run test methods whose name contains this")
    p.add_argument("-v", "--verbosity", type=int, default=2)
    p.set_defaults(fn=cmd_test)

    p = sub.add_parser("new", help="scaffold a new problem")
    p.add_argument("slug", help="snake_case folder name, e.g. two_sum")
    p.add_argument("--title", required=True)
    p.add_argument("--difficulty", default="Medium")
    p.add_argument("--minutes", type=int, default=45)
    p.set_defaults(fn=cmd_new)

    args = parser.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
