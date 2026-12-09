# Network Delay Time

**NeetCode 150** · Advanced Graphs · Medium · LeetCode #743

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

There are `n` machines labelled `1..n` and a list of one-way links `[u, v, w]`: a message sent
from `u` reaches `v` after `w` time units. Machine `k` broadcasts a message at time 0 and every
machine forwards it as soon as it arrives. How long until **every** machine has it? If some
machine can never get it, return `-1`.

```python
def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int
```

**Example:** `times = [[1,2,4],[1,3,1],[3,2,2],[2,4,1]]`, `n = 4`, `k = 1` → `4`. Node 3 hears
at 1, node 2 at 3 (via 3, faster than the direct 4), node 4 at 3 + 1 = 4.

## Key idea

Each machine receives the message at its **shortest-path distance** from `k`, so the answer is
the largest shortest distance. All weights are non-negative, which is exactly when **Dijkstra**
works: a min-heap always gives the closest machine not yet settled, and that time can't improve
later. Trying every path (DFS) can blow up exponentially; Bellman-Ford would be O(V·E).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Build the adjacency list:** `adj[u]` holds `(v, w)` pairs.
2. **Pop the closest unsettled node:** start the heap with `(0, k)`. Pop `(t, node)`; if it was
   already settled, skip it (a faster path got there first). Otherwise record `settled[node] = t`.
3. **Push each neighbour:** for every edge `node → nxt` with weight `w`, push `(t + w, nxt)`.
4. **Check reachability:** if fewer than `n` nodes were settled, return `-1`; otherwise return the
   largest settled time.

## Visual

The example graph, each node labelled with the time it finally receives the message:

```mermaid
flowchart LR
    N1["node 1, time 0"] -->|"4"| N2["node 2, time 3"]
    N1 -->|"1"| N3["node 3, time 1"]
    N3 -->|"2"| N2
    N2 -->|"1"| N4["node 4, time 4"]
```

Trace of the heap for that example:

| Step | Popped `(t, node)` | Action | Heap after | `settled` after |
|---|---|---|---|---|
| 1 | (0, 1) | settle 1, push (4, 2), (1, 3) | (1,3) (4,2) | {1: 0} |
| 2 | (1, 3) | settle 3, push (3, 2) | (3,2) (4,2) | {1: 0, 3: 1} |
| 3 | (3, 2) | settle 2, push (4, 4) | (4,2) (4,4) | {1: 0, 3: 1, 2: 3} |
| 4 | (4, 2) | 2 already settled → skip | (4,4) | same |
| 5 | (4, 4) | settle 4 | empty | {1: 0, 3: 1, 2: 3, 4: 4} |

All 4 nodes settled, max time = **4**.

## Complexity

- **Time:** O(E log E). Each edge pushes at most one heap entry, and each push or pop is O(log E).
- **Space:** O(V + E). The adjacency list plus up to E heap entries.

Brute force (DFS over every path, keeping the best time per node) can be exponential.

## Common mistakes

- Returning the time when the **target** is popped: here there is no single target, you need all nodes.
- Forgetting the `-1` case when the graph isn't fully reachable.
- Treating edges as two-way: `[u, v, w]` only goes from `u` to `v`.
- Marking a node settled when it is **pushed** instead of when it is **popped**: a later, cheaper
  path would then be ignored.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [network-delay-time](https://leetcode.com/problems/network-delay-time/)
