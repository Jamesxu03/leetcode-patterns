# Happy Number

**NeetCode 150** · Math & Geometry · Easy · LeetCode #202

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Take a positive integer, split it into digits, square each digit and add the squares up. That sum
is the next number; repeat. If this chain ever hits 1 the starting number is "happy" (return
`True`). If it never does, it must eventually go round in a circle forever (return `False`).

```python
def isHappy(self, n: int) -> bool
```

**Example:** `n = 7` → `True`, because 7 → 49 → 97 → 130 → 10 → 1
(e.g. 97 → 9² + 7² = 81 + 49 = 130).

## Key idea

The chain is really a linked list where each number points to its digit-square-sum, and an
unhappy number's chain ends in a cycle. So this is **cycle detection**. A set of seen numbers works
(O(number of steps) memory); Floyd's **slow and fast pointers** do it in O(1) memory: if the fast
one reaches 1, it's happy; if the two meet first, we're stuck in a loop.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Helper:** `next_num(x)` returns the sum of the squares of `x`'s digits (peel digits with
   `divmod(x, 10)`).
2. **Slow and fast:** `slow = n`, `fast = next_num(n)`. Each round, `slow` moves one step and
   `fast` moves two steps, while `fast != 1` and `slow != fast`.
3. **Decide:** return `fast == 1`. If instead they met somewhere else, it's a loop that skips 1.

Why does the chain never grow forever? A number with d digits has a digit-square-sum of at most
81 · d, which is far smaller than the number once d ≥ 4, so the values stay small and must repeat.

## Visual

The loop:

```mermaid
flowchart TD
    A["slow = n, fast = next of n"] --> B{"fast = 1?"}
    B -->|"yes"| C["Return True: happy"]
    B -->|"no"| D{"slow = fast?"}
    D -->|"yes"| E["Return False: stuck in a loop"]
    D -->|"no"| F["slow moves 1 step, fast moves 2 steps"]
    F --> B
```

Trace for `n = 7` (happy):

| Round | slow | fast | fast = 1? | slow = fast? |
|---|---|---|---|---|
| start | 7 | 49 | no | no |
| 1 | 49 | 130 (49 → 97 → 130) | no | no |
| 2 | 97 | 1 (130 → 10 → 1) | **yes** → return `True` | |

Trace for `n = 4` (unhappy):

| Round | slow | fast |
|---|---|---|
| start | 4 | 16 |
| 1 | 16 | 58 |
| 2 | 37 | 145 |
| 3 | 58 | 20 |
| 4 | 89 | 16 |
| 5 | 145 | 58 |
| 6 | 42 | 145 |
| 7 | 20 | 20 → they meet, return `False` |

The unhappy loop every unhappy number falls into:

```
 4 → 16 → 37 → 58 → 89
 ↑                   ↓
 20 ← 42 ← 145 ←─────┘
```

## Complexity

- **Time:** O(log n) for the first step (n has about log n digits), and after that every value is
  small (at most a few hundred), so the number of rounds is bounded by a constant.
- **Space:** O(1) with slow and fast pointers.

The hash-set version has the same time and O(number of distinct values seen) space.

## Common mistakes

- Looping `while n != 1` with no cycle check: unhappy numbers run forever.
- Starting `slow` and `fast` at the same value, then checking `slow == fast` before moving: the loop
  exits immediately.
- Converting to a string for the digits works, but forgetting `int()` on each character makes the
  squares fail.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [happy-number](https://leetcode.com/problems/happy-number/)
