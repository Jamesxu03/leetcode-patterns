# Graphs

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it

- The input is a **grid** where cells connect to their up/down/left/right neighbours (islands,
  rooms, oranges, regions).
- The input is a list of **edges** or **dependencies** (courses, nodes, connections).
- The question is about **connectivity** (how many pieces? are these linked? is it a tree?),
  **shortest number of steps** in an unweighted setting, or a valid **order** given "X before Y" rules.
- Words or states that turn into each other by small changes (Word Ladder): the graph is implicit.

## Core idea

Model the problem as nodes and edges, then pick the traversal that answers the question.
**DFS/BFS flood fill** visits a whole connected component from one start, marking nodes as
visited so each is processed once: that's O(V + E) (O(m · n) on a grid). **BFS** explores in rings,
so the first time it reaches a node is along a shortest path; starting it from *many sources at
once* gives the distance to the nearest source. **Topological sort** (Kahn's in-degree queue, or
DFS with "on path" states) orders a directed graph and detects cycles. **Union-find** merges
components edge by edge and answers "already connected?" in near O(1).

## How it runs

Choosing the tool:

```mermaid
flowchart TD
    A["Graph or grid problem"] --> B{"What is asked?"}
    B -->|"count or explore regions"| C["DFS or BFS flood fill, mark visited"]
    B -->|"fewest steps, unweighted"| D["BFS level by level"]
    D --> E{"Many starting points?"}
    E -->|"yes"| F["Multi-source BFS: queue all sources first"]
    E -->|"no"| G["Single-source BFS"]
    B -->|"order with prerequisites"| H["Topological sort, Kahn in-degree queue"]
    B -->|"edges arrive, connected yet?"| I["Union-find with path compression"]
```

## Code template

Grid BFS (flood fill or shortest steps):

```python
from collections import deque

def grid_bfs(grid, starts):
    rows, cols = len(grid), len(grid[0])
    # Step 1: queue every start and mark it visited right away
    queue = deque(starts)
    seen = set(starts)
    steps = 0
    while queue:
        # Step 2: process one whole layer (= one step of distance)
        for _ in range(len(queue)):
            r, c = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                # Step 3: in bounds, passable and unvisited -> mark when PUSHING
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen and grid[nr][nc] != "#":
                    seen.add((nr, nc))
                    queue.append((nr, nc))
        steps += 1
    return seen, steps
```

Union-find:

```python
parent = list(range(n))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]   # path compression
        x = parent[x]
    return x

def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb:
        return False                    # already connected: this edge makes a cycle
    parent[rb] = ra
    return True
```

## Example walkthrough

[Number of Islands](number-of-islands/README.md) on

```
1 1 0 0
0 1 0 1
1 0 0 1
```

1. Scan from the top-left. (0,0) is land → islands = 1; BFS sinks (0,0), (0,1), (1,1).
2. Keep scanning: those cells are water now, so they're skipped.
3. (1,3) is land → islands = 2; BFS sinks (1,3), (2,3).
4. (2,0) is land → islands = 3; BFS sinks just (2,0).
5. Scan ends: **3** islands, each cell touched a constant number of times, O(m · n).

The flowchart and trace are in the [Number of Islands README](number-of-islands/README.md#visual).

## Common mistakes

- Marking a node visited when it's **popped** instead of when it's **pushed**: the same node gets
  queued many times.
- Forgetting the directed vs undirected difference: undirected edges go into both adjacency lists.
- Not starting the traversal from every node/cell, so disconnected parts are missed.
- Deep recursive DFS on a large grid hits Python's recursion limit (1000); prefer BFS or an
  explicit stack.

## Watch it

- VisuAlgo: [Graph traversal (DFS/BFS, topological sort)](https://visualgo.net/en/dfsbfs)
- VisuAlgo: [Union-Find disjoint sets](https://visualgo.net/en/ufds)

## Problems in this category

| Problem | Difficulty | Key trick |
|---|---|---|
| [Number of Islands](number-of-islands/README.md) | Medium | Count each unvisited land cell, then flood-fill (sink) its island |
| [Max Area of Island](max-area-of-island/README.md) | Medium | Same flood fill, but count the cells; keep the max |
| [Clone Graph](clone-graph/README.md) | Medium | DFS with an old → new map; register the copy before the neighbours |
| [Walls And Gates](walls-and-gates/README.md) | Medium | Multi-source BFS from all gates; only fill rooms still at INF |
| [Rotting Oranges](rotting-oranges/README.md) | Medium | Multi-source BFS, one layer per minute; count fresh oranges |
| [Pacific Atlantic Water Flow](pacific-atlantic-water-flow/README.md) | Medium | Climb uphill from each ocean's edge; intersect the two sets |
| [Surrounded Regions](surrounded-regions/README.md) | Medium | Mark border-connected O's safe first; capture the rest |
| [Course Schedule](course-schedule/README.md) | Medium | Cycle detection with DFS states: new / on path / done |
| [Course Schedule II](course-schedule-ii/README.md) | Medium | Kahn's topological sort with in-degrees; shorter than n means cycle |
| [Graph Valid Tree](graph-valid-tree/README.md) | Medium | Exactly n − 1 edges and connected (one BFS from 0) |
| [Number of Connected Components In An Undirected Graph](number-of-connected-components-in-an-undirected-graph/README.md) | Medium | Union-find: start at n, subtract 1 per successful union |
| [Redundant Connection](redundant-connection/README.md) | Medium | Union-find: first edge whose ends share a root |
| [Word Ladder](word-ladder/README.md) | Hard | BFS over words; wildcard pattern buckets (`c*t`) find neighbours fast |
