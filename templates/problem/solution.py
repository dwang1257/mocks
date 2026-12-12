"""
{{TITLE}}: YOUR SOLUTION GOES HERE.

Read README.md first. Then:
    python run.py test {{SLUG}} --part 1
    python problems/{{SLUG}}/solution.py      # your own cases (bottom of file)
"""

# ---------------------------------------------------------------------------
# Interview notes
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


def part1(x):
    """Part 1: rename this function and match its signature to the README."""
    raise NotImplementedError("Part 1 not implemented yet")


# ---------------------------------------------------------------------------
# Scratch space: (function, input, expected)
# ---------------------------------------------------------------------------
MY_CASES = [
    # (part1, "input", "expected"),
]


if __name__ == "__main__":
    passed = 0
    for fn, given, expected in MY_CASES:
        try:
            got = fn(given)
        except Exception as exc:
            got = f"{type(exc).__name__}: {exc}"
        ok = got == expected
        passed += ok
        print(f"[{'PASS' if ok else 'FAIL'}] {fn.__name__}({given!r}) -> {got!r} (expected {expected!r})")
    print(f"\n{passed}/{len(MY_CASES)} of your cases passed")
