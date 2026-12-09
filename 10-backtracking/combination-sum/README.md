# Combination Sum

**NeetCode 150** · Backtracking · Medium · LeetCode #39

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have a set of distinct positive numbers and a goal number. Find every multiset of those
numbers that adds up exactly to the goal. Any number may be used as many times as you like.
Two answers that contain the same numbers in a different order count as the same answer.

```python
def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]
```

**Example:** `candidates = [2, 4]`, `target = 6` → `[[2, 2, 2], [2, 4]]`.

## Key idea

At each step look at one candidate `candidates[i]` and branch two ways: **use it again** (stay
at `i`) or **never use it again** (move to `i + 1`). Because the index only moves forward, each
combination is built in exactly one order, so `[2, 4]` and `[4, 2]` can't both appear. Trying
all orderings and de-duplicating afterwards would explore far more branches.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Set up:** `res = []` and the path `cur = []`; start with `dfs(0, 0)`.
2. **Base cases:** if `total == target`, record a copy of `cur`. If we've overshot
   (`total > target`) or there are no candidates left (`i == len`), stop.
3. **Use `candidates[i]`:** append it and call `dfs(i, total + candidates[i])`, staying at `i`
   so it can be picked again.
4. **Skip `candidates[i]`:** pop it and call `dfs(i + 1, total)`.

## Visual

Search tree for `candidates = [2, 4]`, `target = 6` (each node shows the path and its sum):

```mermaid
flowchart TD
    A["empty, sum 0"] -->|"use 2"| B["2, sum 2"]
    A -->|"skip 2, use 4"| C["4, sum 4"]
    B -->|"use 2"| D["2,2 sum 4"]
    B -->|"skip 2, use 4"| E["2,4 sum 6 FOUND"]
    D -->|"use 2"| F["2,2,2 sum 6 FOUND"]
    D -->|"skip 2, use 4"| G["2,2,4 sum 8 too big"]
    C -->|"use 4"| H["4,4 sum 8 too big"]
    C -->|"skip 4"| I["no candidates left"]
```

Trace (only the calls that change something; dead ends from running out of candidates skipped):

| Step | Call `dfs(i, total)` | `cur` | Outcome |
|---|---|---|---|
| 1 | dfs(0, 0) | `[]` | use 2 |
| 2 | dfs(0, 2) | `[2]` | use 2 |
| 3 | dfs(0, 4) | `[2, 2]` | use 2 |
| 4 | dfs(0, 6) | `[2, 2, 2]` | total == 6 → **record** |
| 5 | dfs(1, 4) | `[2, 2]` → `[2, 2, 4]` | sum 8 > 6 → stop |
| 6 | dfs(1, 2) | `[2]` → `[2, 4]` | sum 6 → **record** |
| 7 | dfs(1, 0) | `[]` → `[4]` | use 4 |
| 8 | dfs(1, 4) | `[4]` → `[4, 4]` | sum 8 > 6 → stop |
| 9 | dfs(2, 4) / dfs(2, 0) | `[4]`, `[]` | i out of range → stop |

## Complexity

- **Time:** roughly O(2^(t/m)) where t is the target and m the smallest candidate: the tree is
  at most t/m deep and each node has two children (plus O(t/m) to copy each answer).
- **Space:** O(t/m) for the recursion depth and `cur`.

The brute force (generate every sequence of candidates up to the target, then sort and
de-duplicate) explores every ordering, which is exponentially more nodes.

## Common mistakes

- Recursing with `i + 1` after using a number: then it can't be reused, which is Combination Sum II.
- Looping from `0` instead of from `i`: you get `[2, 4]` and `[4, 2]` as separate answers.
- Forgetting the overshoot check (`total > target`): the "use it again" branch then recurses forever.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [combination-sum](https://leetcode.com/problems/combination-sum/)
