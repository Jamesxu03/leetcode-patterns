"""
Min Cost to Connect All Points | NeetCode 150 | Advanced Graphs | Medium | LeetCode #1584
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: this is a minimum spanning tree on a complete graph where the edge weight is the
Manhattan distance. Prim's algorithm grows the tree from point 0, always attaching the
outside point that is cheapest to reach (a min-heap picks it).
Time O(n^2 log n), space O(n^2) for the heap.
"""
import heapq
from typing import List


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        # Step 1: start the tree at point 0; the heap holds (cost to attach, point)
        heap = [(0, 0)]
        in_tree = set()
        total = 0
        while len(in_tree) < n:
            # Step 2: take the cheapest edge that reaches a point not yet in the tree
            cost, i = heapq.heappop(heap)
            if i in in_tree:
                continue  # stale entry: point already attached more cheaply
            in_tree.add(i)
            total += cost
            # Step 3: offer edges from the new point to every point still outside
            xi, yi = points[i]
            for j in range(n):
                if j not in in_tree:
                    xj, yj = points[j]
                    heapq.heappush(heap, (abs(xi - xj) + abs(yi - yj), j))
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.minCostConnectPoints([[0, 0]]) == 0                       # one point, nothing to join
    assert s.minCostConnectPoints([[0, 0], [2, 0]]) == 2
    assert s.minCostConnectPoints([[0, 0], [1, 1], [3, 0], [3, 3]]) == 8
    assert s.minCostConnectPoints([[0, 0], [0, 5], [0, 2]]) == 5       # points on a line
    assert s.minCostConnectPoints([[-1, -1], [1, 1]]) == 4             # negative coordinates
    print("all tests passed")
