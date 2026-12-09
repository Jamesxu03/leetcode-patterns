# Longest Common Subsequence

**NeetCode 150** · 2-D Dynamic Programming · Medium · LeetCode #1143

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given two strings, find the length of the longest sequence of characters that appears in **both**
of them in the same order. The characters don't have to be next to each other: you may skip
characters in either string, but you can't reorder them. If they share nothing, the answer is 0.

```python
def longestCommonSubsequence(self, text1: str, text2: str) -> int
```

**Example:** `text1 = "stone"`, `text2 = "longest"` → `3`. Both contain `o … n … e` in that order.

## Key idea

Compare the **last characters** of two prefixes. If they're equal, they can both be the end of the
common subsequence, so the answer is 1 + the answer for both prefixes shortened by one (diagonal).
If not, one of them is useless at the end, so try dropping either and keep the better result (top
or left). Checking every subsequence of one string is O(2^m); the table has only (m+1)·(n+1) cells.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Table with an empty border:** `dp` is `(m+1) × (n+1)`; row 0 and column 0 mean an empty prefix,
   so they stay 0.
2. **Fill row by row:** for each `i`, `j` compare `text1[i-1]` with `text2[j-1]`.
3. **Chars match:** `dp[i][j] = 1 + dp[i-1][j-1]`.
4. **No match:** `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`.
5. **Bottom-right cell:** `dp[m][n]` covers both full strings.

## Visual

Which neighbours a cell reads:

```mermaid
flowchart TD
    A["cell i, j"] --> B{"text1 at i-1 equals text2 at j-1?"}
    B -->|"yes"| C["diagonal cell i-1, j-1"]
    C --> D["value = diagonal + 1"]
    B -->|"no"| E["top cell i-1, j"]
    B -->|"no"| F["left cell i, j-1"]
    E --> G["value = max of top and left"]
    F --> G
```

Filled table for `text1 = "acbd"` (rows) and `text2 = "abcd"` (columns):

| | "" | a | b | c | d |
|---|---|---|---|---|---|
| **""** | 0 | 0 | 0 | 0 | 0 |
| **a** | 0 | 1 | 1 | 1 | 1 |
| **c** | 0 | 1 | 1 | 2 | 2 |
| **b** | 0 | 1 | 2 | 2 | 2 |
| **d** | 0 | 1 | 2 | 2 | **3** |

Trace of a few interesting cells:

| Cell (row char, col char) | Match? | Reads | Value |
|---|---|---|---|
| (a, a) | yes | diagonal 0 | 1 |
| (c, c) | yes | diagonal (a, b) = 1 | 2 |
| (b, b) | yes | diagonal (c, a) = 1 | 2 |
| (b, c) | no | top 2, left 2 | 2 |
| (d, d) | yes | diagonal (b, c) = 2 | **3** |

The answer 3 corresponds to `"abd"` (or `"acd"`): both fit inside both strings.

## Complexity

- **Time:** O(m · n). One constant-time step per cell.
- **Space:** O(m · n) for the table (can be cut to O(min(m, n)) by keeping two rows).

Brute force enumerates all 2^m subsequences of one string and checks each against the other.

## Common mistakes

- Off-by-one: cell `(i, j)` compares `text1[i-1]` and `text2[j-1]`, not `text1[i]`.
- On a match, taking `max(top, left) + 1` instead of `diagonal + 1`: that can count a char twice.
- Confusing subsequence (gaps allowed) with substring (must be contiguous).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [longest-common-subsequence](https://leetcode.com/problems/longest-common-subsequence/)
