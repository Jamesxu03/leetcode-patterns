"""
Longest Increasing Path In a Matrix | NeetCode 150 | 2-D Dynamic Programming | Hard | LeetCode #329
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: best[r][c] = length of the longest strictly increasing path that starts at (r, c).
It is 1 + the best of any larger neighbour. DFS from every cell and cache each answer,
so every cell is solved once. No visited set is needed: values strictly increase, so no cycles.
Time O(rows * cols), space O(rows * cols).
"""
from typing import List


class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        # Step 1: cache of solved cells: (r, c) -> longest path starting there
        best = {}

        def dfs(r: int, c: int) -> int:
            if (r, c) in best:
                return best[(r, c)]
            # Step 2: a cell alone is a path of length 1
            length = 1
            # Step 3: try each of the 4 neighbours that holds a strictly bigger value
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                    length = max(length, 1 + dfs(nr, nc))
            # Step 4: cache the answer so this cell is never solved twice
            best[(r, c)] = length
            return length

        # Step 5: a path can start anywhere, so take the max over all cells
        return max(dfs(r, c) for r in range(rows) for c in range(cols))


if __name__ == "__main__":
    s = Solution()
    assert s.longestIncreasingPath([[5, 4, 7], [6, 1, 8], [2, 3, 9]]) == 5  # 1 -> 4 -> 7 -> 8 -> 9
    assert s.longestIncreasingPath([[7]]) == 1                              # single cell
    assert s.longestIncreasingPath([[2, 2], [2, 2]]) == 1                   # equal values don't count
    assert s.longestIncreasingPath([[1, 2, 3], [6, 5, 4], [7, 8, 9]]) == 9  # snake through all cells
    assert s.longestIncreasingPath([[3, 1, 2]]) == 2
    print("all tests passed")
