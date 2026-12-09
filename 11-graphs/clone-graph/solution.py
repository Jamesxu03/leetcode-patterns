"""
Clone Graph | NeetCode 150 | Graphs | Medium | LeetCode #133
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: DFS over the original graph with a map old node -> its copy. The first
time we reach a node we create its copy and store it BEFORE visiting the
neighbours, so cycles find the existing copy instead of looping forever.
Time O(V + E), space O(V) for the map and the recursion.
"""
from typing import Dict, List, Optional


class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List["Node"]] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        # Step 1: map from each original node to its copy
        old_to_new: Dict[Node, Node] = {}

        def dfs(cur: Node) -> Node:
            # Step 2: already copied? reuse that copy (this is what stops cycles)
            if cur in old_to_new:
                return old_to_new[cur]
            # Step 3: make the copy and register it before touching neighbours
            copy = Node(cur.val)
            old_to_new[cur] = copy
            # Step 4: copy each neighbour (recursively) and link it to this copy
            for nb in cur.neighbors:
                copy.neighbors.append(dfs(nb))
            return copy

        return dfs(node) if node else None


def build(adj: List[List[int]]) -> Optional[Node]:
    """Build a graph from a 1-indexed adjacency list; return node 1."""
    if not adj:
        return None
    nodes = [Node(i + 1) for i in range(len(adj))]
    for i, nbs in enumerate(adj):
        nodes[i].neighbors = [nodes[j - 1] for j in nbs]
    return nodes[0]


def to_adj(node: Optional[Node]) -> List[List[int]]:
    """Collect every reachable node and return the 1-indexed adjacency list."""
    if node is None:
        return []
    seen = {node.val: node}
    stack = [node]
    while stack:
        cur = stack.pop()
        for nb in cur.neighbors:
            if nb.val not in seen:
                seen[nb.val] = nb
                stack.append(nb)
    return [[nb.val for nb in seen[v].neighbors] for v in sorted(seen)]


def all_nodes(node: Optional[Node]) -> List[Node]:
    out, stack, seen = [], [node] if node else [], set()
    while stack:
        cur = stack.pop()
        if id(cur) in seen:
            continue
        seen.add(id(cur))
        out.append(cur)
        stack.extend(cur.neighbors)
    return out


if __name__ == "__main__":
    s = Solution()
    adj = [[2, 3], [1, 3], [2, 1, 4], [3]]          # triangle 1-2-3 with a tail 3-4
    original = build(adj)
    copy = s.cloneGraph(original)
    assert to_adj(copy) == adj                       # same shape
    old_ids = {id(n) for n in all_nodes(original)}
    assert all(id(n) not in old_ids for n in all_nodes(copy))  # no shared nodes
    assert s.cloneGraph(None) is None                # empty graph
    single = s.cloneGraph(build([[]]))
    assert single.val == 1 and single.neighbors == []  # one node, no edges
    assert to_adj(s.cloneGraph(build([[2], [1]]))) == [[2], [1]]  # two nodes
    print("all tests passed")
