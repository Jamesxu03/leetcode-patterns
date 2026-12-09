# House Robber

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #198

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Houses stand in a row and `nums[i]` is the money in house `i`. You can take money from any houses
you like, except that you may never take from two houses that are **next to each other**. What is
the most money you can collect?

```python
def rob(self, nums: List[int]) -> int
```

**Example:** `nums = [2, 9, 8, 3, 6]` → `16` by taking houses 0, 2 and 4 (2 + 8 + 6). Taking the 9
blocks both 2 and 8, and 9 + 3 or 9 + 6 is only 15.

## Key idea

At house `i` there are only two choices. **Skip it**: the best is whatever was best up to `i - 1`.
**Rob it**: you can't have robbed `i - 1`, so add `nums[i]` to the best up to `i - 2`.
`best(i) = max(best(i - 1), best(i - 2) + nums[i])`. Trying all valid subsets is exponential;
this checks each house once and keeps only two numbers.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start empty:** `two_back = one_back = 0` (no houses yet).
2. **Skip or rob:** for each `x`, the new best is `max(one_back, two_back + x)`; shift the two variables.
3. **Answer:** `one_back` after the last house.

## Visual

Each cell depends on the one before (skip) and the one two before (rob), for `[2, 9, 8, 3, 6]`:

```mermaid
flowchart LR
    B0["best 0 = 2"] -->|"skip"| B1["best 1 = 9"]
    B0 -->|"rob 8"| B2["best 2 = 10"]
    B1 -->|"skip"| B2
    B1 -->|"rob 3"| B3["best 3 = 12"]
    B2 -->|"skip"| B3
    B2 -->|"rob 6"| B4["best 4 = 16"]
    B3 -->|"skip"| B4
```

The dp array filling up:

| i | nums[i] | skip = best(i - 1) | rob = best(i - 2) + nums[i] | best(i) |
|---|---|---|---|---|
| 0 | 2 | 0 | 0 + 2 = 2 | 2 |
| 1 | 9 | 2 | 0 + 9 = 9 | 9 |
| 2 | 8 | 9 | 2 + 8 = 10 | 10 |
| 3 | 3 | 10 | 9 + 3 = 12 | 12 |
| 4 | 6 | 12 | 10 + 6 = 16 | **16** |

```
houses: [ 2 ,  9 ,  8 ,  3 ,  6 ]
          ^         ^         ^     robbed: 2 + 8 + 6 = 16
```

## Complexity

- **Time:** O(n). One pass.
- **Space:** O(1). Two variables.

Brute force (every non-adjacent subset) is O(2^n).

## Common mistakes

- Greedily taking every other house (evens vs odds): `[10, 1, 1, 10]` needs houses 0 and 3.
- Updating `two_back` before using it: shift both variables together.
- Special-casing empty or one-house input wrongly; the two-variable loop already handles them.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [house-robber](https://leetcode.com/problems/house-robber/)
