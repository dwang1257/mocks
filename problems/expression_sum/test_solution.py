"""
Official tests for Expression Sum. Don't edit these; put your own cases in solution.py.

Run from the repo root:
    python run.py test expression_sum            # everything
    python run.py test expression_sum --part 2   # one part
    python -m pytest problems/expression_sum     # also works if you have pytest
"""

import io
import re
import time
import tokenize
import unittest
from pathlib import Path

from . import solution as sol

# Generous wall-clock budget for the large inputs. An O(n) solution takes well
# under a second. Something like O(n^2) string slicing will blow past this.
PERF_BUDGET_SECONDS = 5.0
DEEP = 2000  # nesting depth from the README constraints (above Python's default recursion limit)


class CaseTable(unittest.TestCase):
    """Helper: run a list of (input, expected) pairs as subtests."""

    func_name = ""
    probe_input = "1"  # any valid input; used to detect a not-yet-implemented stub

    def setUp(self):
        # A part whose function still raises NotImplementedError is skipped, not failed.
        try:
            getattr(sol, self.func_name)(self.probe_input)
        except NotImplementedError:
            self.skipTest(f"{self.func_name} not implemented yet")
        except Exception:
            pass  # a real bug; let the test itself report it

    def check(self, cases):
        fn = getattr(sol, self.func_name)
        for given, expected in cases:
            with self.subTest(input=given):
                self.assertEqual(fn(given), expected, f"{self.func_name}({given!r})")

    def check_fast(self, given, expected):
        fn = getattr(sol, self.func_name)
        start = time.perf_counter()
        got = fn(given)
        elapsed = time.perf_counter() - start
        self.assertEqual(got, expected, f"{self.func_name}(<{len(given):,} chars>)")
        self.assertLess(elapsed, PERF_BUDGET_SECONDS, f"took {elapsed:.2f}s on {len(given):,} chars")


# ---------------------------------------------------------------------------
# Shared case tables (later parts must still pass earlier parts' cases)
# ---------------------------------------------------------------------------
PART1_CASES = {
    "single_numbers": [
        ("0", 0),
        ("7", 7),
        ("42", 42),
        ("1000000", 1000000),
        ("007", 7),
    ],
    "basic": [
        ("1+1", 2),
        ("1 + 2", 3),
        ("10 - 3", 7),
        ("5-5", 0),
        ("100+200-50", 250),
    ],
    "negative_results": [
        ("3-10", -7),
        ("0 - 1", -1),
        ("1 - 2 - 3", -4),
    ],
    "left_to_right": [
        ("1-1-1", -1),
        ("10 - 2 - 3", 5),
        ("1-2+3-4+5", 3),
        ("20 - 5 + 5", 20),
    ],
    "whitespace": [
        (" 2-1 + 2 ", 3),
        ("   12   +   34   ", 46),
        ("  9", 9),
        ("9  ", 9),
        ("1+ 2 -3", 0),
    ],
    "big_numbers": [
        ("1000000000 + 1000000000", 2000000000),
        ("2147483647 - 2147483647", 0),
        ("99999999999999999999 + 1", 100000000000000000000),
    ],
}

PART2_CASES = {
    "simple_parens": [
        ("(1)", 1),
        ("((((7))))", 7),
        ("(1+2)", 3),
        ("(12) - (3) + (0)", 9),
        ("( 3 )", 3),
    ],
    "nested": [
        ("(1+(4+5+2)-3)+(6+8)", 23),
        ("2-(5-6)", 3),
        ("1 - (2 - (3 - 4))", -2),
        ("10 - (2 + 3) - (4 - 1)", 2),
        ("((1+2)-(3-4))-((5)-(6+7))", 12),
        ("1-(2+3-(4+(5-(1-(2+4-(5+6))))))", -1),
    ],
    "unary_minus": [
        ("-5", -5),
        ("-(2+3)", -5),
        ("- (3 + (4 + 5))", -12),
        ("1-(-2)", 3),
        ("1-(     -2)", 3),
        ("(-1)", -1),
        ("-(-(-(1)))", -1),
        ("-(0)", 0),
        ("-0", 0),
        ("(-3)+(-4)", -7),
        ("-(1-2)", 1),
        ("2-(-(3-(-4)))", 9),
    ],
}

PART3_CASES = {
    "precedence": [
        ("3+2*2", 7),
        ("2*2+3", 7),
        (" 3+5 / 2 ", 5),
        ("1+2*3-4/2", 5),
        ("1 - 2 * 3", -5),
        ("6-4/2", 4),
        ("14-3/2", 13),
        ("1-1*1", 0),
    ],
    "left_to_right_same_precedence": [
        ("2*3*4", 24),
        ("100/10/2", 5),
        ("2*3/4", 1),
        ("8/2*4", 16),
        ("1000000*1000/1000", 1000000),
    ],
    "division_truncates_toward_zero": [
        (" 3/2 ", 1),
        ("5/7", 0),
        ("0/5", 0),
        ("7/(-2)", -3),
        ("(0-7)/2", -3),
        ("-7/2", -3),
        ("-(7)/2", -3),
        ("(-6)/4", -1),
        ("-(2*3)/4", -1),
        ("(1-11)/3*3", -9),
        ("(1-10)/3*3", -9),
        ("(-1)/3", 0),
        ("1 - 7/(0-2)", 4),
    ],
    "parens_change_precedence": [
        ("(1+2)*(3+4)", 21),
        ("2*(3+4)*5", 70),
        ("10/(2+3)", 2),
        ("2*(5+5*2)/3+(6/2+8)", 21),
        ("(2+6* 3+5- (3*14/7+2)*5)+3", -12),
        ("((2))*((3))", 6),
        ("-(3*(2+1)) + 10", 1),
    ],
    "big_numbers": [
        ("99999999999999999999 / 3", 33333333333333333333),
        ("123456789123456789 * 1000 / 1000", 123456789123456789),
        ("-(99999999999999999999) / 2", -49999999999999999999),
    ],
}


def _flatten(*tables):
    return [case for table in tables for cases in table.values() for case in cases]


# ---------------------------------------------------------------------------
# Rules (always run)
# ---------------------------------------------------------------------------
class TestRules(unittest.TestCase):
    def test_no_eval_or_parsing_shortcuts(self):
        source = Path(sol.__file__).read_text()
        # keep only real code tokens (drop comments and strings/docstrings)
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        code = " ".join(t.string for t in tokens if t.type in (tokenize.NAME, tokenize.OP))
        banned = [r"\beval\s*\(", r"\bexec\s*\(", r"\bcompile\s*\(", r"\bimport\s+ast\b", r"\bfrom\s+ast\b"]
        for pattern in banned:
            with self.subTest(pattern=pattern):
                self.assertIsNone(re.search(pattern, code), f"solution.py must not use {pattern!r}")


# ---------------------------------------------------------------------------
# Part 1: evaluate_add_sub
# ---------------------------------------------------------------------------
class TestPart1(CaseTable):
    func_name = "evaluate_add_sub"

    def test_single_numbers(self):
        self.check(PART1_CASES["single_numbers"])

    def test_basic(self):
        self.check(PART1_CASES["basic"])

    def test_negative_results(self):
        self.check(PART1_CASES["negative_results"])

    def test_left_to_right(self):
        self.check(PART1_CASES["left_to_right"])

    def test_whitespace(self):
        self.check(PART1_CASES["whitespace"])

    def test_big_numbers(self):
        self.check(PART1_CASES["big_numbers"])

    def test_returns_int(self):
        self.assertIs(type(sol.evaluate_add_sub("1 + 2")), int)


class TestPart1Stress(CaseTable):
    func_name = "evaluate_add_sub"

    def test_many_terms(self):
        self.check_fast("+".join(["1"] * 100_000), 100_000)

    def test_many_subtractions(self):
        self.check_fast("100000" + "-1" * 99_999, 1)

    def test_long_alternating_with_spaces(self):
        n = 30_000
        s = " + ".join(f"{i} - {i}" for i in range(n))
        self.check_fast(s, 0)


# ---------------------------------------------------------------------------
# Part 2: evaluate_with_parens
# ---------------------------------------------------------------------------
class TestPart2(CaseTable):
    func_name = "evaluate_with_parens"

    def test_still_passes_part1(self):
        self.check(_flatten(PART1_CASES))

    def test_simple_parens(self):
        self.check(PART2_CASES["simple_parens"])

    def test_nested(self):
        self.check(PART2_CASES["nested"])

    def test_unary_minus(self):
        self.check(PART2_CASES["unary_minus"])


class TestPart2Stress(CaseTable):
    func_name = "evaluate_with_parens"

    def test_deep_nesting(self):
        self.check_fast("(" * DEEP + "1" + ")" * DEEP, 1)

    def test_deep_unary_minus_chain(self):
        depth = DEEP + 1  # odd number of negations
        self.check_fast("-(" * depth + "1" + ")" * depth, -1)

    def test_deep_right_nested_subtraction(self):
        # 1-(1-(1-(...-(1)...)))  with DEEP+1 ones -> 1 if odd count, 0 if even
        s = "1-(" * DEEP + "1" + ")" * DEEP
        self.check_fast(s, 1 if (DEEP + 1) % 2 else 0)

    def test_many_flat_groups(self):
        n = 30_000
        self.check_fast("+".join(["(1-(2-3))"] * n), 2 * n)


# ---------------------------------------------------------------------------
# Part 3: evaluate
# ---------------------------------------------------------------------------
class TestPart3(CaseTable):
    func_name = "evaluate"

    def test_still_passes_part1_and_part2(self):
        self.check(_flatten(PART1_CASES, PART2_CASES))

    def test_precedence(self):
        self.check(PART3_CASES["precedence"])

    def test_left_to_right_same_precedence(self):
        self.check(PART3_CASES["left_to_right_same_precedence"])

    def test_division_truncates_toward_zero(self):
        self.check(PART3_CASES["division_truncates_toward_zero"])

    def test_parens_change_precedence(self):
        self.check(PART3_CASES["parens_change_precedence"])

    def test_big_numbers(self):
        self.check(PART3_CASES["big_numbers"])


class TestPart3Stress(CaseTable):
    func_name = "evaluate"

    def test_deep_nesting_with_multiplication(self):
        self.check_fast("2*(" * 60 + "1" + ")" * 60, 2**60)

    def test_deep_nesting(self):
        self.check_fast("(" * DEEP + "6/4" + ")" * DEEP, 1)

    def test_deep_unary_minus_and_division(self):
        depth = DEEP + 1
        self.check_fast("-(" * depth + "7" + ")" * depth + "/2", -3)

    def test_long_mixed_expression(self):
        n = 30_000
        self.check_fast("+".join(["2*3-8/3"] * n), 4 * n)

    def test_long_product_chain(self):
        self.check_fast("1" + "*1" * 100_000 + "+1", 2)


if __name__ == "__main__":
    unittest.main()
