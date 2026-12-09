"""
Swim In Rising Water | NeetCode 150 | Advanced Graphs | Hard | LeetCode #778
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the time a path needs is the highest cell on it. Run Dijkstra where a path's
cost is its maximum height instead of its sum: a min-heap always extends the path
whose worst cell is lowest, so the first time we pop the corner, that cost is optimal.
Time O(n^2 log n), space O(n^2).
"""
import heapq
from typing import List


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        # Step 1: heap of (highest cell on the path so far, row, col), starting top-left
        heap = [(grid[0][0], 0, 0)]
        seen = {(0, 0)}
        while heap:
            # Step 2: extend the path whose highest cell is lowest
            t, r, c = heapq.heappop(heap)
            if r == n - 1 and c == n - 1:
                return t
            # Step 3: step to unvisited neighbours; the new cost is the max so far
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    heapq.heappush(heap, (max(t, grid[nr][nc]), nr, nc))
        return -1  # unreachable for a valid grid


if __name__ == "__main__":
    s = Solution()
    assert s.swimInWater([[0]]) == 0                                     # already at the corner
    assert s.swimInWater([[0, 2], [1, 3]]) == 3                          # the corner itself is highest
    assert s.swimInWater([[0, 1, 2], [7, 8, 3], [6, 5, 4]]) == 4         # go around the high middle
    assert s.swimInWater([[3, 1], [2, 0]]) == 3                          # the start cell is highest
    assert s.swimInWater([[0, 5, 1], [2, 6, 3], [4, 8, 7]]) == 7         # top route beats the 8
    print("all tests passed")
