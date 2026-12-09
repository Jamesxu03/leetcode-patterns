"""
Number of Connected Components In An Undirected Graph | NeetCode 150 | Graphs | Medium | LeetCode #323
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: union-find. Start with n separate components. Each edge that joins two
nodes with different roots merges two components into one, so the count drops
by 1; an edge inside one component changes nothing.
Time O(n + E * alpha(n)) (almost linear), space O(n).
"""
from typing import List


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Step 1: every node starts as its own root, each tree of size 1
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            # Step 2: follow parents up to the root, shortening the path as we go
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> bool:
            # Step 3: hang the smaller tree under the bigger one; False if already joined
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            return True

        # Step 4: each successful merge removes one component
        components = n
        for a, b in edges:
            if union(a, b):
                components -= 1
        return components


if __name__ == "__main__":
    s = Solution()
    assert s.countComponents(6, [[0, 1], [2, 3], [3, 4]]) == 3
    assert s.countComponents(4, []) == 4                          # no edges: all separate
    assert s.countComponents(3, [[0, 1], [1, 2], [2, 0]]) == 1    # cycle edge changes nothing
    assert s.countComponents(1, []) == 1
    assert s.countComponents(5, [[0, 4], [1, 3], [3, 2], [4, 0]]) == 2  # repeated edge
    print("all tests passed")
