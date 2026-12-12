"""
Expression Sum (String Calculator): YOUR SOLUTION GOES HERE.

Read README.md first. Then:
    python run.py test expression_sum --part 1      # official tests for one part
    python run.py test expression_sum               # all official tests
    python problems/expression_sum/solution.py      # your own cases (bottom of file)

Don't use eval(), exec(), ast, compile() or a parsing library.
"""

# ---------------------------------------------------------------------------
# Interview notes: fill these in as you go, the way you'd say them out loud
# ---------------------------------------------------------------------------
# Clarifying questions I'd ask:
#
# Approach:
#
# Time complexity:
# Space complexity:
#
# Edge cases I considered:
#


def evaluate_add_sub(s: str) -> int:
    """Part 1: evaluate an expression containing digits, '+', '-', and spaces."""
    raise NotImplementedError("Part 1 not implemented yet")


def evaluate_with_parens(s: str) -> int:
    """Part 2: Part 1 plus parentheses and unary minus (at start or after '(')."""
    raise NotImplementedError("Part 2 not implemented yet")


def evaluate(s: str) -> int:
    """Part 3: Part 2 plus '*' and '/' (integer division truncating toward zero)."""
    raise NotImplementedError("Part 3 not implemented yet")


# ---------------------------------------------------------------------------
# Scratch space: your own test cases.
# Add (function, input, expected) tuples. Run:  python problems/expression_sum/solution.py
# ---------------------------------------------------------------------------
MY_CASES = [
    (evaluate_add_sub, "1 + 1", 2),
    # (evaluate_with_parens, "-(1 + 2)", -3),
    # (evaluate, "2 + 3 * 4", 14),
]


if __name__ == "__main__":
    passed = 0
    for fn, given, expected in MY_CASES:
        try:
            got = fn(given)
        except Exception as exc:  # show the error and keep running the other cases
            got = f"{type(exc).__name__}: {exc}"
        ok = got == expected
        passed += ok
        print(f"[{'PASS' if ok else 'FAIL'}] {fn.__name__}({given!r}) -> {got!r} (expected {expected!r})")
    print(f"\n{passed}/{len(MY_CASES)} of your cases passed")
