# Combination Sum II

**NeetCode 150** · Backtracking · Medium · LeetCode #40

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of positive numbers that **may contain repeats**, and a goal. Pick items from
the list (each item at most once) so they add up to the goal. Return every distinct group of
values that works: two groups with the same values count once, even if they came from
different positions.

```python
def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]
```

**Example:** `candidates = [3, 1, 2, 1]`, `target = 4` → `[[1, 1, 2], [1, 3]]`.

## Key idea

Sort the list. Each recursion level chooses **which value comes next**, from position `start`
onward. If a value equals the one we just tried at the *same level*, skip it: choosing the
second `1` there would rebuild exactly the groups the first `1` already built. Sorting also lets
us `break` as soon as a number is too big. Generating everything and de-duplicating with a set
wastes work on all the repeated branches.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sort:** equal values become neighbours and numbers grow left to right.
2. **Base case:** if `total == target`, record a copy of `cur`.
3. **Skip duplicate branches:** in the loop over `j`, if `j > start` and
   `candidates[j] == candidates[j - 1]`, `continue`.
4. **Prune:** if `total + candidates[j] > target`, `break` (later values are even bigger).
5. **Choose, recurse, undo:** append `candidates[j]`, call `dfs(j + 1, ...)` (each item is
   used once), then pop.

## Visual

Search tree for sorted `[1, 1, 2, 3]`, `target = 4`. Each node is the chosen values and the sum.

```mermaid
flowchart TD
    A["start 0, sum 0"] -->|"pick first 1"| B["1, sum 1"]
    A -->|"second 1"| X["skipped: same value, same level"]
    A -->|"pick 2"| C["2, sum 2"]
    A -->|"pick 3"| D["3, sum 3"]
    B -->|"pick 1"| E["1,1 sum 2"]
    B -->|"pick 2"| F["1,2 sum 3"]
    B -->|"pick 3"| G["1,3 sum 4 FOUND"]
    E -->|"pick 2"| H["1,1,2 sum 4 FOUND"]
    E -->|"pick 3"| P["sum 5: break"]
    C -->|"pick 3"| Q["sum 5: break"]
```

Trace (`j` is the index tried inside each call):

| Step | Call `dfs(start, total)` | `cur` | `j` | Decision |
|---|---|---|---|---|
| 1 | dfs(0, 0) | `[]` | 0 | pick 1 |
| 2 | dfs(1, 1) | `[1]` | 1 | pick 1 (j == start, so not a duplicate) |
| 3 | dfs(2, 2) | `[1, 1]` | 2 | pick 2 → dfs(3, 4) **records `[1,1,2]`** |
| 4 | dfs(2, 2) | `[1, 1]` | 3 | 2 + 3 > 4 → break |
| 5 | dfs(1, 1) | `[1]` | 2 | pick 2 → dfs(3, 3): 3 + 3 > 4 → break |
| 6 | dfs(1, 1) | `[1]` | 3 | pick 3 → dfs(4, 4) **records `[1,3]`** |
| 7 | dfs(0, 0) | `[]` | 1 | same as j = 0 → continue |
| 8 | dfs(0, 0) | `[]` | 2 | pick 2 → dfs(3, 2): 2 + 3 > 4 → break |
| 9 | dfs(0, 0) | `[]` | 3 | pick 3 → dfs(4, 3): loop empty |

```
sorted:  [ 1 , 1 , 2 , 3 ]
index:     0   1   2   3
           ^   ^
           at the top level only index 0 starts a branch with value 1
```

## Complexity

- **Time:** O(n · 2ⁿ) in the worst case (every subset, each copied in O(n)); sorting adds O(n log n).
- **Space:** O(n) for the recursion and `cur` (output not counted).

The brute force (all 2ⁿ subsets, keep those that hit the target, de-duplicate with a set of
sorted tuples) is the same worst case but always does the full 2ⁿ work.

## Common mistakes

- Skipping duplicates with `j > 0` instead of `j > start`: that also forbids `[1, 1, 2]`,
  where the second `1` is picked at a *deeper* level.
- Forgetting to sort, so equal values aren't adjacent and the skip check misses them.
- Recursing with `j` instead of `j + 1` (that reuses the same item, which is Combination Sum I).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [combination-sum-ii](https://leetcode.com/problems/combination-sum-ii/)
