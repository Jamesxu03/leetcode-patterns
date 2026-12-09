# Subsets

**NeetCode 150** · Backtracking · Medium · LeetCode #78

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of distinct integers. List every possible selection of them (the power set):
the empty selection, every single number, every pair, and so on up to the whole list. Order of
the selections doesn't matter, and no selection may appear twice.

```python
def subsets(self, nums: List[int]) -> List[List[int]]
```

**Example:** `nums = [2, 9]` → `[[2, 9], [2], [9], []]` (4 = 2² selections, in any order).

## Key idea

Every element faces one yes/no question: is it in the subset or not? Walking the list and
branching on that question gives a binary tree of depth n whose 2ⁿ leaves are exactly the
subsets. Backtracking walks that tree with **one shared list**, appending before going down
and popping on the way back, so no extra copies are made until a leaf is recorded.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Set up:** `res = []` for answers and `subset = []` for the path we're on.
2. **Base case:** when `i == len(nums)`, every element has been decided, so append a **copy** of
   `subset` to `res`.
3. **Choose:** append `nums[i]` and recurse on `i + 1` (all subsets that contain it).
4. **Un-choose:** pop `nums[i]` and recurse on `i + 1` again (all subsets that don't).

## Visual

Decision tree for `nums = [2, 9]`: left branches include the number, right branches skip it.

```mermaid
flowchart TD
    A["i=0, subset empty"] -->|"take 2"| B["i=1, subset 2"]
    A -->|"skip 2"| C["i=1, subset empty"]
    B -->|"take 9"| D["record 2, 9"]
    B -->|"skip 9"| E["record 2"]
    C -->|"take 9"| F["record 9"]
    C -->|"skip 9"| G["record empty"]
```

Trace of the calls in the order they happen:

| Step | Call | `subset` on entry | What happens | `res` after |
|---|---|---|---|---|
| 1 | dfs(0) | `[]` | append 2 → dfs(1) | `[]` |
| 2 | dfs(1) | `[2]` | append 9 → dfs(2) | `[]` |
| 3 | dfs(2) | `[2, 9]` | i == n → record | `[[2,9]]` |
| 4 | dfs(1) resumes | `[2, 9]` | pop 9 → dfs(2) | `[[2,9]]` |
| 5 | dfs(2) | `[2]` | record | `[[2,9],[2]]` |
| 6 | dfs(0) resumes | `[2]` | pop 2 → dfs(1) | `[[2,9],[2]]` |
| 7 | dfs(1) | `[]` | append 9 → dfs(2) | same |
| 8 | dfs(2) | `[9]` | record | `[[2,9],[2],[9]]` |
| 9 | dfs(1) resumes | `[9]` | pop 9 → dfs(2) | same |
| 10 | dfs(2) | `[]` | record | `[[2,9],[2],[9],[]]` |

```
index:     0     1
nums:    [ 2 ,   9 ]
choice:   y/n   y/n   ->  2 * 2 = 4 subsets
```

## Complexity

- **Time:** O(n · 2ⁿ). There are 2ⁿ leaves, and copying each subset costs up to n.
- **Space:** O(n) for the recursion depth and `subset` (the output itself is O(n · 2ⁿ)).

The brute force (loop over every bitmask from 0 to 2ⁿ − 1 and build the subset) has the same
complexity; backtracking is just the version that generalises to the other problems here.

## Common mistakes

- Appending `subset` instead of `subset.copy()`: every entry in `res` ends up as the same
  (finally empty) list.
- Forgetting the `pop()` before the "skip" branch, so the skipped element leaks into it.
- Recording at every node *and* at the leaves, which creates duplicates.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [subsets](https://leetcode.com/problems/subsets/)
