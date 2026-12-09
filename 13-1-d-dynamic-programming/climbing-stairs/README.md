# Climbing Stairs

**NeetCode 150** · 1-D Dynamic Programming · Easy · LeetCode #70

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A staircase has `n` steps. Each move you go up either 1 step or 2 steps. Count how many different
sequences of moves take you from the ground (step 0) to exactly step `n`.

```python
def climbStairs(self, n: int) -> int
```

**Example:** `n = 4` → `5`: 1+1+1+1, 2+1+1, 1+2+1, 1+1+2, 2+2.

## Key idea

Look at the **last move**: you arrived at step `i` either from `i - 1` (a 1-step) or from `i - 2`
(a 2-step), and those two groups never overlap. So `ways(i) = ways(i - 1) + ways(i - 2)`, which
is the Fibonacci recurrence. Plain recursion recomputes the same steps again and again (O(2^n));
building up from the bottom computes each step once, and only the last two values are needed.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Base cases:** `ways(0) = 1` (stand still) and `ways(1) = 1`.
2. **Recurrence:** for `i = 2..n`, `ways(i) = ways(i - 1) + ways(i - 2)`, keeping just two variables
   `two_back` and `one_back`.
3. **Answer:** after the loop, `one_back` is `ways(n)`.

## Visual

Which earlier cells each `dp` cell depends on, for `n = 5`:

```mermaid
flowchart LR
    D0["dp 0 = 1"] --> D2["dp 2 = 2"]
    D1["dp 1 = 1"] --> D2
    D1 --> D3["dp 3 = 3"]
    D2 --> D3
    D2 --> D4["dp 4 = 5"]
    D3 --> D4
    D3 --> D5["dp 5 = 8"]
    D4 --> D5
```

The dp array filling up (`n = 5`):

| i | ways(i - 2) | ways(i - 1) | ways(i) | dp so far |
|---|---|---|---|---|
| 0 | | | 1 | [1] |
| 1 | | | 1 | [1, 1] |
| 2 | 1 | 1 | 2 | [1, 1, 2] |
| 3 | 1 | 2 | 3 | [1, 1, 2, 3] |
| 4 | 2 | 3 | 5 | [1, 1, 2, 3, 5] |
| 5 | 3 | 5 | **8** | [1, 1, 2, 3, 5, 8] |

## Complexity

- **Time:** O(n). One loop iteration per step.
- **Space:** O(1). Only two numbers are kept (a full table would be O(n)).

Brute force recursion without memo is O(2^n) because it re-solves the same steps.

## Common mistakes

- Setting `ways(0) = 0`: there is exactly one way to "climb" zero steps (do nothing), and
  `ways(2)` comes out wrong otherwise.
- Off-by-one in the loop: it has to run up to and including `n`.
- Writing plain recursion without a cache and timing out for `n` around 40.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [climbing-stairs](https://leetcode.com/problems/climbing-stairs/)
