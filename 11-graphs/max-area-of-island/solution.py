"""
Max Area of Island | NeetCode 150 | Graphs | Medium | LeetCode #695
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: same flood fill as Number of Islands, but the fill also counts the cells
it visits. Each island's count is its area; keep the largest. Visited land is
set to 0 so no cell is counted twice.
Time O(m * n), space O(m * n) worst case for the explicit DFS stack.
"""
from typing import List


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        best = 0

        def area_from(r: int, c: int) -> int:
            # Step 3: iterative DFS that sinks and counts every connected land cell
            stack = [(r, c)]
            grid[r][c] = 0
            area = 0
            while stack:
                cr, cc = stack.pop()
                area += 1
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        stack.append((nr, nc))
            return area

        # Step 1: visit every cell once
        for r in range(rows):
            for c in range(cols):
                # Step 2: unvisited land starts a new island
                if grid[r][c] == 1:
                    # Step 4: keep the biggest area seen so far
                    best = max(best, area_from(r, c))
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxAreaOfIsland([[0, 1, 1, 0],
                              [1, 1, 0, 0],
                              [0, 0, 0, 1]]) == 4
    assert s.maxAreaOfIsland([[0, 0], [0, 0]]) == 0          # no land
    assert s.maxAreaOfIsland([[1]]) == 1                     # one cell
    assert s.maxAreaOfIsland([[1, 0, 1],
                              [0, 1, 0],
                              [1, 0, 1]]) == 1               # diagonals do not connect
    assert s.maxAreaOfIsland([[1, 1, 1],
                              [1, 0, 1],
                              [1, 1, 0]]) == 7               # ring shape
    print("all tests passed")
