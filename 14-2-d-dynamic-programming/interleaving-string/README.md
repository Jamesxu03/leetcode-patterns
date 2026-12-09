# Interleaving String

**NeetCode 150** · 2-D Dynamic Programming · Medium · LeetCode #97

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have two strings `s1` and `s2` and a third string `s3`. Decide whether `s3` can be made by
weaving `s1` and `s2` together: every character of both is used exactly once, and each string's
characters keep their own order (like shuffling two decks of cards together without reordering
either deck).

```python
def isInterleave(self, s1: str, s2: str, s3: str) -> bool
```

**Example:** `s1 = "aab"`, `s2 = "axy"`, `s3 = "aaxaby"` → `True`: take `a` from s1, then `a`, `x`
from s2, then `a`, `b` from s1, then `y` from s2.

## Key idea

If both `s1` and `s2` offer the same next character, a greedy pick can go wrong, and trying both
branches each time is exponential. But the only thing that matters is **how many characters of
each string are used so far**, `(i, j)`. Then the next spot in `s3` is fixed at `i + j`, and
`dp[i][j]` is True if the last character came from `s1` (cell above was True and the chars match)
or from `s2` (cell to the left was True and the chars match).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Lengths must add up:** if `len(s1) + len(s2) != len(s3)`, return False immediately.
2. **Empty start:** `dp[0][0] = True`; every other cell starts False.
3. **Last char from s1:** if `dp[i-1][j]` and `s1[i-1] == s3[i+j-1]`, set True.
4. **Last char from s2:** if `dp[i][j-1]` and `s2[j-1] == s3[i+j-1]`, set True.
5. **Answer:** `dp[m][n]`, both strings fully used.

## Visual

Each cell asks two questions, one per neighbour:

```mermaid
flowchart TD
    A["cell i, j: s3 position k = i + j - 1"] --> B{"top cell i-1, j True and s1 at i-1 equals s3 at k?"}
    B -->|"yes"| T["cell i, j = True"]
    B -->|"no"| C{"left cell i, j-1 True and s2 at j-1 equals s3 at k?"}
    C -->|"yes"| T
    C -->|"no"| F["cell i, j = False"]
```

Table for `s1 = "ab"` (rows), `s2 = "cd"` (columns), `s3 = "acbd"` (T = reachable):

| | "" | c | d |
|---|---|---|---|
| **""** | T | F | F |
| **a** | T | T | F |
| **b** | F | T | **T** |

Trace of the cells that turn True:

| Cell (i, j) | s3 char placed (k = i+j−1) | Came from | Check |
|---|---|---|---|
| (0, 0) | none | start | base case |
| (1, 0) | `s3[0] = a` | above (0, 0) | `s1[0] = a` ✓ |
| (1, 1) | `s3[1] = c` | left (1, 0) | `s2[0] = c` ✓ |
| (2, 1) | `s3[2] = b` | above (1, 1) | `s1[1] = b` ✓ |
| (2, 2) | `s3[3] = d` | left (2, 1) | `s2[1] = d` ✓ → answer **True** |

```
path through the table: (0,0) ↓a (1,0) →c (1,1) ↓b (2,1) →d (2,2)
  down = take from s1, right = take from s2
```

## Complexity

- **Time:** O(m · n). Two constant checks per cell.
- **Space:** O(m · n) for the table (one row is enough if you want O(n)).

Plain recursion that branches on "take from s1" or "take from s2" is O(2^(m+n)) in the worst case.

## Common mistakes

- Skipping the length check: `"a"`, `"b"`, `"abc"` would otherwise look fine up to the end.
- Using `s3[i + j]` instead of `s3[i + j - 1]` for the character placed by cell `(i, j)`.
- Assigning `dp[i][j] = (check from s1)` and then overwriting it with the s2 check: either one being
  True must be enough.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [interleaving-string](https://leetcode.com/problems/interleaving-string/)
