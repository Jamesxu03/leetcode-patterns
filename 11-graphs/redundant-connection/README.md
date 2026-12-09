# Redundant Connection

**NeetCode 150** · Graphs · Medium · LeetCode #684

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Someone took a tree with nodes `1` to `n` and added one extra undirected edge, giving `n` edges.
You get that edge list. Return an edge you can delete so the rest is a tree again; if several
edges would work, return the one that appears **last** in the list.

```python
def findRedundantConnection(self, edges: List[List[int]]) -> List[int]
```

**Example:** `edges = [[1, 2], [1, 3], [3, 4], [2, 4], [4, 5]]` → `[2, 4]`. The cycle is
1–2–4–3–1, and `[2, 4]` is the last of its edges in the list.

## Key idea

Add the edges one at a time with **union-find**. An edge whose two endpoints already have the
same root connects two nodes that were already connected, so it closes a cycle. Since there is
exactly one extra edge, the **first** edge that does this is the one that completes the only
cycle, and every other cycle edge came before it, so it's also the last valid answer in the list.
Re-checking connectivity with a fresh DFS for every edge would cost O(n²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Set up:** `parent[i] = i` for nodes `1..n` (index 0 unused), `rank` all 0.
2. **find(x):** follow parents to the root, with path compression.
3. **Same root?** For each edge `[a, b]`, if `find(a) == find(b)`, return `[a, b]`.
4. **Union:** otherwise attach the lower-rank root under the higher-rank one.

## Visual

The edges in input order; the fourth one finds both ends already connected:

```mermaid
flowchart LR
    N1["node 1"] -->|"edge 1"| N2["node 2"]
    N1 -->|"edge 2"| N3["node 3"]
    N3 -->|"edge 3"| N4["node 4"]
    N2 -->|"edge 4: same root, answer"| N4
    N4 -->|"edge 5: never reached"| N5["node 5"]
```

Trace:

| Step | Edge | find(a) | find(b) | Action | `parent[1..5]` after |
|---|---|---|---|---|---|
| start | | | | | 1 2 3 4 5 |
| 1 | [1, 2] | 1 | 2 | union: 2 under 1, rank of 1 → 1 | 1 **1** 3 4 5 |
| 2 | [1, 3] | 1 | 3 | union: 3 under 1 | 1 1 **1** 4 5 |
| 3 | [3, 4] | 1 | 4 | union: 4 under 1 | 1 1 1 **1** 5 |
| 4 | [2, 4] | 1 | 1 | same root → **return [2, 4]** | |

## Complexity

- **Time:** O(n · α(n)), effectively O(n): one find/union per edge.
- **Space:** O(n) for `parent` and `rank`.

Brute force: for each edge from last to first, remove it and check with DFS whether the rest is a
connected tree, O(n²).

## Common mistakes

- Sizing `parent` as `n` instead of `n + 1`: nodes are labelled from 1.
- Comparing `parent[a] == parent[b]` rather than the roots from `find`.
- Thinking you need to collect all cycle edges and pick the last one; the first edge that fails
  the union already is that edge.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [redundant-connection](https://leetcode.com/problems/redundant-connection/)
