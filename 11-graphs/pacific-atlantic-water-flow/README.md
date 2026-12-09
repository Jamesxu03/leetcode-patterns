# Pacific Atlantic Water Flow

**NeetCode 150** · Graphs · Medium · LeetCode #417

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A grid of heights is an island. The Pacific Ocean lies along the top and left edges, the
Atlantic along the bottom and right edges. Rain on a cell can run to a neighbouring cell
(up/down/left/right) whose height is **less than or equal to** its own, and from an edge cell
straight into the ocean on that side. Return every cell from which water can reach **both** oceans.

```python
def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]
```

**Example:**

```
heights        result (B = reaches both)
1 2 3          . . B
8 9 4          B B B
7 6 5          B B B
```

→ `[[0,2], [1,0], [1,1], [1,2], [2,0], [2,1], [2,2]]`. The `1` and `2` in the top row can only
drain to the Pacific.

## Key idea

Searching downhill from every cell separately repeats the same work over and over. Instead,
**reverse the flow**: start at the ocean edges and walk **uphill** (to neighbours of equal or
greater height). Every cell reached from the Pacific edge can drain into the Pacific; same for
the Atlantic. Two searches in total, then intersect the two sets.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Edge cells:** Pacific starts = top row + left column; Atlantic starts = bottom row + right column.
2. **Climb from each ocean:** BFS from all of an ocean's edge cells at once, moving only to
   unvisited neighbours with `height >= current height`; return the visited set.
3. **Intersect:** a cell is in the answer if it's in both sets.

## Visual

```mermaid
flowchart LR
    A["Pacific edge cells: top row, left column"] --> B["BFS uphill"]
    B --> C["Set pac: can drain to Pacific"]
    D["Atlantic edge cells: bottom row, right column"] --> E["BFS uphill"]
    E --> F["Set atl: can drain to Atlantic"]
    C --> G["Cells in both pac and atl"]
    F --> G
```

Trace of the two BFS runs on the example (cells as `(row, col)` with height):

| Search | Starts | Added while climbing (in order) | Final set |
|---|---|---|---|
| Pacific | (0,0)1, (0,1)2, (0,2)3, (1,0)8, (2,0)7 | (1,1)9 from 2; (1,2)4 from 3; (2,2)5 from 4; (2,1)6 from 5 | all 9 cells |
| Atlantic | (2,0)7, (2,1)6, (2,2)5, (0,2)3, (1,2)4 | (1,0)8 from 7; (1,1)9 from 6 | 7 cells: not (0,0), (0,1) |

Why `(0,1)` (height 2) fails the Atlantic: its neighbours are 1, 3 and 9, and the only one it
can flow into is the 1, which is a Pacific-only corner.

```
P P P P P
P 1 2 3 A
P 8 9 4 A
P 7 6 5 A
A A A A A
```

## Complexity

- **Time:** O(m · n). Each BFS visits each cell at most once.
- **Space:** O(m · n) for the two visited sets and the queue.

Brute force: from every cell, run a search downhill to see which oceans it reaches,
O((m · n)²).

## Common mistakes

- Using `>` instead of `>=` while climbing: water can flow across equal heights.
- Climbing downhill from the ocean (the reverse direction needs the reverse comparison).
- Mixing up which edges belong to which ocean (Pacific = top + left).
- Recursive DFS on a 200 × 200 grid can exceed Python's recursion limit; BFS avoids it.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [pacific-atlantic-water-flow](https://leetcode.com/problems/pacific-atlantic-water-flow/)
