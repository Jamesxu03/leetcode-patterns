# Permutations

**NeetCode 150** · Backtracking · Medium · LeetCode #46

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of distinct integers. Return every way to line all of them up in a row (every
ordering). Each ordering uses every number exactly once; the orderings can be returned in any order.

```python
def permute(self, nums: List[int]) -> List[List[int]]
```

**Example:** `nums = [5, 6, 7]` → the 6 orderings `[5,6,7], [5,7,6], [6,5,7], [6,7,5], [7,5,6], [7,6,5]`.

## Key idea

Build the ordering slot by slot. For the next slot, any number not already placed can go
there, so branch on each of them. A `used` flag per position makes "is it already placed?" an
O(1) check. Unlike subsets, the *order* of choices matters here, so the loop always starts at 0
instead of moving a start index forward.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Set up:** `res`, the path `perm = []`, and `used = [False] * n`.
2. **Base case:** when `len(perm) == n`, record a copy.
3. **Only unused numbers:** loop `i` over all positions and `continue` if `used[i]`.
4. **Choose, recurse, undo:** set `used[i] = True`, append, recurse, then pop and reset the flag.

## Visual

Search tree for `[5, 6, 7]`. Depth 1 picks the first slot, depth 2 the second; the last slot
is forced, so the leaves are shown as finished orderings.

```mermaid
flowchart TD
    R["empty"] -->|"5"| A["5"]
    R -->|"6"| B["6"]
    R -->|"7"| C["7"]
    A -->|"6"| A1["5,6,7"]
    A -->|"7"| A2["5,7,6"]
    B -->|"5"| B1["6,5,7"]
    B -->|"7"| B2["6,7,5"]
    C -->|"5"| C1["7,5,6"]
    C -->|"6"| C2["7,6,5"]
```

Trace of the first branch (state when each call starts):

| Step | `perm` | `used` (for 5, 6, 7) | Action |
|---|---|---|---|
| 1 | `[]` | F F F | try 5 |
| 2 | `[5]` | T F F | skip 5 (used), try 6 |
| 3 | `[5, 6]` | T T F | skip 5, 6; try 7 |
| 4 | `[5, 6, 7]` | T T T | full → **record** |
| 5 | `[5]` | T F F | 6 popped; try 7 |
| 6 | `[5, 7]` | T F T | try 6 |
| 7 | `[5, 7, 6]` | T T T | full → **record** |
| 8 | `[]` | F F F | 5 popped; try 6 (branch B starts) |

## Complexity

- **Time:** O(n · n!). There are n! orderings and each copy costs n (the inner loops add
  another factor of n on the internal nodes, still within this bound for interview purposes).
- **Space:** O(n) for `perm`, `used` and the recursion (output not counted).

There is no faster way in general: the output alone has n! lists. The naive alternative
(generate all nⁿ sequences and keep the ones without repeats) is much slower.

## Common mistakes

- Starting the loop at a moving `start` index as in Subsets: that only produces one ordering
  of each set.
- Resetting `used[i]` before popping, or forgetting it, so later branches think the number is
  still taken.
- Appending `perm` instead of `perm.copy()`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [permutations](https://leetcode.com/problems/permutations/)
