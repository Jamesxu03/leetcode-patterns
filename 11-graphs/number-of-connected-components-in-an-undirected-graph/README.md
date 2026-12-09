# Number of Connected Components In An Undirected Graph

**NeetCode 150** · Graphs · Medium · LeetCode #323

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

There are `n` nodes labelled `0` to `n - 1` and a list of undirected edges. Group the nodes into
pieces where every node in a piece can reach every other node in it through edges. Return how
many pieces there are.

```python
def countComponents(self, n: int, edges: List[List[int]]) -> int
```

(Premium on LeetCode; this is the signature NeetCode uses.)

**Example:** `n = 6`, `edges = [[0, 1], [2, 3], [3, 4]]` → `3`: the pieces are `{0, 1}`,
`{2, 3, 4}` and `{5}`.

## Key idea

Use **union-find** (disjoint set union). Begin with `n` components, one per node. Each edge
either joins two different components, which reduces the count by exactly 1, or lands inside a
component that's already joined, which changes nothing. With path compression and union by
size, each operation is almost O(1). (A BFS/DFS from each unvisited node also works in O(n + E);
union-find just doesn't need an adjacency list.)

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Every node is its own root:** `parent[i] = i`, `size[i] = 1`.
2. **find(x):** walk up to the root, pointing nodes at their grandparents on the way (path compression).
3. **union(a, b):** find both roots; if equal return `False`; otherwise hang the smaller tree
   under the bigger one and return `True`.
4. **Count:** start at `n` and subtract 1 for every union that returns `True`.

## Visual

The union-find forest after all edges of the example (arrows point from a child to its parent):

```mermaid
flowchart TD
    N1["node 1"] -->|"parent"| N0["root 0"]
    N3["node 3"] -->|"parent"| N2["root 2"]
    N4["node 4"] -->|"parent"| N2
    N5["root 5, alone"]
```

Trace:

| Step | Edge | find(a), find(b) | Merged? | `parent` after (nodes 0..5) | Components |
|---|---|---|---|---|---|
| start | | | | 0 1 2 3 4 5 | 6 |
| 1 | (0, 1) | 0, 1 | yes: 1 under 0 | 0 **0** 2 3 4 5 | 5 |
| 2 | (2, 3) | 2, 3 | yes: 3 under 2 | 0 0 2 **2** 4 5 | 4 |
| 3 | (3, 4) | 2, 4 | yes: 4 under 2 (size 2 beats 1) | 0 0 2 2 **2** 5 | 3 |

## Complexity

- **Time:** O(n + E · α(n)), where α is the inverse Ackermann function (at most 4 in practice).
- **Space:** O(n) for `parent` and `size`.

Brute force: for each node, run a fresh search to label its component, O(n · (n + E)) without a
shared visited set.

## Common mistakes

- Subtracting 1 for every edge instead of only for edges that actually merge two components.
- Comparing `parent[a] == parent[b]` instead of `find(a) == find(b)`: parents aren't necessarily roots.
- Forgetting isolated nodes (they're components too, which starting the count at `n` handles).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [number-of-connected-components-in-an-undirected-graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/)
