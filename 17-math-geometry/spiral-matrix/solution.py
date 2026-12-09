"""
Spiral Matrix | NeetCode 150 | Math & Geometry | Medium | LeetCode #54
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: keep four walls (top, bottom, left, right). Walk the top row, the right
column, the bottom row and the left column, pulling the matching wall inward after
each side, until the walls cross.
Time O(m * n), space O(1) extra (the output list aside).
"""
from typing import List


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # Step 1: set the four walls around the part not yet visited
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        out = []
        while top <= bottom and left <= right:
            # Step 2: walk the top row left to right, then move the top wall down
            for c in range(left, right + 1):
                out.append(matrix[top][c])
            top += 1
            # Step 3: walk the right column top to bottom, then move the right wall left
            for r in range(top, bottom + 1):
                out.append(matrix[r][right])
            right -= 1
            # Step 4: stop if the walls crossed (a single row or column was left)
            if top > bottom or left > right:
                break
            # Step 5: walk the bottom row right to left, then the left column bottom to top
            for c in range(right, left - 1, -1):
                out.append(matrix[bottom][c])
            bottom -= 1
            for r in range(bottom, top - 1, -1):
                out.append(matrix[r][left])
            left += 1
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]) == [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]
    assert s.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8]]) == [1, 2, 3, 4, 8, 7, 6, 5]
    assert s.spiralOrder([[7]]) == [7]                       # single cell
    assert s.spiralOrder([[1, 2, 3]]) == [1, 2, 3]           # single row
    assert s.spiralOrder([[1], [2], [3]]) == [1, 2, 3]       # single column
    assert s.spiralOrder([[1, 2], [3, 4], [5, 6]]) == [1, 2, 4, 6, 5, 3]
    print("all tests passed")
