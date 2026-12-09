# Evaluate Reverse Polish Notation

**NeetCode 150** · Stack · Medium · LeetCode #150

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

An arithmetic expression is written in postfix form: each operator comes *after* its two
operands, so no parentheses are needed. The tokens are integers (possibly negative) and the four
operators `+ - * /`. Compute the integer result. Division drops the fractional part, rounding
toward zero. The input is always a well-formed expression.

```python
def evalRPN(self, tokens: List[str]) -> int
```

**Example:** `tokens = ["6", "2", "-", "3", "*"]` → `12`. In normal notation that is `(6 - 2) * 3`.

## Key idea

When you meet an operator, its operands are the **two most recently produced values** that
haven't been used yet. A stack holds exactly those: numbers go on, an operator takes the top two
off and puts its result back. No need to build a parse tree or rescan the list.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **A stack of values:** start empty.
2. **Pop two operands:** on an operator, pop `b` (right operand) first, then `a` (left operand).
3. **Apply and push:** compute `a op b` and push it. For `/` use `int(a / b)` so it truncates
   toward zero.
4. **Numbers wait:** any other token is a number; push `int(tok)`.
5. **The answer:** at the end exactly one value remains.

## Visual

```mermaid
flowchart TD
    A["Start: empty stack"] --> B["Read next token"]
    B --> C{"Is it an operator?"}
    C -->|"no"| D["Push it as an int"]
    D --> E{"More tokens?"}
    C -->|"yes"| F["Pop b, then pop a"]
    F --> G["Push a op b"]
    G --> E
    E -->|"yes"| B
    E -->|"no"| H["Return the only value on the stack"]
```

Trace for `["6", "2", "-", "3", "*"]`:

| Step | Token | Action | Stack after (bottom → top) |
|---|---|---|---|
| 1 | `6` | push 6 | `[6]` |
| 2 | `2` | push 2 | `[6, 2]` |
| 3 | `-` | b = 2, a = 6, push 6 − 2 | `[4]` |
| 4 | `3` | push 3 | `[4, 3]` |
| 5 | `*` | b = 3, a = 4, push 4 × 3 | `[12]` |
| end | | return 12 | |

The same expression as the tree the stack is secretly building:

```
        *
       / \
      -   3
     / \
    6   2
```

## Complexity

- **Time:** O(n). One pass, constant work per token.
- **Space:** O(n). Up to about half the tokens can be numbers waiting on the stack.

A brute force would repeatedly find the first operator, replace it and its two operands with the
result, and rescan the list: O(n²).

## Common mistakes

- Popping in the wrong order: for `-` and `/` the **first** pop is the right operand.
- Using `a // b` for division: Python floors, so `7 // -2` is `-4`, but the problem wants `-3`.
- Checking "is it a number" with `tok.isdigit()`: that is `False` for `"-2"`. Check for operators instead.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [evaluate-reverse-polish-notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)
