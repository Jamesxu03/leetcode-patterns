# Min Cost Climbing Stairs

**NeetCode 150** · 1-D Dynamic Programming · Easy · LeetCode #746

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Step `i` of a staircase has a fee `cost[i]`. When you leave a step you pay its fee and then go up
1 or 2 steps. You may start on step 0 or step 1 for free. The "top" is one past the last step
(index `len(cost)`). Find the cheapest total fee to reach the top.

```python
def minCostClimbingStairs(self, cost: List[int]) -> int
```

**Example:** `cost = [3, 2, 4, 1]` → `3`: start on step 1, pay 2 and jump to step 3, pay 1 and
jump to the top.

## Key idea

Let `dp(i)` be the cheapest way to **stand on** step `i`. You arrive at step `i` from `i - 1`
(paying `cost[i - 1]`) or from `i - 2` (paying `cost[i - 2]`), so
`dp(i) = min(dp(i - 1) + cost[i - 1], dp(i - 2) + cost[i - 2])`. Trying every route recursively
is O(2^n); this fills each cell once.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Free start:** `dp(0) = dp(1) = 0`.
2. **Reach step i:** `dp(i) = min(dp(i - 1) + cost[i - 1], dp(i - 2) + cost[i - 2])`, kept in two
   variables.
3. **Top:** the answer is `dp(len(cost))`.

## Visual

Dependencies for `cost = [3, 2, 4, 1]` (edge label = fee paid on that jump):

```mermaid
flowchart LR
    D0["dp 0 = 0"] -->|"+3"| D2["dp 2 = 2"]
    D1["dp 1 = 0"] -->|"+2"| D2
    D1 -->|"+2"| D3["dp 3 = 2"]
    D2 -->|"+4"| D3
    D2 -->|"+4"| D4["dp 4 = 3, the top"]
    D3 -->|"+1"| D4
```

The dp array filling up:

| i | from i - 1 | from i - 2 | dp(i) | dp so far |
|---|---|---|---|---|
| 0 | | | 0 | [0] |
| 1 | | | 0 | [0, 0] |
| 2 | 0 + 2 = 2 | 0 + 3 = 3 | 2 | [0, 0, 2] |
| 3 | 2 + 4 = 6 | 0 + 2 = 2 | 2 | [0, 0, 2, 2] |
| 4 (top) | 2 + 1 = 3 | 2 + 4 = 6 | **3** | [0, 0, 2, 2, 3] |

## Complexity

- **Time:** O(n). One pass.
- **Space:** O(1). Two variables (or O(n) with a full table).

Brute force recursion is O(2^n).

## Common mistakes

- Treating the last step as the top: the top is **one past** the last index.
- Paying the fee of the step you **land on** instead of the step you **leave**.
- Forgetting that starting on step 1 is free too.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [min-cost-climbing-stairs](https://leetcode.com/problems/min-cost-climbing-stairs/)
