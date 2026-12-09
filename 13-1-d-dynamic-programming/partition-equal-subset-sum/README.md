# Partition Equal Subset Sum

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #416

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a list of positive integers, can you split them into two groups (every number goes into
exactly one group) so that both groups have the same sum?

```python
def canPartition(self, nums: List[int]) -> bool
```

**Example:** `nums = [3, 1, 4, 2]` → `True`: {3, 2} and {1, 4} both sum to 5.

## Key idea

If the total is odd, it's impossible. Otherwise the question is just "does some subset sum to
`total / 2`?" (the rest automatically makes the other half). Keep a boolean array
`reachable[s]` for every sum up to the target and add the numbers one at a time: a sum becomes
reachable if it was already, or if `s - x` was reachable before `x` was added (0/1 knapsack).
Trying all 2^n subsets is far too slow.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Odd total:** return `False`. Otherwise `target = total // 2`.
2. **Reachable sums:** `reachable = [True, False, ..., False]` of length `target + 1` (the empty
   subset makes 0).
3. **Add each number once:** for each `x`, loop `s` from `target` **down** to `x`; if
   `reachable[s - x]`, set `reachable[s] = True`. Going downwards means `reachable[s - x]` still
   describes the subsets **without** `x`.
4. **Answer:** `reachable[target]`.

## Visual

How sums become reachable for `[3, 1, 4, 2]`, target 5 (edge label = the number added):

```mermaid
flowchart LR
    S0["sum 0"] -->|"+3"| S3["sum 3"]
    S0 -->|"+1"| S1["sum 1"]
    S3 -->|"+1"| S4["sum 4"]
    S1 -->|"+4"| S5["sum 5 = target"]
    S0 -->|"+2"| S2["sum 2"]
```

The dp array filling up (`T` = reachable):

| After adding | sum 0 | 1 | 2 | 3 | 4 | 5 | New sums |
|---|---|---|---|---|---|---|---|
| start | T | . | . | . | . | . | 0 |
| 3 | T | . | . | T | . | . | 3 |
| 1 | T | T | . | T | T | . | 1, 4 |
| 4 | T | T | . | T | T | **T** | 5 (from 1 + 4) |
| 2 | T | T | T | T | T | T | 2 |

`reachable[5]` is True, so the answer is **True**.

## Complexity

- **Time:** O(n · target), where target = total / 2.
- **Space:** O(target). One boolean array.

Brute force over all subsets is O(2^n).

## Common mistakes

- Looping `s` **upwards**: then `x` can be added twice (`reachable[s - x]` was already updated with `x`).
- Forgetting the odd-total check, or using `total / 2` (a float) as an index.
- Trying to make **both** halves explicitly: one subset hitting `total / 2` is enough.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [partition-equal-subset-sum](https://leetcode.com/problems/partition-equal-subset-sum/)
