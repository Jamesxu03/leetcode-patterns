# 2-D Dynamic Programming

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- The input is **two sequences** (two strings, a string and a pattern) and the question is about
  matching, aligning or converting one into the other.
- The input is a **grid**, and the answer for a cell depends on neighbouring cells.
- The state needs **two numbers** to describe it: (index, amount), (index, holding or not),
  (left end, right end) of a range.
- The question says "count the ways", "minimum cost" or "is it possible", and plain recursion
  recomputes the same sub-problems.

## Core idea
Name a sub-problem with two indices, `dp[i][j]`, and write down how it is built from a few
**neighbouring cells** that are already solved: usually the one above, the one to the left and the
diagonal. Then fill the table in an order that guarantees those neighbours are ready (row by row,
from the end backwards, or by increasing range length). Add a border row and column for the empty
case so the recurrence never needs special cases. Each cell is solved once, so the cost is the
table size times the work per cell. When a row only depends on the row before it, keep just one or
two rows to save memory.

## How it runs
The dependency picture behind most string and grid problems in this category:

```mermaid
flowchart TD
    A["define dp at i, j in words"] --> B["fill the border: empty prefix or last row"]
    B --> C["pick fill order so neighbours are ready"]
    C --> D["cell i, j"]
    D --> E["top cell i-1, j"]
    D --> F["left cell i, j-1"]
    D --> G["diagonal cell i-1, j-1"]
    E --> H["combine: max, min, sum or OR"]
    F --> H
    G --> H
    H --> I["answer in a corner cell"]
```

## Code template
```python
def solve(a: str, b: str) -> int:
    m, n = len(a), len(b)
    # Step 1: table with an extra row and column for the empty prefix
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    # Step 2: fill the borders (what the empty case is worth)
    for i in range(m + 1):
        dp[i][0] = i          # problem-specific
    for j in range(n + 1):
        dp[0][j] = j          # problem-specific
    # Step 3: fill row by row; every neighbour used is already done
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]                                # diagonal
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    # Step 4: the answer sits in a corner
    return dp[m][n]
```

## Example walkthrough
[Longest Common Subsequence](longest-common-subsequence/README.md) with `text1 = "acbd"` and
`text2 = "abcd"`. `dp[i][j]` = LCS length of the first `i` chars of `text1` and the first `j` chars
of `text2`.

1. Row 0 and column 0 are 0: an empty string has nothing in common with anything.
2. Row `a`: it matches column `a`, so `dp = 1 + diagonal 0 = 1`, and the 1 carries to the right.
3. Row `c`: matches column `c`, so `1 + diagonal (a, b) = 2`.
4. Row `b`: matches column `b`, so `1 + diagonal (c, a) = 2`; other cells take `max(top, left)`.
5. Row `d`: matches column `d`, so `1 + diagonal (b, c) = 3`. That's the answer.

| | "" | a | b | c | d |
|---|---|---|---|---|---|
| **""** | 0 | 0 | 0 | 0 | 0 |
| **a** | 0 | 1 | 1 | 1 | 1 |
| **c** | 0 | 1 | 1 | 2 | 2 |
| **b** | 0 | 1 | 2 | 2 | 2 |
| **d** | 0 | 1 | 2 | 2 | **3** |

## Common mistakes
- Off-by-one between table indices and string indices: cell `(i, j)` looks at `a[i-1]` and `b[j-1]`.
- Wrong border values (0 vs 1 vs `i`): decide what the empty case means before writing the loop.
- Filling in an order where a needed neighbour isn't computed yet (Burst Balloons needs shorter
  ranges first; Regular Expression Matching fills from the end).
- Rolling the table into one row and then overwriting a value that a later cell still needs.

## Problems in this category
| Problem | Difficulty | Key trick |
|---|---|---|
| [Unique Paths](unique-paths/README.md) | Medium | cell = below + right; one row of memory |
| [Longest Common Subsequence](longest-common-subsequence/README.md) | Medium | match → diagonal + 1, else max(top, left) |
| [Best Time to Buy And Sell Stock With Cooldown](best-time-to-buy-and-sell-stock-with-cooldown/README.md) | Medium | day × state table: hold, sold, rest |
| [Coin Change II](coin-change-ii/README.md) | Medium | coins in the outer loop so combinations count once |
| [Target Sum](target-sum/README.md) | Medium | map of running sum → ways, one row per number |
| [Interleaving String](interleaving-string/README.md) | Medium | `dp[i][j]`: next s3 char is at `i + j` |
| [Longest Increasing Path In a Matrix](longest-increasing-path-in-a-matrix/README.md) | Hard | DFS + cache, no visited set needed |
| [Distinct Subsequences](distinct-subsequences/README.md) | Hard | skip (top) + use if match (diagonal) |
| [Edit Distance](edit-distance/README.md) | Medium | 1 + min(delete, insert, replace) |
| [Burst Balloons](burst-balloons/README.md) | Hard | choose the balloon popped LAST in a range |
| [Regular Expression Matching](regular-expression-matching/README.md) | Hard | `x*`: skip the pair or eat one char and stay |
