# Longest Increasing Path In a Matrix

**NeetCode 150** · 2-D Dynamic Programming · Hard · LeetCode #329

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a grid of integers. A path moves one cell at a time up, down, left or right (no diagonals,
no wrapping), and every step must go to a **strictly larger** value. Return the number of cells in
the longest such path. A single cell counts as a path of length 1.

```python
def longestIncreasingPath(self, matrix: List[List[int]]) -> int
```

**Example:** `matrix = [[3, 1, 2]]` → `2`: either `1 → 2` or `1 → 3`. No path can use all three
cells, because 1 sits in the middle and both of its neighbours are bigger.

## Key idea

Let `best(r, c)` be the longest increasing path **starting** at `(r, c)`. It equals 1 + the largest
`best` among neighbours with a bigger value. That's a DFS, and caching each cell's answer means
every cell is solved once. No visited set is needed: values strictly increase along a path, so a
path can never loop back. Running a fresh DFS from every cell without the cache repeats the same
sub-paths and can blow up exponentially.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Cache:** `best = {}` maps `(r, c)` to its answer once known.
2. **A cell alone:** start with `length = 1`.
3. **Bigger neighbours:** for each of the 4 neighbours inside the grid with a larger value,
   `length = max(length, 1 + dfs(neighbour))`.
4. **Cache it:** store `best[(r, c)] = length` before returning.
5. **Any start:** the answer is the max of `dfs(r, c)` over all cells.

## Visual

The recursion for one cell:

```mermaid
flowchart TD
    A["dfs at r, c"] --> B{"already in cache?"}
    B -->|"yes"| C["return cached value"]
    B -->|"no"| D["length = 1"]
    D --> E["for each of 4 neighbours"]
    E --> F{"inside grid and value bigger?"}
    F -->|"yes"| G["length = max of length and 1 + dfs of neighbour"]
    F -->|"no"| E
    G --> E
    E --> H["store length in cache and return it"]
```

Grid and the filled cache (`best` = longest path starting at that cell) for
`[[5, 4, 7], [6, 1, 8], [2, 3, 9]]`:

```
 values          best
 5  4  7         2  4  3
 6  1  8         1  5  2
 2  3  9         3  2  1
```

| | c0 | c1 | c2 |
|---|---|---|---|
| **r0** | 2 | 4 | 3 |
| **r1** | 1 | **5** | 2 |
| **r2** | 3 | 2 | 1 |

Order in which cells were finished (calls start at (0, 0) and go row by row):

| Finished | Cell (value) | Bigger neighbours used | best |
|---|---|---|---|
| 1 | (1,0) = 6 | none | 1 |
| 2 | (0,0) = 5 | 6 | 1 + 1 = 2 |
| 3 | (2,2) = 9 | none | 1 |
| 4 | (1,2) = 8 | 9 | 2 |
| 5 | (0,2) = 7 | 8 | 3 |
| 6 | (0,1) = 4 | 5 (2), 7 (3) | 1 + 3 = 4 |
| 7 | (2,1) = 3 | 9 (1) | 2 |
| 8 | (1,1) = 1 | 4 (4), 6 (1), 8 (2), 3 (2) | 1 + 4 = **5** |
| 9 | (2,0) = 2 | 6 (1), 3 (2) | 3 |

Longest path: `1 → 4 → 7 → 8 → 9`, length **5**.

## Complexity

- **Time:** O(rows · cols). Each cell is solved once and looks at 4 neighbours.
- **Space:** O(rows · cols) for the cache plus the recursion stack.

Without the cache, DFS from every cell can revisit the same paths exponentially many times.

## Common mistakes

- Allowing equal values (`>=`): the path must strictly increase, and equal values can create cycles.
- Adding a visited set: unnecessary here, and it breaks caching if it isn't undone correctly.
- Only starting from the smallest value or one corner: the best path may start anywhere.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [longest-increasing-path-in-a-matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/)
