"""
Graph Valid Tree | NeetCode 150 | Graphs | Medium | LeetCode #261
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a tree on n nodes has exactly n - 1 edges AND is connected. With exactly
n - 1 edges, "connected" also rules out cycles. So check the edge count, then
BFS from node 0 and see whether every node gets reached.
Time O(n + E), space O(n + E).
"""
from collections import deque
from typing import List


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # Step 1: a tree must have exactly n - 1 edges
        if len(edges) != n - 1:
            return False
        # Step 2: build the undirected adjacency list
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        # Step 3: BFS from node 0, marking what we reach
        seen = {0}
        queue = deque([0])
        while queue:
            node = queue.popleft()
            for nb in adj[node]:
                if nb not in seen:
                    seen.add(nb)
                    queue.append(nb)
        # Step 4: connected means every node was reached
        return len(seen) == n


if __name__ == "__main__":
    s = Solution()
    assert s.validTree(5, [[0, 1], [1, 2], [1, 3], [3, 4]]) is True
    assert s.validTree(4, [[0, 1], [1, 2], [2, 0]]) is False      # n - 1 edges, but cycle + loose node
    assert s.validTree(4, [[0, 1], [2, 3]]) is False              # too few edges: two pieces
    assert s.validTree(1, []) is True                             # a single node is a tree
    assert s.validTree(3, [[0, 1], [1, 2], [2, 0]]) is False      # too many edges
    assert s.validTree(4, [[3, 2], [2, 1], [1, 0]]) is True       # a path
    print("all tests passed")
