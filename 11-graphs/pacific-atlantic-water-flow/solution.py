"""
Pacific Atlantic Water Flow | NeetCode 150 | Graphs | Medium | LeetCode #417
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: work backwards from the oceans. Start a search from every cell touching
the Pacific and walk "uphill" (to neighbours at least as high); everything we
reach can drain to the Pacific. Do the same for the Atlantic and intersect.
Time O(m * n), space O(m * n) for the two visited sets.
"""
from collections import deque
from typing import List, Set, Tuple


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])

        def climb(starts: List[Tuple[int, int]]) -> Set[Tuple[int, int]]:
            # Step 2: BFS uphill from the ocean's edge cells
            seen = set(starts)
            queue = deque(starts)
            while queue:
                r, c = queue.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen
                            and heights[nr][nc] >= heights[r][c]):
                        seen.add((nr, nc))
                        queue.append((nr, nc))
            return seen

        # Step 1: the edge cells for each ocean (Pacific: top + left, Atlantic: bottom + right)
        pac_start = [(0, c) for c in range(cols)] + [(r, 0) for r in range(1, rows)]
        atl_start = [(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows - 1)]
        pac = climb(pac_start)
        atl = climb(atl_start)
        # Step 3: cells reached from both oceans
        return [[r, c] for r in range(rows) for c in range(cols) if (r, c) in pac and (r, c) in atl]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.pacificAtlantic([[1, 2, 3],
                                     [8, 9, 4],
                                     [7, 6, 5]])) == [[0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1], [2, 2]]
    assert s.pacificAtlantic([[7]]) == [[0, 0]]                       # one cell touches both
    assert sorted(s.pacificAtlantic([[3, 3], [3, 3]])) == [[0, 0], [0, 1], [1, 0], [1, 1]]  # flat
    assert sorted(s.pacificAtlantic([[1, 2, 3]])) == [[0, 0], [0, 1], [0, 2]]  # one row: all edges
    assert sorted(s.pacificAtlantic([[5, 1, 1],
                                     [1, 1, 1],
                                     [1, 1, 5]])) == [[0, 0], [0, 1], [0, 2], [1, 0], [1, 1], [1, 2],
                                                      [2, 0], [2, 1], [2, 2]]
    assert sorted(s.pacificAtlantic([[1, 2],
                                     [3, 4]])) == [[0, 1], [1, 0], [1, 1]]   # low corner is Pacific-only
    print("all tests passed")
