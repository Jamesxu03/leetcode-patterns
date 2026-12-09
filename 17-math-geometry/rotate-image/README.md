# Rotate Image

**NeetCode 150** · Math & Geometry · Medium · LeetCode #48

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a square grid of numbers (n rows, n columns). Turn the whole picture a quarter turn
clockwise, the way you'd rotate a photo. You must change the grid you were given: no building a
second grid and copying it back.

```python
def rotate(self, matrix: List[List[int]]) -> None
```

**Example:** `[[3, 8, 1], [6, 0, 4], [2, 7, 5]]` becomes `[[2, 6, 3], [7, 0, 8], [5, 4, 1]]`.
The old left column read bottom to top (2, 6, 3) is the new top row.

## Key idea

A clockwise quarter turn is the same as two moves that are each easy to do in place:
**transpose** (cell `(r, c)` swaps with `(c, r)`, a flip across the main diagonal) and then
**reverse each row** (a left-right flip). Copying into a new grid is easy but uses O(n²) extra
space, which the problem forbids.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Transpose:** for every cell above the diagonal (`c > r`), swap `matrix[r][c]` with
   `matrix[c][r]`. Only the upper triangle, or every pair would be swapped twice and undo itself.
2. **Reverse each row:** `row.reverse()` on every row. Now the grid is rotated clockwise.

(For counter-clockwise: transpose, then reverse the order of the rows instead.)

## Visual

The two moves in order:

```mermaid
flowchart LR
    A["Original grid"] --> B["Transpose: swap cell r,c with cell c,r for c greater than r"]
    B --> C["Reverse every row"]
    C --> D["Grid turned 90 degrees clockwise"]
```

Trace for `[[3, 8, 1], [6, 0, 4], [2, 7, 5]]`:

| Step | Action | Grid after the action |
|---|---|---|
| 0 | start | `[[3, 8, 1], [6, 0, 4], [2, 7, 5]]` |
| 1 | swap (0,1) and (1,0): 8 and 6 | `[[3, 6, 1], [8, 0, 4], [2, 7, 5]]` |
| 2 | swap (0,2) and (2,0): 1 and 2 | `[[3, 6, 2], [8, 0, 4], [1, 7, 5]]` |
| 3 | swap (1,2) and (2,1): 4 and 7 | `[[3, 6, 2], [8, 0, 7], [1, 4, 5]]` (transposed) |
| 4 | reverse row 0 | `[[2, 6, 3], [8, 0, 7], [1, 4, 5]]` |
| 5 | reverse row 1 | `[[2, 6, 3], [7, 0, 8], [1, 4, 5]]` |
| 6 | reverse row 2 | `[[2, 6, 3], [7, 0, 8], [5, 4, 1]]` (rotated) |

```
 original        transpose       reverse rows
 3  8  1         3  6  2         2  6  3
 6  0  4   -->   8  0  7   -->   7  0  8
 2  7  5         1  4  5         5  4  1
  \                \
   diagonal stays   (3, 0, 5 never move in the transpose)
```

## Complexity

- **Time:** O(n²). Each cell is touched a constant number of times.
- **Space:** O(1). Only swaps inside the grid.

The "copy into a new grid" version (`new[c][n-1-r] = old[r][c]`) is also O(n²) time but O(n²)
extra space, which breaks the in-place rule.

## Common mistakes

- Looping `c` over the whole row during the transpose: every pair gets swapped twice and the grid
  ends up unchanged.
- Reversing the row order instead of each row: that gives a counter-clockwise turn.
- Returning a new grid: LeetCode checks the grid you were given, and the method returns `None`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [rotate-image](https://leetcode.com/problems/rotate-image/)
