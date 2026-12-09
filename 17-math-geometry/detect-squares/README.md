# Detect Squares

**NeetCode 150** · Math & Geometry · Medium · LeetCode #2013

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Build a class that collects points on a grid. `add(point)` stores a point; the same point may be
added more than once, and every copy counts separately. `count(point)` takes a query point and
returns how many ways you can pick three stored points that, together with the query point, form
the corners of a square with positive area and sides parallel to the x and y axes.

```python
class DetectSquares:
    def __init__(self): ...
    def add(self, point: List[int]) -> None: ...
    def count(self, point: List[int]) -> int: ...
```

**Example:** add `(2, 1)`, `(2, 3)`, `(4, 1)`, `(4, 1)` → `count((4, 3))` is `2`: the square
(2,1)-(2,3)-(4,3)-(4,1), and the corner `(4, 1)` can be either of its two copies.

## Key idea

An axis-aligned square is fully decided by two **opposite (diagonal)** corners. So for a query
`(qx, qy)`, try each stored point `(x, y)` as the diagonal corner: it works only if
`|qx − x| == |qy − y|` and that distance isn't 0. The other two corners must then be `(qx, y)`
and `(x, qy)`, so the number of squares is the product of the three counts. Trying all triples of
stored points would be O(p³); this is O(p) per query.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Store counts:** a `Counter` from point to how many times it was added, plus a list of distinct
   points to loop over. `add` just bumps the count.
2. **Pick a diagonal corner:** in `count`, for each distinct stored `(x, y)`, skip it unless
   `|qx − x| == |qy − y|` and `x != qx` (equal distances that are 0 would be the query point itself).
3. **Multiply the counts:** add `count(x, y) · count(qx, y) · count(x, qy)` to the total. A missing
   corner has count 0 and contributes nothing.

## Visual

How `count` handles each stored point:

```mermaid
flowchart TD
    A["Query q = qx, qy, total = 0"] --> B{"Another distinct stored point p = x, y?"}
    B -->|"no"| G["Return total"]
    B -->|"yes"| C{"abs(qx - x) = abs(qy - y) and x not equal to qx?"}
    C -->|"no"| B
    C -->|"yes"| D["Other corners are fixed: (qx, y) and (x, qy)"]
    D --> E["total += count of p * count of (qx, y) * count of (x, qy)"]
    E --> B
```

Trace for the example, query `(4, 3)`; stored counts: `(2,1): 1`, `(2,3): 1`, `(4,1): 2`:

| Step | Diagonal candidate | dx, dy | Valid diagonal? | Other corners and counts | total |
|---|---|---|---|---|---|
| 1 | (2, 1) | 2, 2 | yes | (4,1) = 2, (2,3) = 1 → 1 · 2 · 1 = 2 | 2 |
| 2 | (2, 3) | 2, 0 | no (same row) | | 2 |
| 3 | (4, 1) | 0, 2 | no (same column) | | 2 |
| end | | | | | **2** |

```
 y
 3   (2,3) . . . . Q(4,3)
       .             .
 2     .             .
       .             .
 1   (2,1) . . . . (4,1) x2
     ---------------------- x
       2      3      4
 diagonal: (2,1) <-> Q(4,3)
```

## Complexity

- **Time:** `add` is O(1). `count` is O(p), where p is the number of distinct stored points.
- **Space:** O(p) for the counter and the list.

Checking every triple of stored points for each query would be O(p³) per query.

## Common mistakes

- Storing points in a set: duplicates must be counted, so use a counter.
- Allowing `dx = dy = 0`: the query point would pair with itself and count a zero-area "square".
- Only looking at squares above-right of the query: diagonals can be in any of the four directions,
  which looping over all stored points handles for free.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [detect-squares](https://leetcode.com/problems/detect-squares/)
