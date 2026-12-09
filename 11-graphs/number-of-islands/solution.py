"""
Number of Islands | NeetCode 150 | Graphs | Medium | LeetCode #200
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: scan the grid. Each time we meet land that no earlier island has claimed,
that is a new island: count it, then BFS from it and turn every connected land
cell into water so it is never counted again.
Time O(m * n), space O(min(m, n)) for the BFS queue (O(m * n) worst case).
"""
from collections import deque
from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        islands = 0

        def bfs(r: int, c: int) -> None:
            # Step 3: flood the whole island, sinking each land cell as it is queued
            queue = deque([(r, c)])
            grid[r][c] = "0"
            while queue:
                cr, cc = queue.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                        grid[nr][nc] = "0"
                        queue.append((nr, nc))

        # Step 1: visit every cell once
        for r in range(rows):
            for c in range(cols):
                # Step 2: unclaimed land means a new island
                if grid[r][c] == "1":
                    islands += 1
                    bfs(r, c)
        return islands


def to_grid(lines: List[str]) -> List[List[str]]:
    return [list(line) for line in lines]


if __name__ == "__main__":
    s = Solution()
    assert s.numIslands(to_grid(["1100", "0101", "1001"])) == 3
    assert s.numIslands(to_grid(["000", "000"])) == 0           # all water
    assert s.numIslands(to_grid(["111", "111"])) == 1           # all land
    assert s.numIslands(to_grid(["101", "010", "101"])) == 5    # diagonals do not connect
    assert s.numIslands(to_grid(["1"])) == 1
    print("all tests passed")
