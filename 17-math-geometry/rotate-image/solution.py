"""
Rotate Image | NeetCode 150 | Math & Geometry | Medium | LeetCode #48
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a 90-degree clockwise turn equals two simple in-place moves: transpose the
matrix (swap across the main diagonal), then reverse every row.
Time O(n^2), space O(1).
"""
from typing import List


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        # Step 1: transpose - swap each cell above the diagonal with its mirror below it
        for r in range(n):
            for c in range(r + 1, n):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
        # Step 2: reverse each row, which turns the transpose into a clockwise rotation
        for row in matrix:
            row.reverse()


if __name__ == "__main__":
    s = Solution()

    m = [[1, 2], [3, 4]]
    s.rotate(m)
    assert m == [[3, 1], [4, 2]]

    m = [[3, 8, 1], [6, 0, 4], [2, 7, 5]]
    s.rotate(m)
    assert m == [[2, 6, 3], [7, 0, 8], [5, 4, 1]]

    m = [[42]]  # 1 x 1 stays the same
    s.rotate(m)
    assert m == [[42]]

    m = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    s.rotate(m)
    assert m == [[13, 9, 5, 1], [14, 10, 6, 2], [15, 11, 7, 3], [16, 12, 8, 4]]

    m = [[-1, 0], [0, -1]]  # negatives, rotate four times returns the original
    for _ in range(4):
        s.rotate(m)
    assert m == [[-1, 0], [0, -1]]
    print("all tests passed")
