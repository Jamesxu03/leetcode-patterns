# Set Matrix Zeroes

**NeetCode 150** · Math & Geometry · Medium · LeetCode #73

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a grid of integers. Wherever the grid **originally** holds a 0, that cell's whole row and
whole column must become 0. Change the grid in place. The catch: zeros you write must not spread
further, only the original zeros count.

```python
def setZeroes(self, matrix: List[List[int]]) -> None
```

**Example:** `[[4, 0, 2, 7], [3, 5, 6, 1], [8, 9, 0, 2]]` → `[[0, 0, 0, 0], [3, 0, 0, 1], [0, 0, 0, 0]]`.
The 0 at (0, 1) wipes row 0 and column 1; the 0 at (2, 2) wipes row 2 and column 2.

## Key idea

We need to remember "which rows and which columns contain a zero" before writing anything. Two
extra sets do it in O(m + n) space. To get O(1), store those marks **in the grid itself**: the first
row says which columns to clear, the first column says which rows to clear. Cell (0, 0) can't
speak for both row 0 and column 0, so row 0 gets its own boolean flag.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Mark:** for every zero at `(r, c)`, set `matrix[0][c] = 0`. Also set `matrix[r][0] = 0`,
   except when `r == 0`: then set `first_row_zero = True` instead.
2. **Fill the inner cells:** for every `r ≥ 1`, `c ≥ 1`, set the cell to 0 if `matrix[0][c]` or
   `matrix[r][0]` is 0.
3. **Zero column 0** if `matrix[0][0] == 0`.
4. **Zero row 0** if `first_row_zero`.

Steps 3 and 4 come last because row 0 and column 0 hold the marks; wiping them earlier would
destroy information still needed in step 2.

## Visual

The four passes:

```mermaid
flowchart TD
    A["Pass 1: for each zero at r,c mark top of column c and start of row r"] --> B{"Was the zero in row 0?"}
    B -->|"yes"| C["Set first_row_zero flag instead of marking row 0"]
    B -->|"no"| D["Pass 2: zero inner cell r,c if row r or column c is marked"]
    C --> D
    D --> E{"Cell 0,0 is 0?"}
    E -->|"yes"| F["Zero all of column 0"]
    E -->|"no"| G{"first_row_zero?"}
    F --> G
    G -->|"yes"| H["Zero all of row 0"]
    G -->|"no"| I["Done"]
    H --> I
```

Trace for `[[4, 0, 2, 7], [3, 5, 6, 1], [8, 9, 0, 2]]`:

| Step | What happens | Grid after | `first_row_zero` |
|---|---|---|---|
| 1 | zero at (0,1): column 1 marked (already 0), row 0 → flag | `[[4,0,2,7],[3,5,6,1],[8,9,0,2]]` | True |
| 1 | zero at (2,2): mark `matrix[0][2]` and `matrix[2][0]` | `[[4,0,0,7],[3,5,6,1],[0,9,0,2]]` | True |
| 2 | row 1: columns 1, 2 marked → zero; column 3 not → keep 1 | `[[4,0,0,7],[3,0,0,1],[0,9,0,2]]` | True |
| 2 | row 2: row marked → zero columns 1..3 | `[[4,0,0,7],[3,0,0,1],[0,0,0,0]]` | True |
| 3 | `matrix[0][0]` is 4 → leave column 0 | same | True |
| 4 | flag is True → zero row 0 | `[[0,0,0,0],[3,0,0,1],[0,0,0,0]]` | True |

```
 grid after marking        markers live here
   c:  0  1  2  3
 r0 [  4  0  0  7 ]   <- row 0: columns 1 and 2 must be cleared
 r1 [  3  5  6  1 ]
 r2 [  0  9  0  2 ]
       ^
       column 0: row 2 must be cleared
 first_row_zero = True  (row 0 itself must be cleared)
```

## Complexity

- **Time:** O(m · n). Two full passes plus one row and one column.
- **Space:** O(1). The markers reuse the grid; just one boolean extra.

The straightforward version with a row set and a column set is also O(m · n) time but
O(m + n) space. Copying the whole grid first is O(m · n) space.

## Common mistakes

- Zeroing rows and columns as soon as you find a 0: the new zeros then trigger more clearing and
  the whole grid goes to 0.
- Clearing row 0 or column 0 before step 2: the markers are lost.
- Using `matrix[0][0]` for both row 0 and column 0: a zero in column 0 would wrongly wipe row 0.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [set-matrix-zeroes](https://leetcode.com/problems/set-matrix-zeroes/)
