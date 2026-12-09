# Advanced Graphs

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- The graph has **weights** and you need the cheapest/fastest way somewhere: shortest path
  (Dijkstra; Bellman-Ford if there is a limit on the number of edges).
- "Connect everything for the least total cost": minimum spanning tree (Prim's or Kruskal's).
- "Order these things so every rule X before Y holds": topological sort.
- "Use every edge exactly once": Eulerian path (Hierholzer).

## Core idea
Most problems here are **Dijkstra in disguise**: keep a min-heap of `(cost so far, node)`, always
expand the cheapest one, and the first time a node is popped its cost is final. Only the cost rule
changes: sum of weights (Network Delay Time), max height on the path (Swim In Rising Water), or a
single edge weight (Prim's for Min Cost to Connect All Points). When the number of edges is limited,
switch to Bellman-Ford with exactly that many rounds. Ordering problems are a different tool:
build the "before" graph and peel off nodes with in-degree 0 (Kahn's algorithm).

## How it runs
Dijkstra's loop, the template behind most of this section:

```mermaid
flowchart TD
    A["Heap holds (0, start)"] --> B{"Heap empty?"}
    B -->|"yes"| C["Done: settled holds every reachable cost"]
    B -->|"no"| D["Pop smallest (cost, node)"]
    D --> E{"Node already settled?"}
    E -->|"yes"| B
    E -->|"no"| F["Settle node with this cost"]
    F --> G["Push (new cost, neighbour) for each edge"]
    G --> B
```

## Code template
```python
import heapq
from collections import defaultdict

def dijkstra(edges, start):
    # Step 1: build the adjacency list
    adj = defaultdict(list)
    for u, v, w in edges:
        adj[u].append((v, w))
    # Step 2: pop the cheapest unsettled node
    heap, settled = [(0, start)], {}
    while heap:
        cost, node = heapq.heappop(heap)
        if node in settled:
            continue
        settled[node] = cost
        # Step 3: push neighbours with their new cost (change this line for max / single-edge rules)
        for nxt, w in adj[node]:
            if nxt not in settled:
                heapq.heappush(heap, (cost + w, nxt))
    return settled
```

## Example walkthrough
[Network Delay Time](network-delay-time/README.md) is the template almost unchanged: run Dijkstra
from `k`, then the answer is the largest settled time (or `-1` if a node is missing). Its README
traces the heap step by step on a 4-node graph, including the "already settled, skip" case that
happens when a slower path to a node is still waiting in the heap.

## Common mistakes
- Marking a node visited when it is **pushed** instead of when it is **popped**: a cheaper path
  that shows up later is lost.
- Using Dijkstra with negative weights, or with a stop limit (use Bellman-Ford rounds instead).
- Forgetting unreachable nodes: check how many nodes got settled.
- In topological sort, forgetting nodes that have no edges at all.

## Watch it
- VisuAlgo, single-source shortest paths (Dijkstra, Bellman-Ford): https://visualgo.net/en/sssp
- VisuAlgo, minimum spanning tree (Prim's, Kruskal's): https://visualgo.net/en/mst

## Problems in this category
| Problem | Difficulty | Key trick |
|---|---|---|
| [Network Delay Time](network-delay-time/README.md) | Medium | Dijkstra from k; answer is the max settled time |
| [Reconstruct Itinerary](reconstruct-itinerary/README.md) | Hard | Hierholzer: add an airport when it runs out of tickets, then reverse |
| [Min Cost to Connect All Points](min-cost-to-connect-all-points/README.md) | Medium | Prim's MST with a heap over Manhattan distances |
| [Swim In Rising Water](swim-in-rising-water/README.md) | Hard | Dijkstra where a path costs its max height |
| [Alien Dictionary](alien-dictionary/README.md) | Hard | First difference of neighbouring words = edge; topological sort |
| [Cheapest Flights Within K Stops](cheapest-flights-within-k-stops/README.md) | Medium | Bellman-Ford for k + 1 rounds, relaxing from a copy |
