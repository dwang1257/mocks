# Mock Interviews

A Python workspace for timed coding-interview practice. Each problem
has a full problem statement, official tests, hints you can open one at a time, and a
blank solution file to write your answer in. It uses only the standard library, so
there's nothing to install.

## Quick start

```bash
python run.py list                              # see all problems
python run.py start expression_sum              # read the problem, start the clock
#   ...write your code in problems/expression_sum/solution.py...
python run.py test expression_sum --part 1      # test one part at a time
python run.py test expression_sum               # run every test
python problems/expression_sum/solution.py      # run your own scratch cases
```

You can shorten a problem name to any unique prefix: `python run.py test expr`.

The test output ends with a scoreboard. Parts you haven't started are shown as
paused rather than failed, so you can work through them one at a time:

```
Scoreboard
  ✅ TestPart1              7/7
  ✅ TestPart1Stress        3/3
  🟡 TestPart2              3/4
  ❌ TestPart2Stress        0/4
  ⏸️  TestPart3              not implemented yet
  ⏸️  TestPart3Stress        not implemented yet
  ✅ TestRules              1/1

Elapsed: 23m 10s / 45m budget
```

## Problems

| Problem | Difficulty | Time | Topics |
|---|---|---|---|
| [expression_sum](problems/expression_sum/README.md) | Medium-Hard | 45m | strings, parsing, stack, operator precedence |

## Layout

```
run.py                      runner: list / start / show / test / reset / new
problems/
  <slug>/
    README.md               full problem statement (parts, rules, examples, constraints, follow-ups)
    HINTS.md                tiered spoiler hints, no code
    problem.json            metadata: title, difficulty, minutes, topics, parts
    solution.py             YOUR code: function stubs + notes + scratch test cases
    test_solution.py        official tests (don't edit)
templates/problem/          what `run.py new` copies
```

## Adding a new problem

```bash
python run.py new lru_cache --title "LRU Cache" --difficulty Medium --minutes 40
```

This creates `problems/lru_cache/` from the template. Then:

1. Write the full problem statement in `README.md`.
2. Put function stubs in `solution.py` that `raise NotImplementedError`.
3. Write tests in `test_solution.py` following the conventions below.
4. Fill in `problem.json` (topics, parts), and add a row to the table above.
5. Check the tests against a correct solution kept **outside** the repo, then commit
   only the stub.

### Test conventions the runner relies on

- **`TestPart<N>...` classes** make up Part N. `--part 2` runs `TestPart2`,
  `TestPart2Stress`, and so on.
- **`TestRules`** always runs. Use it for checks like "no `eval()`" or "no `sorted()`".
- **`CaseTable`** (in the template) runs `(input, expected)` tables as subtests,
  so a failure shows the exact input. Set `func_name` to the function under test
  and `probe_input` to any valid input. A stub that still raises
  `NotImplementedError` is then skipped instead of failing.
- Keep the case tables at module level so later parts can re-run earlier parts'
  cases as regression tests.

## Practising a problem again

Your solution is in `solution.py`. To start a problem over, save your attempt
somewhere else first, then restore the blank stub from git:

```bash
git checkout -- problems/expression_sum/solution.py
```

```bash
python run.py reset expression_sum
```

Or keep each attempt on its own branch: `git checkout -b attempt/expression_sum-1`.
