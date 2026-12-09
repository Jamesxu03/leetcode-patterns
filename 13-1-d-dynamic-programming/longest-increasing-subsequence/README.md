# Longest Increasing Subsequence

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #300

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

From a list of integers, pick some of them **in their original order** (you may skip any) so
that each picked number is strictly bigger than the one before. Return the largest number of
values you can pick.

```python
def lengthOfLIS(self, nums: List[int]) -> int
```

**Example:** `nums = [3, 1, 4, 2, 5]` → `3`, for example 1, 2, 5 or 3, 4, 5.

## Key idea

Let `dp[i]` be the length of the longest increasing subsequence that **ends at** `nums[i]`. Any
such subsequence is some earlier one ending at a smaller value, plus `nums[i]`. So
`dp[i] = 1 + max(dp[j])` over `j < i` with `nums[j] < nums[i]`. Trying every subset is O(2^n).
There is also an O(n log n) version (`lengthOfLISFast` in the file): keep the smallest possible
tail for each length and binary-search where each number goes.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Every number alone:** `dp = [1] * n`.
2. **Extend a smaller earlier number:** for each `i`, for each `j < i` with `nums[j] < nums[i]`,
   `dp[i] = max(dp[i], dp[j] + 1)`.
3. **Answer:** `max(dp)`, because the best subsequence can end anywhere.

## Visual

Which earlier cells each cell can extend (only smaller values) for `[3, 1, 4, 2, 5]`:

```mermaid
flowchart LR
    D0["dp 0 = 1, value 3"] --> D2["dp 2 = 2, value 4"]
    D1["dp 1 = 1, value 1"] --> D2
    D1 --> D3["dp 3 = 2, value 2"]
    D0 --> D4["dp 4 = 3, value 5"]
    D1 --> D4
    D2 --> D4
    D3 --> D4
```

The dp array filling up:

| i | nums[i] | earlier smaller values (dp) | dp[i] | dp so far |
|---|---|---|---|---|
| 0 | 3 | none | 1 | [1] |
| 1 | 1 | none | 1 | [1, 1] |
| 2 | 4 | 3 (1), 1 (1) | 2 | [1, 1, 2] |
| 3 | 2 | 1 (1) | 2 | [1, 1, 2, 2] |
| 4 | 5 | 3 (1), 1 (1), 4 (2), 2 (2) | 3 | [1, 1, 2, 2, 3] |

`max(dp)` = **3**.

The faster version on the same input keeps `tails` (smallest tail for each length):

```
x = 3: tails [3]
x = 1: tails [1]          1 replaces 3 (a better tail for length 1)
x = 4: tails [1, 4]
x = 2: tails [1, 2]       2 replaces 4
x = 5: tails [1, 2, 5]    length 3
```

## Complexity

- **Time:** O(n²) for the dp version (O(n log n) for `lengthOfLISFast`).
- **Space:** O(n). The dp (or tails) array.

Brute force over every subsequence is O(2^n · n).

## Common mistakes

- Returning `dp[-1]` instead of `max(dp)`: the longest one need not end at the last number.
- Using `<=` so equal values count as increasing (the problem wants strictly increasing).
- In the fast version, thinking `tails` **is** a valid subsequence: only its length is meaningful.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [longest-increasing-subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)
