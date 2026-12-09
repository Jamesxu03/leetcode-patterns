# Edit Distance

**NeetCode 150** · 2-D Dynamic Programming · Medium · LeetCode #72

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You may change a word one character at a time using three kinds of edit: **insert** a character,
**delete** a character, or **replace** one character with another. Find the smallest number of
edits that turns `word1` into `word2`.

```python
def minDistance(self, word1: str, word2: str) -> int
```

**Example:** `word1 = "kit"`, `word2 = "sit"` → `1` (replace `k` with `s`).

## Key idea

Look at the **last characters** of two prefixes. If they're equal, they cost nothing and the
answer is the same as for both prefixes without them (diagonal). If not, the last edit was one of
three: delete from `word1` (cell above), insert into `word1` (cell left) or replace (diagonal), each
costing 1 plus that smaller problem. Trying every edit sequence recursively is exponential; the
table has (m+1)·(n+1) cells.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Borders:** `dp[i][0] = i` (delete all `i` chars) and `dp[0][j] = j` (insert all `j` chars).
2. **Last chars equal:** `dp[i][j] = dp[i-1][j-1]`, no edit needed.
3. **Otherwise pay 1:** `dp[i][j] = 1 + min(up, left, diagonal)` for delete, insert, replace.
4. **Answer:** `dp[m][n]`.

## Visual

Which neighbour stands for which edit:

```mermaid
flowchart TD
    A["cell i, j"] --> B{"word1 at i-1 equals word2 at j-1?"}
    B -->|"yes"| C["copy diagonal cell i-1, j-1 (free)"]
    B -->|"no"| D["up cell i-1, j: delete"]
    B -->|"no"| E["left cell i, j-1: insert"]
    B -->|"no"| F["diagonal cell i-1, j-1: replace"]
    D --> G["value = 1 + smallest of the three"]
    E --> G
    F --> G
```

Table for `word1 = "cart"` (rows) and `word2 = "arts"` (columns):

| | "" | a | r | t | s |
|---|---|---|---|---|---|
| **""** | 0 | 1 | 2 | 3 | 4 |
| **c** | 1 | 1 | 2 | 3 | 4 |
| **a** | 2 | 1 | 2 | 3 | 4 |
| **r** | 3 | 2 | 1 | 2 | 3 |
| **t** | 4 | 3 | 2 | 1 | **2** |

Trace of the cells on the best path:

| Cell (word1 prefix → word2 prefix) | Equal last chars? | Rule | Value |
|---|---|---|---|
| "c" → "" | | border | 1 |
| "ca" → "a" | yes (a) | diagonal 1 | 1 |
| "car" → "ar" | yes (r) | diagonal 1 | 1 |
| "cart" → "art" | yes (t) | diagonal 1 | 1 |
| "cart" → "arts" | no | 1 + min(up 3, left 1, diag 2) = insert | **2** |

```
c a r t          delete c,  keep a r t,  insert s
  a r t s        → 2 edits
```

## Complexity

- **Time:** O(m · n). Constant work per cell.
- **Space:** O(m · n) for the table (two rows are enough for O(n)).

The brute-force recursion branches three ways on every mismatch: about O(3^(m+n)).

## Common mistakes

- Leaving the borders at 0: converting `"abc"` to `""` costs 3, not 0.
- Adding 1 even when the last characters match.
- Mixing up which neighbour is insert vs delete. It doesn't change the number (all cost 1), but it
  matters if you have to explain or reconstruct the edits.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [edit-distance](https://leetcode.com/problems/edit-distance/)
