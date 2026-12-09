# Unique Paths

**NeetCode 150** · 2-D Dynamic Programming · Medium · LeetCode #62

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A robot stands in the top-left cell of a grid with `m` rows and `n` columns and wants to get to
the bottom-right cell. Each move is one cell **right** or one cell **down**, never left or up.
Count how many different routes it can take.

```python
def uniquePaths(self, m: int, n: int) -> int
```

**Example:** `m = 2`, `n = 3` → `3`. The routes are right-right-down, right-down-right and
down-right-right.

## Key idea

The last move into any cell came from above or from the left, so the number of routes splits
cleanly: **routes(cell) = routes(cell below) + routes(cell to the right)** when counting towards the
finish. Every cell in the bottom row or right column has exactly 1 route. Trying every route
recursively is exponential because the same cells get recounted again and again; filling the
table solves each cell once.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Base row:** the bottom row is all 1s (from there you can only keep going right).
2. **Build every row above:** process rows bottom to top, each one from the row below it.
3. **Fill right to left:** the last column is 1; every other cell is `new_row[j + 1] + row[j]`
   (the cell to the right plus the cell below).
4. **Top-left cell holds the answer:** after the last row, return `row[0]`.

Only one previous row is ever needed, so the code keeps a single array instead of the full grid.

## Visual

Each cell needs exactly two neighbours, both already filled:

```mermaid
flowchart LR
    A["cell r, c"] --> B["cell r+1, c (below)"]
    A --> C["cell r, c+1 (right)"]
    B --> D["bottom row: always 1"]
    C --> E["right column: always 1"]
    A --> F["value = below + right"]
```

The full table for `m = 3`, `n = 4` (each value = routes from that cell to the finish):

| | c0 | c1 | c2 | c3 |
|---|---|---|---|---|
| **r0** | **10** | 6 | 3 | 1 |
| **r1** | 4 | 3 | 2 | 1 |
| **r2** | 1 | 1 | 1 | 1 |

Trace of the single `row` array (one line per outer loop):

| Step | Row being built | `row` after the step | How the new values were made |
|---|---|---|---|
| 1 | r2 (base) | `[1, 1, 1, 1]` | all 1s |
| 2 | r1 | `[4, 3, 2, 1]` | 2 = 1+1, 3 = 2+1, 4 = 3+1 |
| 3 | r0 | `[10, 6, 3, 1]` | 3 = 1+2, 6 = 3+3, 10 = 6+4 |
| 4 | done | answer `row[0] = 10` | |

```
 r0: 10 ← 6 ← 3 ← 1        each cell = right + below
      ↑   ↑   ↑   ↑
 r1:  4 ← 3 ← 2 ← 1
      ↑   ↑   ↑   ↑
 r2:  1   1   1   1   (finish is bottom-right)
```

## Complexity

- **Time:** O(m · n). Every cell is computed once with one addition.
- **Space:** O(n). Only one row is stored.

Brute-force recursion (try right, try down) is O(2^(m+n)). There is also a pure maths answer,
C(m + n − 2, m − 1), but the DP is what interviews are looking for.

## Common mistakes

- Starting the bottom row or right column at 0 instead of 1, which makes everything 0.
- Mixing up `m` (rows) and `n` (columns) when sizing the array.
- Filling left to right when counting towards the bottom-right: the right neighbour isn't ready yet.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [unique-paths](https://leetcode.com/problems/unique-paths/)
