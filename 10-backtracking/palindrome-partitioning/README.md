# Palindrome Partitioning

**NeetCode 150** · Backtracking · Medium · LeetCode #131

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Cut a string into consecutive pieces so that **every piece is a palindrome** (reads the same
forwards and backwards). Return every possible way of cutting it like that.

```python
def partition(self, s: str) -> List[List[str]]
```

**Example:** `s = "abb"` → `[["a", "b", "b"], ["a", "bb"]]` (`"ab"` and `"abb"` aren't palindromes).

## Key idea

From position `i`, the next piece is `s[i..j]` for some `j ≥ i`. Branch on every `j`, but only
**continue down a branch if that piece is a palindrome**; then the rest of the string,
`s[j+1:]`, is the same problem again. A string of length n has 2ⁿ⁻¹ ways to cut it, and the
palindrome check prunes most of them early instead of building each cut and checking all pieces.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Set up:** `res = []` and `part = []` for the pieces cut so far.
2. **Base case:** if `i == len(s)`, the whole string is cut up: record a copy of `part`.
3. **Palindrome check:** for each end `j` from `i` to the end, test `s[i..j]` with two pointers.
4. **Choose, recurse, undo:** append `s[i:j+1]`, call `dfs(j + 1)`, pop.

## Visual

Search tree for `"abb"` (each edge is "cut the next piece here"):

```mermaid
flowchart TD
    A["i=0, rest abb"] -->|"piece a"| B["i=1, rest bb"]
    A -->|"piece ab"| X1["not a palindrome"]
    A -->|"piece abb"| X2["not a palindrome"]
    B -->|"piece b"| C["i=2, rest b"]
    B -->|"piece bb"| D["i=3: record a, bb"]
    C -->|"piece b"| E["i=3: record a, b, b"]
```

Trace:

| Step | `i` | `j` | Piece `s[i..j]` | Palindrome? | `part` after | Recorded |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | `a` | yes | `[a]` | |
| 2 | 1 | 1 | `b` | yes | `[a, b]` | |
| 3 | 2 | 2 | `b` | yes | `[a, b, b]` | i = 3 → `[a, b, b]` |
| 4 | 1 | 2 | `bb` | yes | `[a, bb]` | i = 3 → `[a, bb]` |
| 5 | 0 | 1 | `ab` | no | `[]` | |
| 6 | 0 | 2 | `abb` | no | `[]` | |

```
 a | b | b      <- cuts after index 0 and 1
 a | b b        <- cut after index 0 only
```

## Complexity

- **Time:** O(n · 2ⁿ). Up to 2ⁿ⁻¹ partitions, each needing O(n) palindrome checks and copying.
- **Space:** O(n) for the recursion and `part` (output not counted).

Brute force: try all 2ⁿ⁻¹ cut patterns and check every piece afterwards: same worst case, no
early pruning. A DP table `isPal[i][j]` can make each palindrome check O(1) but doesn't change
the exponential bound.

## Common mistakes

- Off-by-one slicing: the piece is `s[i:j + 1]`, and the recursion continues at `j + 1`.
- Recording at `i == len(s) - 1` instead of `i == len(s)`, which records half-finished cuts.
- Forgetting to pop the piece after the recursive call.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [palindrome-partitioning](https://leetcode.com/problems/palindrome-partitioning/)
