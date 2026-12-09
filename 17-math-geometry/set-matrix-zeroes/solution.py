"""
Set Matrix Zeroes | NeetCode 150 | Math & Geometry | Medium | LeetCode #73
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: use the first row and first column of the matrix itself as the "this row /
this column must be zeroed" markers, with one extra flag for row 0 because cell
(0, 0) can only mark one of the two.
Time O(m * n), space O(1).
"""
from typing import List


class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        first_row_zero = False
        # Step 1: mark - for every zero, write 0 at the start of its row and column
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    if r == 0:
                        first_row_zero = True
                    else:
                        matrix[r][0] = 0
        # Step 2: fill the inner cells (row 1+, col 1+) using the markers
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0
        # Step 3: zero column 0 if cell (0, 0) says so
        if matrix[0][0] == 0:
            for r in range(rows):
                matrix[r][0] = 0
        # Step 4: row 0 last: zero it if the flag says so
        if first_row_zero:
            for c in range(cols):
                matrix[0][c] = 0


if __name__ == "__main__":
    s = Solution()

    m = [[4, 0, 2, 7], [3, 5, 6, 1], [8, 9, 0, 2]]  # zero in row 0 and inside
    s.setZeroes(m)
    assert m == [[0, 0, 0, 0], [3, 0, 0, 1], [0, 0, 0, 0]]

    m = [[2, 2, 2], [2, 0, 2], [2, 2, 2]]  # zero in the middle only
    s.setZeroes(m)
    assert m == [[2, 0, 2], [0, 0, 0], [2, 0, 2]]

    m = [[5, 0, 2, 3], [4, 6, 1, 0], [7, 8, 9, 1]]  # zero in row 0
    s.setZeroes(m)
    assert m == [[0, 0, 0, 0], [0, 0, 0, 0], [7, 0, 9, 0]]

    m = [[3, 4], [0, 5]]  # zero in column 0 only
    s.setZeroes(m)
    assert m == [[0, 4], [0, 0]]

    m = [[1, 2], [3, 4]]  # no zeros, nothing changes
    s.setZeroes(m)
    assert m == [[1, 2], [3, 4]]

    m = [[0]]
    s.setZeroes(m)
    assert m == [[0]]

    m = [[1, 2, 0], [4, 5, 6]]  # zero in row 0, last column
    s.setZeroes(m)
    assert m == [[0, 0, 0], [4, 5, 0]]
    print("all tests passed")
