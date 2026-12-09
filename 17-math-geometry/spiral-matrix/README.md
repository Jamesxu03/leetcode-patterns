# Spiral Matrix

**NeetCode 150** · Math & Geometry · Medium · LeetCode #54

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a rectangular grid (m rows, n columns, not necessarily square). Read its values the way a
snail would crawl inward: along the top edge to the right, down the right edge, back along the
bottom edge, up the left edge, then repeat on the smaller inner rectangle until every cell has been
read once. Return the values in that order.

```python
def spiralOrder(self, matrix: List[List[int]]) -> List[int]
```

**Example:** `[[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]` (4 rows, 3 columns) →
`[1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]`.

## Key idea

Keep four "walls": `top`, `bottom`, `left`, `right`, the borders of the part not read yet. After
reading a side, push that wall one step inward. A `visited` grid or a direction-turning simulation
also works, but the walls need no extra memory and make the stop condition obvious: stop when
the walls cross.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Set the four walls:** `top = 0`, `bottom = m - 1`, `left = 0`, `right = n - 1`.
2. **Top row:** read `left..right` on row `top`, then `top += 1`.
3. **Right column:** read `top..bottom` on column `right`, then `right -= 1`.
4. **Stop if the walls crossed:** if `top > bottom` or `left > right`, only one row or column was
   left and it has been read already. Without this check it would be read a second time backwards.
5. **Bottom row and left column:** read `right..left` on row `bottom` (`bottom -= 1`), then
   `bottom..top` on column `left` (`left += 1`). Loop back to step 2 while the walls haven't crossed.

## Visual

One lap of the loop:

```mermaid
flowchart TD
    A["top = 0, bottom = m-1, left = 0, right = n-1"] --> B{"top at most bottom and left at most right?"}
    B -->|"no"| Z["Return out"]
    B -->|"yes"| C["Read top row left to right, then top += 1"]
    C --> D["Read right column downward, then right -= 1"]
    D --> E{"Walls crossed?"}
    E -->|"yes"| Z
    E -->|"no"| F["Read bottom row right to left, then bottom -= 1"]
    F --> G["Read left column upward, then left += 1"]
    G --> B
```

Trace for the 4 x 3 example:

| Step | Side read | Values added | top | bottom | left | right |
|---|---|---|---|---|---|---|
| 1 | (start) | | 0 | 3 | 0 | 2 |
| 2 | top row 0 | 1, 2, 3 | 1 | 3 | 0 | 2 |
| 3 | right column 2 | 6, 9, 12 | 1 | 3 | 0 | 1 |
| 4 | bottom row 3 | 11, 10 | 1 | 2 | 0 | 1 |
| 5 | left column 0 | 7, 4 | 1 | 2 | 1 | 1 |
| 6 | top row 1 | 5 | 2 | 2 | 1 | 1 |
| 7 | right column 1 | 8 | 2 | 2 | 1 | 0 |
| 8 | walls crossed (`left > right`) | stop | | | | |

```
  1 →  2 →  3
            ↓
  4 →  5    6
  ↑    ↓    ↓
  7    8    9
  ↑         ↓
 10 ← 11 ← 12
```

## Complexity

- **Time:** O(m · n). Every cell is read exactly once.
- **Space:** O(1) extra besides the output list.

A brute-force simulation with a `visited` grid and a turning direction is also O(m · n) time
but uses O(m · n) extra space for `visited`.

## Common mistakes

- Skipping the crossed-walls check in the middle of the lap: a single leftover row gets read twice,
  forwards and then backwards (`[[1, 2, 3]]` would give `[1, 2, 3, 2, 1]`).
- Off-by-one in the backward ranges: `range(right, left - 1, -1)` must include `left`.
- Assuming the grid is square; test with one row and with one column.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [spiral-matrix](https://leetcode.com/problems/spiral-matrix/)
