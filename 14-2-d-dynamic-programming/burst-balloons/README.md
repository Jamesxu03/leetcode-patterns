# Burst Balloons

**NeetCode 150** · 2-D Dynamic Programming · Hard · LeetCode #312

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A row of balloons each carries a number. You pop them one at a time in any order you like. Popping
a balloon earns (its number) × (number of its current left neighbour) × (number of its current right
neighbour), where a missing neighbour off either end counts as 1. Once popped, a balloon is gone and
its two neighbours become adjacent. Find the most coins you can collect by popping all of them.

```python
def maxCoins(self, nums: List[int]) -> int
```

**Example:** `nums = [5, 2]` → `15`: pop 2 first (5 × 2 × 1 = 10), then 5 (1 × 5 × 1 = 5).
Popping 5 first only gives 10 + 2 = 12.

## Key idea

Choosing which balloon to pop **first** is a trap: afterwards its neighbours change, so the two
sides aren't independent. Instead choose which balloon `k` is popped **last** inside a range
`l..r`. At that moment everything else in the range is gone, so its neighbours are the fixed balloons
just outside the range: it earns `vals[l-1] · vals[k] · vals[r+1]`, and the left part `l..k-1` and
right part `k+1..r` are independent sub-problems. Trying all n! popping orders is hopeless; this is
O(n³).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Pad with 1s:** `vals = [1] + nums + [1]`, so the real balloons are at positions 1..n.
2. **Short ranges first:** loop `length` from 1 to n, and every `l` with `r = l + length - 1`.
3. **Try every last balloon `k`:** coins = `vals[l-1] · vals[k] · vals[r+1] + dp[l][k-1] + dp[k+1][r]`;
   keep the max in `dp[l][r]` (an empty range is 0).
4. **Answer:** `dp[1][n]`, the whole row.

## Visual

How one range splits when `k` is popped last:

```mermaid
flowchart TD
    A["range l to r, walls at l-1 and r+1"] --> B["choose k in l to r to pop LAST"]
    B --> C["left range l to k-1, walls l-1 and k"]
    B --> D["right range k+1 to r, walls k and r+1"]
    B --> E["k earns wall l-1 times k times wall r+1"]
    C --> F["dp at l, r = max over k of left + right + earn"]
    D --> F
    E --> F
```

Table for `nums = [2, 4, 3]` (padded `vals = [1, 2, 4, 3, 1]`; `dp[l][r]`, positions 1-based):

| | r=1 | r=2 | r=3 |
|---|---|---|---|
| **l=1** | 8 | 30 | **33** |
| **l=2** | - | 24 | 30 |
| **l=3** | - | - | 12 |

Trace, shortest ranges first:

| Range l..r | Walls | k tried → coins | dp[l][r] (best k) |
|---|---|---|---|
| 1..1 | 1, 4 | k=1: 1·2·4 = 8 | 8 (k=1) |
| 2..2 | 2, 3 | k=2: 2·4·3 = 24 | 24 (k=2) |
| 3..3 | 4, 1 | k=3: 4·3·1 = 12 | 12 (k=3) |
| 1..2 | 1, 3 | k=1: 6 + 24 = 30, k=2: 12 + 8 = 20 | 30 (k=1) |
| 2..3 | 2, 1 | k=2: 8 + 12 = 20, k=3: 6 + 24 = 30 | 30 (k=3) |
| 1..3 | 1, 1 | k=1: 2 + 30 = 32, k=2: 4 + 8 + 12 = 24, k=3: 3 + 30 = 33 | **33** (k=3) |

Read backwards, the best order is: pop 4 (2·4·3 = 24), then 2 (1·2·3 = 6), then 3 (1·3·1 = 3).

## Complexity

- **Time:** O(n³). O(n²) ranges, each trying O(n) choices of `k`.
- **Space:** O(n²) for the table.

Brute force over every popping order is O(n!).

## Common mistakes

- Picking the balloon popped **first** and recursing: the sub-problems aren't independent.
- Using the original `nums[k-1]`/`nums[k+1]` as neighbours instead of the range walls `l-1` and `r+1`.
- Filling by `l` and `r` in plain row order: longer ranges need shorter ones to be finished first.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [burst-balloons](https://leetcode.com/problems/burst-balloons/)
