# Hints: Expression Sum

> These are spoilers, ordered from vague to specific. Read one, think, and
> try again before you read the next one. None of them contain code.

## Part 1

<details><summary>Hint 1</summary>

You don't need to build a list of tokens first. A single left-to-right pass
over the characters is enough.

</details>

<details><summary>Hint 2</summary>

A number can span several characters. How do you know when you have reached
the end of one?

</details>

<details><summary>Hint 3</summary>

Think of `a - b + c` as `(+a) + (-b) + (+c)`. Each number arrives with a sign.

</details>

## Part 2

<details><summary>Hint 1</summary>

When you reach `(`, you have to put aside the work you have done so far and
start evaluating a new, smaller expression. When you reach `)`, you combine the
two.

</details>

<details><summary>Hint 2</summary>

What exactly do you need to remember about the "outside" when you enter a
pair of parentheses? It is less than you might think.

</details>

<details><summary>Hint 3</summary>

Recursion works, but check the nesting-depth constraint against Python's
recursion limit. Any recursion can be rewritten with an explicit stack.

</details>

<details><summary>Hint 4</summary>

Under the Part 2 rules, how is a unary minus different from `0 - (...)`?

</details>

## Part 3

<details><summary>Hint 1</summary>

When you see `+` or `-`, you can't always apply the previous operator right
away, because a `*` or `/` might come next and need that number first.

</details>

<details><summary>Hint 2</summary>

Consider delaying each additive term until you know it is finished. What
happens to the most recent term when the next operator is `*` or `/`?

</details>

<details><summary>Hint 3</summary>

Truncating toward zero is the same as dividing the absolute values and then
fixing the sign. `int(a / b)` also looks right, but it goes through a float.
When does that give a wrong answer?

</details>

<details><summary>Hint 4</summary>

A general approach is to keep two stacks, one for numbers and one for
operators (the "shunting-yard" family of algorithms). A smaller approach
extends your Part 2 solution by remembering one extra piece of state for each
level of parentheses.

</details>
