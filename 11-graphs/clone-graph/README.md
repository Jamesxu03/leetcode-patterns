# Clone Graph

**NeetCode 150** · Graphs · Medium · LeetCode #133

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You're handed one node of a connected, undirected graph. Each node has an integer value and a
list of neighbour nodes. Build a completely separate copy (a deep copy) of the whole graph, with
the same values and the same connections, and return the copy of the node you were given.
None of the copied nodes may be one of the original objects.

```python
def cloneGraph(self, node: Optional['Node']) -> Optional['Node']
```

**Example:** a triangle 1–2–3 with an extra node 4 hanging off 3 (adjacency list
`[[2, 3], [1, 3], [2, 1, 4], [3]]`) → a new graph with the same adjacency list, made of new objects.

## Key idea

Walk the graph with DFS and keep a map **original node → its copy**. The map does two jobs: it
lets a later edge find the copy that already exists, and it acts as the visited set, so cycles
(1 → 2 → 3 → 1) stop instead of looping forever. The crucial detail is to put a node's copy in
the map **before** recursing into its neighbours.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Set up** `old_to_new = {}`.
2. **Already copied?** If `cur` is in the map, return its copy.
3. **Copy and register:** create `Node(cur.val)` and store it in the map right away.
4. **Copy the neighbours:** for each neighbour, append `dfs(neighbour)` to the copy's list.

Return `dfs(node)`, or `None` for an empty graph.

## Visual

DFS calls on the example graph, starting from node 1:

```mermaid
flowchart TD
    A["dfs 1: new copy 1"] --> B["dfs 2: new copy 2"]
    B --> C["neighbour 1: in map, reuse copy 1"]
    B --> D["dfs 3: new copy 3"]
    D --> E["neighbour 2: in map, reuse copy 2"]
    D --> F["neighbour 1: in map, reuse copy 1"]
    D --> G["dfs 4: new copy 4"]
    G --> H["neighbour 3: in map, reuse copy 3"]
    A --> I["neighbour 3: in map, reuse copy 3"]
```

Trace:

| Step | Call | In map already? | Action | Map keys after |
|---|---|---|---|---|
| 1 | dfs(1) | no | create 1′ | {1} |
| 2 | dfs(2) (from 1) | no | create 2′ | {1, 2} |
| 3 | dfs(1) (from 2) | yes | 2′ links to 1′ | {1, 2} |
| 4 | dfs(3) (from 2) | no | create 3′; 2′ links to 3′ | {1, 2, 3} |
| 5 | dfs(2), dfs(1) (from 3) | yes | 3′ links to 2′, 1′ | {1, 2, 3} |
| 6 | dfs(4) (from 3) | no | create 4′; 3′ links to 4′ | {1, 2, 3, 4} |
| 7 | dfs(3) (from 4) | yes | 4′ links to 3′ | {1, 2, 3, 4} |
| 8 | dfs(3) (from 1) | yes | 1′ links to 2′ (step 2), 3′ | done |

```
original            copy (new objects)
  1 --- 2             1' --- 2'
   \   /                \   /
     3                    3'
     |                    |
     4                    4'
```

## Complexity

- **Time:** O(V + E). Each node is copied once and each edge is followed once from each end.
- **Space:** O(V) for the map and the recursion depth.

There isn't a meaningfully worse "brute force" here: without the map you either loop forever on
cycles or create several copies of the same node.

## Common mistakes

- Adding the copy to the map *after* visiting the neighbours: the cycle back to this node
  creates a second copy (or recurses forever).
- Returning the original node or reusing original neighbour objects in the copy (a shallow copy).
- Not handling `node is None`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [clone-graph](https://leetcode.com/problems/clone-graph/)
