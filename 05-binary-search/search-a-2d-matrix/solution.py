"""
Search a 2D Matrix | NeetCode 150 | Binary Search | Medium | LeetCode #74
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: rows are sorted and each row starts after the previous one ends, so reading
the matrix row by row gives one long sorted list of m * n numbers. Binary search
over positions 0..m*n-1 and convert a position to (row, col) with divmod.
Time O(log(m * n)), space O(1).
"""
from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Step 1: treat the matrix as one sorted list of rows * cols positions
        rows, cols = len(matrix), len(matrix[0])
        l, r = 0, rows * cols - 1
        while l <= r:
            m = (l + r) // 2
            # Step 2: turn the flat position back into a cell
            row, col = divmod(m, cols)
            value = matrix[row][col]
            # Step 3: ordinary binary search decision
            if value == target:
                return True
            if value < target:
                l = m + 1
            else:
                r = m - 1
        return False


if __name__ == "__main__":
    s = Solution()
    grid = [[2, 5, 9], [12, 15, 20], [23, 30, 41]]
    assert s.searchMatrix(grid, 30) is True
    assert s.searchMatrix(grid, 2) is True       # first cell
    assert s.searchMatrix(grid, 41) is True      # last cell
    assert s.searchMatrix(grid, 16) is False     # missing, inside the range
    assert s.searchMatrix(grid, 1) is False      # smaller than everything
    assert s.searchMatrix(grid, 50) is False     # bigger than everything
    assert s.searchMatrix([[4]], 4) is True      # 1 x 1
    assert s.searchMatrix([[1, 3, 5, 7]], 6) is False   # a single row
    print("all tests passed")
