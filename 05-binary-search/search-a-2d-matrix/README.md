# Search a 2D Matrix

**NeetCode 150** · Binary Search · Medium · LeetCode #74

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have a grid of integers where each row is sorted left to right, and the first number of every
row is bigger than the last number of the row above it. Say whether `target` appears anywhere in
the grid, in O(log(rows × cols)) time.

```python
def searchMatrix(self, matrix: List[List[int]], target: int) -> bool
```

**Example:** `matrix = [[2, 5, 9], [12, 15, 20], [23, 30, 41]]`, `target = 30` → `True`;
`target = 16` → `False`.

## Key idea

The two rules together mean that reading the grid **row by row** gives one long sorted list. You
don't have to build it: position `p` in that imaginary list is cell `(p // cols, p % cols)`. So it
is just [Binary Search](../binary-search/README.md) over positions `0 .. rows*cols - 1`. Scanning
every cell is O(m·n); searching each row separately is O(m log n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **One sorted list:** `l = 0`, `r = rows * cols - 1`.
2. **Position to cell:** for the middle position `m`, `row, col = divmod(m, cols)`.
3. **Binary search decision:** equal → `True`; cell smaller than target → `l = m + 1`;
   bigger → `r = m - 1`. If the range empties, return `False`.

## Visual

```mermaid
flowchart TD
    A["l = 0, r = rows * cols - 1"] --> B{"l at most r?"}
    B -->|"no"| C["Return False"]
    B -->|"yes"| D["m = middle, row = m // cols, col = m mod cols"]
    D --> E{"Compare cell with target"}
    E -->|"equal"| F["Return True"]
    E -->|"smaller"| G["l = m + 1"]
    E -->|"bigger"| H["r = m - 1"]
    G --> B
    H --> B
```

Trace for `target = 30` in the 3 × 3 example (`cols = 3`):

| Step | l | r | m | (row, col) | Cell | Decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | (1, 1) | 15 | 15 < 30 → `l = 5` |
| 2 | 5 | 8 | 6 | (2, 0) | 23 | 23 < 30 → `l = 7` |
| 3 | 7 | 8 | 7 | (2, 1) | 30 | found → `True` |

The grid and its flattened positions:

```
          col 0  col 1  col 2
row 0  [    2      5      9  ]     positions 0 1 2
row 1  [   12     15     20  ]     positions 3 4 5
row 2  [   23     30     41  ]     positions 6 7 8

flat:  2  5  9  12  15  20  23  30  41
       0  1  2   3   4   5   6   7   8
                     ^m1     ^m2 ^m3
```

## Complexity

- **Time:** O(log(m·n)). One binary search over m·n positions.
- **Space:** O(1).

The brute force checks every cell: O(m·n).

## Common mistakes

- Using `divmod(m, rows)` instead of `divmod(m, cols)`: the row length is what you divide by.
- Treating it like the "staircase" matrix (Search a 2D Matrix II) and walking from a corner: that
  works but is O(m + n), not logarithmic.
- Off-by-one on `r`: the last position is `rows * cols - 1`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [search-a-2d-matrix](https://leetcode.com/problems/search-a-2d-matrix/)
