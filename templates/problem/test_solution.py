"""
Official tests for {{TITLE}}.

Conventions the runner relies on:
  * Test classes named TestPart<N>... are selected by `python run.py test {{SLUG}} --part N`
    (e.g. TestPart1, TestPart1Stress).
  * A class named TestRules always runs.
"""

import unittest

from . import solution as sol


class CaseTable(unittest.TestCase):
    """Run a list of (input, expected) pairs as subtests against sol.<func_name>."""

    func_name = ""
    probe_input = None  # set to any valid input so an unimplemented stub is skipped, not failed

    def setUp(self):
        if self.probe_input is None:
            return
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


PART1_CASES = {
    "basic": [
        # ("input", "expected"),
    ],
}


class TestPart1(CaseTable):
    func_name = "part1"

    def test_basic(self):
        self.check(PART1_CASES["basic"])


if __name__ == "__main__":
    unittest.main()
