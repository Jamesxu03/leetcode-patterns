"""
Rotting Oranges | NeetCode 150 | Graphs | Medium | LeetCode #994
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: multi-source BFS. All rotten oranges start in the queue; each BFS "layer"
is one minute, in which every rotten orange rots its fresh neighbours. Count
the fresh oranges so we know at the end whether some could never be reached.
Time O(m * n), space O(m * n) for the queue.
"""
from collections import deque
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        # Step 1: queue every rotten orange and count the fresh ones
        queue = deque()
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        minutes = 0
        # Step 2: process one whole layer per minute, while fresh oranges remain
        while queue and fresh > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    # Step 3: rot a fresh neighbour and queue it for the next minute
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))
            minutes += 1
        # Step 4: any fresh orange left was unreachable
        return minutes if fresh == 0 else -1


if __name__ == "__main__":
    s = Solution()
    assert s.orangesRotting([[1, 1, 0],
                             [0, 2, 1],
                             [1, 1, 1]]) == 2
    assert s.orangesRotting([[0, 0], [0, 0]]) == 0        # no oranges at all
    assert s.orangesRotting([[2, 2], [0, 2]]) == 0        # nothing fresh to rot
    assert s.orangesRotting([[2, 0, 1]]) == -1            # fresh orange cut off by an empty cell
    assert s.orangesRotting([[2, 1, 1, 1, 1]]) == 4       # one per minute along a line
    assert s.orangesRotting([[1]]) == -1                  # fresh, but no rotten source
    print("all tests passed")
