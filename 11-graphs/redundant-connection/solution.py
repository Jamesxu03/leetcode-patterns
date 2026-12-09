"""
Redundant Connection | NeetCode 150 | Graphs | Medium | LeetCode #684
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: add the edges one by one with union-find. The first edge whose two ends
already share a root closes a cycle, so it is the extra edge. Because the graph
was a tree plus exactly one edge, that is also the last such edge in the input.
Time O(n * alpha(n)) (almost linear), space O(n).
"""
from typing import List


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # Step 1: nodes are labelled 1..n; each one starts as its own root
        n = len(edges)
        parent = list(range(n + 1))
        rank = [0] * (n + 1)

        def find(x: int) -> int:
            # Step 2: find the root, compressing the path on the way
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in edges:
            ra, rb = find(a), find(b)
            # Step 3: same root already -> this edge closes a cycle
            if ra == rb:
                return [a, b]
            # Step 4: otherwise merge the two trees (union by rank)
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1
        return []


if __name__ == "__main__":
    s = Solution()
    assert s.findRedundantConnection([[1, 2], [1, 3], [3, 4], [2, 4], [4, 5]]) == [2, 4]
    assert s.findRedundantConnection([[1, 2], [2, 3], [1, 3]]) == [1, 3]   # smallest cycle
    assert s.findRedundantConnection([[2, 3], [1, 2], [3, 1], [3, 4]]) == [3, 1]
    assert s.findRedundantConnection([[1, 4], [3, 4], [1, 3], [1, 2], [4, 5]]) == [1, 3]
    assert s.findRedundantConnection([[1, 2], [1, 2]]) == [1, 2]           # doubled edge
    print("all tests passed")
