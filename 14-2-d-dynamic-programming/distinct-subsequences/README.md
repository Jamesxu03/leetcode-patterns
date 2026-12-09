# Distinct Subsequences

**NeetCode 150** · 2-D Dynamic Programming · Hard · LeetCode #115

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given strings `s` and `t`, count how many different ways you can delete characters from `s`
(keeping the rest in order) so that what remains is exactly `t`. Two ways are different if they
keep a different set of positions from `s`, even if the leftover text looks the same.

```python
def numDistinct(self, s: str, t: str) -> int
```

**Example:** `s = "cococ"`, `t = "coc"` → `4`. With the `o` at index 1 you can pair the first `c`
with either later `c` (2 ways); with the `o` at index 3 you can pick either earlier `c` with the
last `c` (2 ways).

## Key idea

Let `dp[i][j]` = number of ways to form the first `j` chars of `t` from the first `i` chars of
`s`. The `i`-th char of `s` can always be **skipped** (cell above). If it equals the `j`-th char of
`t`, it can also be **used** to match it (diagonal). The two cases don't overlap, so add them.
Listing all 2^m subsequences of `s` is exponential; the table is m · n cells.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Column 0 is all 1s:** the empty `t` can be formed from any prefix of `s` in exactly one way
   (keep nothing). Row 0 (empty `s`) is 0 for non-empty `t`.
2. **Skip `s`'s char:** `dp[i][j] = dp[i-1][j]`.
3. **Use it if it matches:** if `s[i-1] == t[j-1]`, add `dp[i-1][j-1]`.
4. **Answer:** `dp[m][n]`.

## Visual

Dependencies of one cell:

```mermaid
flowchart TD
    A["cell i, j"] --> B["top cell i-1, j: skip s at i-1"]
    A --> C{"s at i-1 equals t at j-1?"}
    C -->|"yes"| D["diagonal cell i-1, j-1: use s at i-1"]
    C -->|"no"| E["only the skip option"]
    B --> F["value = top + diagonal if matched"]
    D --> F
    E --> F
```

Table for `s = "aabb"` (rows) and `t = "ab"` (columns):

| | "" | a | b |
|---|---|---|---|
| **""** | 1 | 0 | 0 |
| **a** | 1 | 1 | 0 |
| **a** | 1 | 2 | 0 |
| **b** | 1 | 2 | 2 |
| **b** | 1 | 2 | **4** |

Trace of the non-trivial cells:

| Cell (s prefix, t prefix) | Match? | Top (skip) | Diagonal (use) | Value |
|---|---|---|---|---|
| ("a", "a") | yes | 0 | 1 | 1 |
| ("aa", "a") | yes | 1 | 1 | 2 |
| ("aab", "ab") | yes | 0 | 2 | 2 |
| ("aabb", "ab") | yes | 2 | 2 | **4** |

The 4 ways keep positions {0,2}, {0,3}, {1,2}, {1,3}.

## Complexity

- **Time:** O(m · n). One or two additions per cell.
- **Space:** O(m · n) for the table (one row is enough if updated right to left).

Brute force generates every subsequence of `s`: O(2^m).

## Common mistakes

- Setting column 0 to 0 instead of 1: then nothing ever gets counted.
- When the chars match, using only the diagonal: you must also add the "skip it" ways from above.
- Swapping roles: rows walk over `s` (the long string you delete from), columns over `t`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [distinct-subsequences](https://leetcode.com/problems/distinct-subsequences/)
