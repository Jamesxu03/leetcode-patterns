# Subsets II

**NeetCode 150** · Backtracking · Medium · LeetCode #90

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Like Subsets, but the input list **can contain the same value more than once**. Return every
distinct selection: two selections with the same values (same counts of each) count only once.

```python
def subsetsWithDup(self, nums: List[int]) -> List[List[int]]
```

**Example:** `nums = [5, 2, 5]` → `[[], [2], [5], [2, 5], [5, 5], [2, 5, 5]]` (6, not 8).

## Key idea

Sort, so copies of a value sit together. Then a group of k equal values really only offers
k + 1 choices: take 0, 1, …, k copies. The include/skip tree gives exactly that if, whenever we
**skip** a value, we skip **all** its remaining copies at once. Otherwise "skip the first 5,
take the second" makes the same subset as "take the first 5, skip the second". Building all 2ⁿ
subsets and de-duplicating with a set works but does the wasted branches anyway.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sort** `nums`.
2. **Base case:** at `i == len(nums)` record a copy of `subset`.
3. **Include `nums[i]`:** append, `dfs(i + 1)`, pop.
4. **Exclude `nums[i]` and every copy:** advance `i` while `nums[i + 1] == nums[i]`, then `dfs(i + 1)`.

## Visual

Tree for sorted `[2, 5, 5]`. "skip all 5" jumps past both copies at once.

```mermaid
flowchart TD
    A["i=0, empty"] -->|"take 2"| B["i=1, 2"]
    A -->|"skip 2"| C["i=1, empty"]
    B -->|"take 5"| D["i=2, 2,5"]
    B -->|"skip all 5"| E["record 2"]
    D -->|"take 5"| F["record 2,5,5"]
    D -->|"skip 5"| G["record 2,5"]
    C -->|"take 5"| H["i=2, 5"]
    C -->|"skip all 5"| I["record empty"]
    H -->|"take 5"| J["record 5,5"]
    H -->|"skip 5"| K["record 5"]
```

Trace of the skip step (where duplicates are handled):

| Step | Call | `subset` | Skip branch: `i` moves | `res` grows by |
|---|---|---|---|---|
| 1 | dfs(0) | `[]` | take 2 first | |
| 2 | dfs(1) | `[2]` | take 5 first | |
| 3 | dfs(2) | `[2, 5]` | take → leaf; skip: i 2 → 2, dfs(3) | `[2,5,5]`, `[2,5]` |
| 4 | dfs(1) resumes | `[2]` | i 1 → 2 (both 5s), dfs(3) | `[2]` |
| 5 | dfs(0) resumes | `[]` | i 0 → 0, dfs(1) | |
| 6 | dfs(1) | `[]` | take 5 → dfs(2) | |
| 7 | dfs(2) | `[5]` | take → leaf; skip → leaf | `[5,5]`, `[5]` |
| 8 | dfs(1) resumes | `[]` | i 1 → 2, dfs(3) | `[]` |

```
sorted:  [ 2 , 5 , 5 ]
            ^   \___/
            |     group of two 5s: take 0, 1 or 2 copies
            take 0 or 1
total = 2 * 3 = 6 subsets
```

## Complexity

- **Time:** O(n · 2ⁿ) worst case (no duplicates), plus O(n log n) to sort.
- **Space:** O(n) for the recursion and `subset` (output not counted).

Brute force: generate all 2ⁿ subsets, sort each, put them in a set. Same worst case, but it
always pays for every duplicate branch and the extra sorting/hashing.

## Common mistakes

- Not sorting first, so equal values aren't adjacent.
- Advancing `i` past duplicates *before* the include branch: then you can never take two copies.
- Using `if i > 0 and nums[i] == nums[i - 1]: return`, which cuts off valid branches like `[5, 5]`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [subsets-ii](https://leetcode.com/problems/subsets-ii/)
