# Swim In Rising Water

**NeetCode 150** · Advanced Graphs · Hard · LeetCode #778

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

An `n x n` grid holds ground heights (all different, from `0` to `n² - 1`). Water starts at
level 0 and rises by 1 each second. At time `t` you can stand on any cell whose height is at most
`t`, and move freely (instantly) between neighbouring cells (up/down/left/right) that are both
under water. What is the earliest time you can get from the top-left cell to the bottom-right cell?

```python
def swimInWater(self, grid: List[List[int]]) -> int
```

**Example:** `grid = [[0,1,2],[7,8,3],[6,5,4]]` → `4`. Going around the edge
0 → 1 → 2 → 3 → 4 never touches anything above 4, while any route through the middle needs 7 or 8.

## Key idea

A route is usable at time `t` exactly when its **highest cell** is at most `t`. So we want the
path that minimises its maximum height. That is Dijkstra with a different cost: instead of
`cost + w`, a step costs `max(cost, height)`. A min-heap keeps extending the path whose worst cell
is lowest, so the first time the corner is popped, its cost is the answer. Trying every path is
exponential; binary search on `t` plus BFS also works but costs an extra log factor of n².

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start the heap:** push `(grid[0][0], 0, 0)` and mark (0, 0) as seen. Even the start cell
   needs the water at its height.
2. **Extend the lowest path:** pop `(t, r, c)`. If it is the bottom-right cell, return `t`.
3. **Step to neighbours:** for each unseen neighbour, mark it seen and push
   `(max(t, grid[nr][nc]), nr, nc)`.

## Visual

How the loop runs:

```mermaid
flowchart TD
    A["Heap holds (start height, 0, 0)"] --> B["Pop cell with smallest t"]
    B --> C{"Is it the bottom-right cell?"}
    C -->|"yes"| D["Return t"]
    C -->|"no"| E["For each unseen neighbour"]
    E --> F["Push max(t, neighbour height)"]
    F --> B
```

The grid, with the route found marked by `*`:

```
 0*  1*  2*
 7   8   3*
 6   5   4*
```

Trace for that grid (neighbours checked down, up, right, left):

| Step | Popped `(t, r, c)` | Pushed | Heap after |
|---|---|---|---|
| 1 | (0, 0, 0) | (7,1,0) (1,0,1) | (1,0,1) (7,1,0) |
| 2 | (1, 0, 1) | (8,1,1) (2,0,2) | (2,0,2) (7,1,0) (8,1,1) |
| 3 | (2, 0, 2) | (3,1,2) | (3,1,2) (7,1,0) (8,1,1) |
| 4 | (3, 1, 2) | (4,2,2) | (4,2,2) (7,1,0) (8,1,1) |
| 5 | (4, 2, 2) | corner reached | return **4** |

## Complexity

- **Time:** O(n² log n). Each of the n² cells is pushed once, and each heap operation is O(log n²).
- **Space:** O(n²). The heap and the `seen` set.

Brute force DFS over all paths is exponential.

## Common mistakes

- Starting at time 0 instead of `grid[0][0]`: you can't stand on the start until it's covered.
- Summing heights like normal Dijkstra instead of taking the **max**.
- Returning when the corner is **pushed** rather than **popped**: a cheaper path may still be in the heap.
- Forgetting to check grid bounds before reading `grid[nr][nc]`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [swim-in-rising-water](https://leetcode.com/problems/swim-in-rising-water/)
