# Number of Islands

**NeetCode 150** · Graphs · Medium · LeetCode #200

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A grid of `"1"` (land) and `"0"` (water) is a map. Land cells that touch up, down, left or right
belong to the same island (diagonal contact doesn't count); everything outside the grid is water.
Count how many separate islands there are.

```python
def numIslands(self, grid: List[List[str]]) -> int
```

**Example:** the grid below has **3** islands.

```
1 1 0 0
0 1 0 1
1 0 0 1
```

## Key idea

Treat each land cell as a graph node connected to its land neighbours; an island is a
**connected component**. Scan the grid, and whenever you hit land that hasn't been claimed yet,
count one island and flood-fill (BFS) the whole thing, turning it into water so the scan never
counts it again. Each cell is processed a constant number of times. Re-scanning or comparing
cells pairwise to decide "same island?" would be far slower.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Scan every cell** row by row.
2. **New island:** if the cell is `"1"`, increment the counter and start a BFS from it.
3. **Flood fill:** BFS over the 4 neighbours, setting each land cell to `"0"` as soon as it's
   queued so it can't be added twice.

## Visual

How the scan and the flood fill work together:

```mermaid
flowchart TD
    A["Scan next cell r, c"] --> B{"Is it land?"}
    B -->|"no"| A
    B -->|"yes"| C["islands += 1"]
    C --> D["BFS: queue the cell, sink it"]
    D --> E{"Queue empty?"}
    E -->|"no"| F["Pop a cell, queue and sink its land neighbours"]
    F --> E
    E -->|"yes"| G{"More cells to scan?"}
    G -->|"yes"| A
    G -->|"no"| H["Return islands"]
```

Trace on the example (BFS order inside each island):

| Scan hits | islands | BFS visits (in order) | Cells sunk |
|---|---|---|---|
| (0,0) | 1 | (0,0) → (0,1) → (1,1) | 3 |
| (0,1), (1,1) | 1 | already water, skipped | |
| (1,3) | 2 | (1,3) → (2,3) | 2 |
| (2,0) | 3 | (2,0) | 1 |
| rest | 3 | all water | |

Grid with each island labelled, and the grid after the scan:

```
before (islands A, B, C)      after
A A . .                       0 0 0 0
. A . B                       0 0 0 0
C . . B                       0 0 0 0
```

## Complexity

- **Time:** O(m · n). Each cell is scanned once and enters the BFS queue at most once.
- **Space:** O(min(m, n)) typically for the BFS queue, O(m · n) worst case. Sinking in place
  means no separate visited set.

Brute force: for every pair of land cells, search whether they're connected, which is
O((m · n)²) or worse.

## Common mistakes

- Marking a cell visited when it's **popped** instead of when it's **pushed**: the same cell
  gets queued many times.
- Comparing with the integer `1` when the grid holds strings `"1"`.
- Recursive DFS on a 300 × 300 grid can hit Python's recursion limit; BFS or an explicit stack avoids it.
- Counting diagonal neighbours.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [number-of-islands](https://leetcode.com/problems/number-of-islands/)
