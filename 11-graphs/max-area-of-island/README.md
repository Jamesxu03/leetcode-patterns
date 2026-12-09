# Max Area of Island

**NeetCode 150** · Graphs · Medium · LeetCode #695

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A grid holds `1` for land and `0` for water. Land cells joined edge-to-edge (not diagonally)
form an island, and its area is how many cells it has. Return the area of the biggest island,
or `0` if there's no land.

```python
def maxAreaOfIsland(self, grid: List[List[int]]) -> int
```

**Example:** the grid below has islands of area 4 and 1, so the answer is **4**.

```
0 1 1 0
1 1 0 0
0 0 0 1
```

## Key idea

Exactly the Number of Islands flood fill, except the fill **counts** the cells it visits. Each
island is explored once from its first cell, the count is its area, and we keep a running
maximum. Setting visited land to `0` means no cell is ever counted twice, so the whole grid
costs O(m · n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Scan every cell.**
2. **New island:** a cell equal to `1` starts a new flood fill.
3. **Count with DFS:** an explicit stack; each popped cell adds 1 to `area`, and each land
   neighbour is sunk and pushed.
4. **Keep the best:** `best = max(best, area)`.

## Visual

The DFS stack for the island starting at (0,1) (neighbour order: down, up, right, left):

```mermaid
flowchart TD
    A["push 0,1 and sink it"] --> B["pop 0,1: area 1"]
    B --> C["push 1,1 and 0,2"]
    C --> D["pop 0,2: area 2, no new land"]
    D --> E["pop 1,1: area 3"]
    E --> F["push 1,0"]
    F --> G["pop 1,0: area 4"]
    G --> H["stack empty: island area 4"]
    H --> I["best = max of 0 and 4 = 4"]
```

Trace of the stack:

| Step | Pop | `area` | Land neighbours pushed (and sunk) | Stack after |
|---|---|---|---|---|
| 0 | | 0 | start (0,1) | `[(0,1)]` |
| 1 | (0,1) | 1 | (1,1), (0,2) | `[(1,1), (0,2)]` |
| 2 | (0,2) | 2 | none | `[(1,1)]` |
| 3 | (1,1) | 3 | (1,0) | `[(1,0)]` |
| 4 | (1,0) | 4 | none | `[]` → best = 4 |
| 5 | scan reaches (2,3) | 1 | none | best stays 4 |

```
before           after the first fill
0 1 1 0          0 0 0 0
1 1 0 0          0 0 0 0
0 0 0 1          0 0 0 1   <- still to be found by the scan
```

## Complexity

- **Time:** O(m · n). Every cell is scanned once and pushed at most once.
- **Space:** O(m · n) worst case for the stack (a grid that is all land).

Brute force: start a fresh search (with its own visited set) from every land cell, O((m · n)²).

## Common mistakes

- Counting a cell when it's pushed *and* when it's popped (double counting).
- Forgetting to sink the start cell, so it's pushed again by its neighbour.
- Returning the number of islands instead of the largest area.
- Recursive DFS can overflow Python's default recursion limit on a 50 × 50 all-land grid.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [max-area-of-island](https://leetcode.com/problems/max-area-of-island/)
