# Maximum Subarray

**NeetCode 150** · Greedy · Medium · LeetCode #53

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a non-empty list of integers (some may be negative), pick a block of **consecutive** elements
(at least one) whose sum is as large as possible, and return that sum.

```python
def maxSubArray(self, nums: List[int]) -> int
```

**Example:** `nums = [5, -9, 4, 4]` → `8`: the block `[4, 4]`. Starting at the 5 doesn't help
because `5 - 9` is already negative.

## Key idea

Walk left to right keeping `cur`, the best sum of a block that **ends at the current position**.
If `cur` has gone negative, any block that continues it would be better off starting fresh, so
reset it to 0 before adding the next number (Kadane's algorithm). Checking every start/end pair is
O(n²); this greedy reset makes it a single pass.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Initial answer:** `best = nums[0]` (handles all-negative lists), `cur = 0`.
2. **Drop a negative prefix:** if `cur < 0`, set `cur = 0`.
3. **Extend:** `cur += x`.
4. **Record:** `best = max(best, cur)`.

## Visual

```mermaid
flowchart TD
    A["best = first number, cur = 0"] --> B["take next number x"]
    B --> C{"cur less than 0?"}
    C -->|"yes"| D["cur = 0 (start a new block at x)"]
    C -->|"no"| E["keep the current block"]
    D --> F["cur = cur + x"]
    E --> F
    F --> G["best = max of best and cur"]
    G --> B
```

Trace for `nums = [-3, 4, -1, 2, -5, 3]`:

| Step | x | cur before | Reset? | cur after | best |
|---|---|---|---|---|---|
| 1 | −3 | 0 | no | −3 | −3 |
| 2 | 4 | −3 | **yes** | 4 | 4 |
| 3 | −1 | 4 | no | 3 | 4 |
| 4 | 2 | 3 | no | 5 | **5** |
| 5 | −5 | 5 | no | 0 | 5 |
| 6 | 3 | 0 | no | 3 | 5 |

```
nums:  -3 | 4  -1   2 | -5   3
            └─ sum 5 ─┘
```

## Complexity

- **Time:** O(n). One pass.
- **Space:** O(1). Two variables.

The brute force tries every start and end: O(n²) with running sums (O(n³) without).

## Common mistakes

- Starting `best` at 0: an all-negative list like `[-4, -2]` must return `-2`, not 0.
- Resetting **after** adding `x` instead of before, which can throw away a positive `x`.
- Returning `cur` at the end instead of `best`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [maximum-subarray](https://leetcode.com/problems/maximum-subarray/)
