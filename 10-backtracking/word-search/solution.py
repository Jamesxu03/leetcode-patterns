"""
Word Search | NeetCode 150 | Backtracking | Medium | LeetCode #79
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: try every cell as the start. From a cell that matches word[i], step to the
4 neighbours looking for word[i + 1]. Mark the cell while it is on the current
path so it can't be reused, and unmark it when backing out.
Time O(m * n * 4^L) worst case (L = word length; really 3^L after the first step), space O(L).
"""
from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int, i: int) -> bool:
            # Step 2: base case - every letter of the word has been matched
            if i == len(word):
                return True
            # Step 3: dead end - off the grid, wrong letter, or already on the path
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[i]:
                return False
            # Step 4: choose this cell (mark it), try all 4 neighbours for the next letter
            saved = board[r][c]
            board[r][c] = "#"
            found = (dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or
                     dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1))
            # Step 5: un-choose - restore the letter so other paths can use it
            board[r][c] = saved
            return found

        # Step 1: every cell is a possible starting point
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False


if __name__ == "__main__":
    s = Solution()
    grid = [["C", "A", "T"],
            ["A", "X", "S"]]
    assert s.exist([row[:] for row in grid], "CATS") is True     # needs a backtrack first
    assert s.exist([row[:] for row in grid], "CAX") is True      # path turns a corner
    assert s.exist([row[:] for row in grid], "CAC") is False     # can't reuse the C
    assert s.exist([row[:] for row in grid], "TAXI") is False    # letter not on the board
    assert s.exist([["Q"]], "Q") is True                         # 1x1 board
    original = [row[:] for row in grid]
    s.exist(grid, "SXA")
    assert grid == original                                      # board restored afterwards
    print("all tests passed")
