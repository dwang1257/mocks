# Expression Sum (String Calculator)

| Difficulty | Suggested time | Topics |
|---|---|---|
| Medium → Hard (3 parts) | 45 minutes | strings, parsing, stacks, operator precedence |

You are given a string that contains numbers and arithmetic operators. Write
functions that **evaluate the expression and return its integer result**.

The problem comes in three parts, the way an interviewer would extend it once
you finish each one. Solve Part 1 first, get its tests passing, then move on.
Each part has its own function in `solution.py`. Once a later part works, you
may reuse it in the earlier functions.

## Rules that apply to every part

- **Do not** use `eval()`, `exec()`, `ast`, `compile()`, or any expression-parsing
  library. Parse the string yourself.
- The input is always a **valid** expression. You don't need to detect errors.
- Numbers are non-negative integer literals made of one or more digits
  (`0`–`9`). They can be multi-digit (`123`) and can have leading zeros (`007` is 7).
- Spaces (`' '`) can appear anywhere between tokens, including at the start or
  end, and in any number. Spaces never appear inside a number.
- Return a Python `int`.
- Target **O(n)** time, where `n = len(s)`.

---

## Part 1: Addition and subtraction

```python
def evaluate_add_sub(s: str) -> int
```

`s` contains only digits, `'+'`, `'-'`, and `' '`.

- `+` and `-` are **binary** operators only. The expression always starts with
  a number, and every operator sits between two numbers.
- Operators are evaluated left to right.

**Examples**

| Input | Output | Why |
|---|---|---|
| `"1 + 1"` | `2` | |
| `" 2-1 + 2 "` | `3` | |
| `"3 - 10"` | `-7` | The result can be negative. |
| `"10 - 2 - 3"` | `5` | Left to right: `(10 - 2) - 3` |
| `"42"` | `42` | A single number is a valid expression. |

**Constraints:** `1 <= len(s) <= 3 * 10^5`

---

## Part 2: Parentheses and unary minus

```python
def evaluate_with_parens(s: str) -> int
```

`s` can now also contain `'('` and `')'`.

- Parentheses group sub-expressions as usual and are always balanced.
- `'-'` can now also be a **unary** minus (negation), but **only** at the very
  start of the expression or right after a `'('`.
  For example `"-5"`, `"-(2 + 3)"`, and `"1 - (-2)"` are valid.
  `"1 - -2"` and `"--5"` will never appear.
- `'+'` is never unary. `"+5"` and `"(+5)"` will never appear.
- There is no `*` or `/` yet.

**Examples**

| Input | Output |
|---|---|
| `"(1+(4+5+2)-3)+(6+8)"` | `23` |
| `"2 - (5 - 6)"` | `3` |
| `"-(2 + 3)"` | `-5` |
| `"1 - (-2)"` | `3` |
| `"1 - (2 - (3 - 4))"` | `-2` |

**Constraints**

- `1 <= len(s) <= 3 * 10^5`
- Parentheses can be nested up to **2,000** levels deep.

---

## Part 3: Multiplication and division

```python
def evaluate(s: str) -> int
```

`s` can now contain any of: digits, `'+'`, `'-'`, `'*'`, `'/'`, `'('`, `')'`, `' '`.

- Use normal precedence: `*` and `/` bind tighter than `+` and `-`. Parentheses
  override precedence.
- Operators with the same precedence are evaluated **left to right**
  (`2 * 3 / 4` is `(2 * 3) / 4`, which is `1`, not `2 * (3 / 4)`, which is `0`).
- `/` is integer division that **truncates toward zero**:
  `7 / 2 == 3` and `-7 / 2 == -3`. (Careful: Python's `//` does not do this for negatives.)
- Division by zero never happens, including inside parentheses.
- The unary-minus rules from Part 2 still apply: only at the start of the expression or
  right after `'('`. `"2 * -3"` will never appear. `"2 * (-3)"` can.

**Examples**

| Input | Output | Why |
|---|---|---|
| `"3+2*2"` | `7` | `*` before `+` |
| `" 3/2 "` | `1` | |
| `" 3+5 / 2 "` | `5` | |
| `"2*(5+5*2)/3+(6/2+8)"` | `21` | |
| `"(0 - 7) / 2"` | `-3` | Truncates toward zero, not floor (-4) |

**Constraints**

- `1 <= len(s) <= 3 * 10^5`
- Parentheses can be nested up to **2,000** levels deep.

---

## Follow-up discussion questions

Interviewers often ask these after the code works. Prepare an answer for each.

1. What are the time and space complexity of each part? What drives the space usage?
2. Python's default recursion limit is 1000. How does your solution handle
   nesting 2,000 levels deep? What would you change if nesting could be 10^6 deep?
3. How would you add support for exponentiation (`^`), which is
   **right**-associative and binds tighter than `*`?
4. How would you report a helpful error for malformed input such as `"1 + "`,
   `"(2"`, or `"3 4"`?
5. How would you support variables, for example `evaluate("x * 2 + y", {"x": 3, "y": 1})`?
6. How would you support decimal numbers such as `"1.5 * 2"`?

---

## Workflow

```bash
python run.py start expression_sum             # show this problem and start the timer
python run.py test  expression_sum             # run all official tests
python run.py test  expression_sum --part 1    # only Part 1 tests
python problems/expression_sum/solution.py     # run YOUR scratch cases at the bottom of solution.py
```

If you get stuck, there are tiered hints in `HINTS.md`. Try for at least 10 minutes first.
