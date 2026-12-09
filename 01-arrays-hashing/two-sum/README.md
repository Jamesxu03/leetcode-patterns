# Two Sum

**NeetCode 150** · Arrays & Hashing · Easy · LeetCode #1

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of integers `nums` and a number `target`. Exactly two different positions in the
list hold numbers that add up to `target`. Return those two positions (indices). You can't use
the same position twice.

```python
def twoSum(self, nums: List[int], target: int) -> List[int]
```

**Example:** `nums = [3, 1, 4, 2]`, `target = 6` → `[2, 3]`, because `nums[2] + nums[3] = 4 + 2 = 6`.

## Key idea

For every number `x`, the only number that can pair with it is `target - x`. Instead of
searching the whole list for that partner (O(n) each time), keep a **hash map of numbers already
seen → their index**, so "have I seen the partner?" is one O(1) lookup.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Remember what we've passed:** an empty map `seen = {}` (value → index).
2. **Look for the partner:** for each `x` at index `i`, compute `need = target - x`. If `need` is
   in `seen`, the answer is `[seen[need], i]`.
3. **Store and move on:** otherwise save `seen[x] = i` so later numbers can pair with `x`.

Checking *before* storing is what stops `x` pairing with itself.

## Visual

How the loop decides at each number:

```mermaid
flowchart TD
    A["Start: seen is an empty map"] --> B["Take next number x at index i"]
    B --> C["need = target - x"]
    C --> D{"Is need in seen?"}
    D -->|"yes"| E["Return seen at need, and i"]
    D -->|"no"| F["Store seen at x = i"]
    F --> B
```

Trace for `nums = [3, 1, 4, 2]`, `target = 6`:

| Step | i | x | need = 6 − x | `seen` before the check | Found? |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 3 | `{}` | no → store 3 |
| 2 | 1 | 1 | 5 | `{3: 0}` | no → store 1 |
| 3 | 2 | 4 | 2 | `{3: 0, 1: 1}` | no → store 4 |
| 4 | 3 | 2 | 4 | `{3: 0, 1: 1, 4: 2}` | **yes** → return `[2, 3]` |

```
nums:   [ 3 ,  1 ,  4 ,  2 ]
index:    0    1    2    3
                    ↑    ↑
                    └─4+2─┘ = 6
```

## Complexity

- **Time:** O(n). One pass, and each map lookup or insert is O(1) on average.
- **Space:** O(n). The map can hold up to n numbers.

The brute force (try every pair) is O(n²) time and O(1) space.

## Common mistakes

- Storing `x` **before** checking: with `nums = [3, ...]` and `target = 6`, the 3 would match itself.
- Returning the values instead of the **indices**.
- Sorting first: that's the Two Pointers idea, but it loses the original indices.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [two-sum](https://leetcode.com/problems/two-sum/)
