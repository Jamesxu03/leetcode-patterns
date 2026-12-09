# Valid Parentheses

**NeetCode 150** · Stack · Easy · LeetCode #20

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a string made only of the six bracket characters `( ) [ ] { }`. Decide whether it is
"balanced": every opening bracket is closed by the same kind of bracket, and brackets close in
the reverse order they were opened (inner pairs close before outer ones).

```python
def isValid(self, s: str) -> bool
```

**Example:** `s = "([]{})"` → `True`. The `[]` and `{}` pairs both sit inside the outer `( )`.
But `"([)]"` → `False`: the `)` arrives while `[` is still open.

## Key idea

The bracket a closer must match is always the **most recently opened one that is still open**.
"Most recent first" is exactly what a stack gives you: push openers, and on each closer check the
top. Scanning and counting each bracket type separately is not enough (it accepts `"([)]"`), and
repeatedly deleting `()`, `[]`, `{}` pairs from the string works but is O(n²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Map closers to openers:** `pairs = {")": "(", "]": "[", "}": "{"}` and an empty `stack`.
2. **A closer must match the top:** if the stack is empty or its top is not `pairs[ch]`, return
   `False`; otherwise pop.
3. **An opener waits on the stack:** push it.
4. **Nothing left over:** after the loop the string is valid only if the stack is empty.

## Visual

```mermaid
flowchart TD
    A["Start: empty stack"] --> B{"Any characters left?"}
    B -->|"yes"| C["Read next character ch"]
    C --> D{"Is ch a closing bracket?"}
    D -->|"no"| E["Push ch"]
    E --> B
    D -->|"yes"| F{"Top of stack is the matching opener?"}
    F -->|"no"| G["Return False"]
    F -->|"yes"| H["Pop the top"]
    H --> B
    B -->|"no"| I{"Is the stack empty?"}
    I -->|"yes"| J["Return True"]
    I -->|"no"| G
```

Trace for `s = "([]{})"`:

| Step | ch | Kind | Check | Stack after (bottom → top) |
|---|---|---|---|---|
| 1 | `(` | opener | push | `(` |
| 2 | `[` | opener | push | `( [` |
| 3 | `]` | closer | top is `[` ✓ → pop | `(` |
| 4 | `{` | opener | push | `( {` |
| 5 | `}` | closer | top is `{` ✓ → pop | `(` |
| 6 | `)` | closer | top is `(` ✓ → pop | *(empty)* |
| end | | | stack empty → **True** | |

The stack just before step 3, and why `"([)]"` fails at the same moment:

```
"([]{})" before "]"        "([)]" before ")"
   | [ |  <- top              | [ |  <- top: ")" needs "(", sees "["  ->  False
   | ( |                      | ( |
   +---+                      +---+
```

## Complexity

- **Time:** O(n). Each character is pushed and popped at most once.
- **Space:** O(n). In the worst case (all openers) every character sits on the stack.

The brute force (keep deleting adjacent matching pairs until nothing changes) is O(n²) time.

## Common mistakes

- Forgetting the **empty-stack check** before reading the top: `")"` would crash on `stack[-1]`.
- Returning `True` at the end without checking the stack is empty: `"(("` would pass.
- Only counting how many of each bracket type appear: `"([)]"` has balanced counts but is invalid.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [valid-parentheses](https://leetcode.com/problems/valid-parentheses/)
