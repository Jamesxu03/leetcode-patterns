"""
Unique Paths | NeetCode 150 | 2-D Dynamic Programming | Medium | LeetCode #62
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the number of paths from a cell to the finish = paths from the cell below +
paths from the cell to the right. Fill the grid from the bottom-right corner,
keeping only one row in memory because each row only needs the row below it.
Time O(m * n), space O(n).
"""


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Step 1: base row: from any cell in the bottom row there is exactly one path (keep going right)
        row = [1] * n
        # Step 2: build every row above from the row below it
        for _ in range(m - 1):
            new_row = [1] * n  # the last column also has exactly one path (keep going down)
            # Step 3: fill right to left: paths = paths from the right + paths from below
            for j in range(n - 2, -1, -1):
                new_row[j] = new_row[j + 1] + row[j]
            row = new_row
        # Step 4: the top-left cell holds the answer
        return row[0]


if __name__ == "__main__":
    s = Solution()
    assert s.uniquePaths(3, 4) == 10
    assert s.uniquePaths(1, 1) == 1       # start is the finish
    assert s.uniquePaths(1, 6) == 1       # single row: only one way
    assert s.uniquePaths(5, 1) == 1       # single column
    assert s.uniquePaths(2, 2) == 2
    assert s.uniquePaths(10, 10) == 48620  # C(18, 9)
    print("all tests passed")
