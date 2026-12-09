# Regular Expression Matching

**NeetCode 150** · 2-D Dynamic Programming · Hard · LeetCode #10

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Build a tiny pattern matcher. The pattern contains ordinary letters, `.` (stands for any one
character) and `*` (means "the character just before me, repeated zero or more times"). The
pattern has to match the **whole** string, not just part of it. Return True or False.

```python
def isMatch(self, s: str, p: str) -> bool
```

**Example:** `s = "abcd"`, `p = ".*d"` → `True`: `.*` swallows `abc`, then `d` matches `d`.

## Key idea

Let `dp[i][j]` = "does the rest of the string `s[i:]` match the rest of the pattern `p[j:]`?". A plain
character or `.` must match one character and both move on (diagonal). A `x*` pair gives a choice:
use it **zero** times (skip the pair, two columns right) or, if `x` matches `s[i]`, **eat one char**
and stay on the same pair (one row down). Pure recursion re-explores the same `(i, j)` pairs many
times; the table solves each pair once.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Table:** `(m+1) × (n+1)`, all False except `dp[m][n] = True` (empty vs empty).
2. **Fill from the bottom-right:** `i` from `m` down to 0 (row `m` = nothing left of `s`, which can
   still match patterns like `a*`), `j` from `n-1` down to 0.
3. **First char match:** `first = i < m and p[j] in (s[i], ".")`.
4. **Star pair:** if `p[j+1] == "*"`, `dp[i][j] = dp[i][j+2] or (first and dp[i+1][j])`.
5. **Plain char or dot:** otherwise `dp[i][j] = first and dp[i+1][j+1]`.
6. **Answer:** `dp[0][0]`.

## Visual

The decision at each cell:

```mermaid
flowchart TD
    A["cell i, j"] --> B["first = s at i matches p at j, or p at j is a dot"]
    B --> C{"next pattern char is a star?"}
    C -->|"yes"| D["zero uses: cell i, j+2"]
    C -->|"yes"| E["one more use: first and cell i+1, j"]
    D --> F["value = zero uses OR one more use"]
    E --> F
    C -->|"no"| G["value = first and cell i+1, j+1"]
```

Table for `s = "xyy"` (rows = what's left of `s`) and `p = "xy*"` (columns = what's left of `p`):

| | xy* | y* | * | empty |
|---|---|---|---|---|
| **xyy** | **T** | F | F | F |
| **yy** | F | T | F | F |
| **y** | F | T | F | F |
| **empty** | F | T | F | T |

The `*` column starts in the middle of a pair and is never read (star pairs jump two columns), so it
stays False.

Trace in fill order (only cells that matter):

| Cell (s left, p left) | first? | Rule | Value |
|---|---|---|---|
| (empty, empty) | | base | T |
| (empty, y*) | no | zero uses → (empty, empty) | T |
| (y, y*) | yes | zero uses F, one more use → (empty, y*) T | T |
| (yy, y*) | yes | one more use → (y, y*) T | T |
| (xyy, y*) | no (x vs y) | zero uses → (xyy, empty) F | F |
| (xyy, xy*) | yes | plain → (yy, y*) T | **T** |

## Complexity

- **Time:** O(m · n). Constant work per cell.
- **Space:** O(m · n) for the table.

Plain recursion without memo can take exponential time on patterns like `a*a*a*a*b`.

## Common mistakes

- Treating `*` on its own: it always belongs to the character before it, so check `p[j+1]`.
- Not filling row `i = m`: an empty string can still match `a*b*`.
- Using "one more use" without checking `first`: a star pair can only eat a character that matches.
- Accepting partial matches: the answer must cover the whole string and the whole pattern.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [regular-expression-matching](https://leetcode.com/problems/regular-expression-matching/)
