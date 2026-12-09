# Graph Valid Tree

**NeetCode 150** · Graphs · Medium · LeetCode #261

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have `n` nodes labelled `0` to `n - 1` and a list of undirected edges between them. Decide
whether these edges form a single tree: every node is connected to every other one, and there
are no loops.

```python
def validTree(self, n: int, edges: List[List[int]]) -> bool
```

(Premium on LeetCode; this is the signature NeetCode uses.)

**Example:** `n = 5`, `edges = [[0, 1], [1, 2], [1, 3], [3, 4]]` → `True`.
With `n = 4`, `edges = [[0, 1], [1, 2], [2, 0]]` → `False` (a triangle, and node 3 is alone).

## Key idea

A tree on `n` nodes has **exactly `n - 1` edges** and is **connected**. Those two facts together
are enough: a connected graph with `n - 1` edges can't contain a cycle (a cycle would "waste" an
edge, leaving too few to connect everything). So first compare the edge count, then do one BFS
from node 0 and check that it reaches all `n` nodes. No explicit cycle detection needed.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Edge count:** if `len(edges) != n - 1`, return `False`.
2. **Adjacency list:** add each edge in both directions.
3. **BFS from 0:** standard BFS with a `seen` set.
4. **Connected?** Return `len(seen) == n`.

## Visual

```mermaid
flowchart TD
    A["n nodes, list of edges"] --> B{"Exactly n - 1 edges?"}
    B -->|"no"| C["False: too few to connect, or too many so a cycle"]
    B -->|"yes"| D["BFS from node 0"]
    D --> E{"Reached all n nodes?"}
    E -->|"yes"| F["True: connected with n - 1 edges, so a tree"]
    E -->|"no"| G["False: some part is cut off, and a cycle used an edge"]
```

Trace for `n = 5`, `edges = [[0, 1], [1, 2], [1, 3], [3, 4]]` (4 edges = n − 1, so BFS runs):

| Step | Pop | New neighbours added | `seen` after | Queue after |
|---|---|---|---|---|
| start | | | {0} | 0 |
| 1 | 0 | 1 | {0, 1} | 1 |
| 2 | 1 | 2, 3 | {0, 1, 2, 3} | 2, 3 |
| 3 | 2 | none | same | 3 |
| 4 | 3 | 4 | {0, 1, 2, 3, 4} | 4 |
| 5 | 4 | none | 5 nodes = n | empty → **True** |

```
valid tree               3 edges, but not a tree (n = 4)
    0                       0 --- 1
    |                        \   /
    1                          2        3   <- never reached
   / \
  2   3
      |
      4
```

## Complexity

- **Time:** O(n + E). Building the list and one BFS (and E is n − 1 whenever BFS runs).
- **Space:** O(n + E) for the adjacency list, the `seen` set and the queue.

Brute force: for every edge, remove it and check whether its endpoints are still connected (a
cycle edge), plus a connectivity check, O(E · (n + E)).

## Common mistakes

- Only checking for cycles and forgetting connectivity (a forest of two trees has no cycle).
- Adding each edge in one direction only, so BFS can't walk back along it.
- Using a directed-graph cycle check: in an undirected graph, going straight back to the parent
  looks like a cycle unless you track the parent.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [graph-valid-tree](https://leetcode.com/problems/graph-valid-tree/)
