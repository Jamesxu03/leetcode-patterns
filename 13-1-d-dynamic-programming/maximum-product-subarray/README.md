# Maximum Product Subarray

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #152

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a list of integers (they can be negative or zero), find the non-empty **contiguous** piece
whose product is as large as possible, and return that product.

```python
def maxProduct(self, nums: List[int]) -> int
```

**Example:** `nums = [2, -5, -2, -4, 3]` → `24`, from the piece `[-2, -4, 3]`.

## Key idea

With sums (Kadane) you only track the best sum ending here. With products a **negative number flips
the order**: the most negative product so far becomes the largest after multiplying by a negative.
So track both `cur_max` and `cur_min` of a piece ending at the current index. Each new value comes
from three candidates: start fresh at `x`, `cur_max * x`, or `cur_min * x`. Checking every piece
is O(n²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start at index 0:** `cur_max = cur_min = best = nums[0]`.
2. **Three candidates:** for each next `x`, compute `(x, cur_max * x, cur_min * x)`; the new
   `cur_max` is their max and the new `cur_min` their min (compute both from the **old** values).
3. **Track the best:** `best = max(best, cur_max)`.

## Visual

Each cell's (max, min) pair depends only on the previous pair and the new number:

```mermaid
flowchart LR
    C0["i 0: max 2, min 2"] -->|"times -5"| C1["i 1: max -5, min -10"]
    C1 -->|"times -2"| C2["i 2: max 20, min -2"]
    C2 -->|"times -4"| C3["i 3: max 8, min -80"]
    C3 -->|"times 3"| C4["i 4: max 24, min -240"]
```

The dp state filling up for `[2, -5, -2, -4, 3]`:

| i | x | candidates (x, max·x, min·x) | cur_max | cur_min | best |
|---|---|---|---|---|---|
| 0 | 2 | start | 2 | 2 | 2 |
| 1 | -5 | (-5, -10, -10) | -5 | -10 | 2 |
| 2 | -2 | (-2, 10, 20) | 20 | -2 | 20 |
| 3 | -4 | (-4, -80, 8) | 8 | -80 | 20 |
| 4 | 3 | (3, 24, -240) | 24 | -240 | **24** |

At i = 2 the old **min** (-10) times -2 becomes the new max (20). At i = 4 the max 24 comes from
the piece `[-2, -4, 3]`.

## Complexity

- **Time:** O(n). One pass.
- **Space:** O(1). Three variables.

Brute force multiplies every piece: O(n²) (or O(n³) without running products).

## Common mistakes

- Tracking only the max, so two negatives never get to cancel.
- Updating `cur_max` first and then using the **new** `cur_max` to compute `cur_min`.
- Starting `best` at 0: a single negative number like `[-5]` should return -5.
- Forgetting the "start fresh at x" candidate, which is what resets after a 0.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [maximum-product-subarray](https://leetcode.com/problems/maximum-product-subarray/)
