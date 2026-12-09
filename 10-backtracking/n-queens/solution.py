"""
N Queens | NeetCode 150 | Backtracking | Hard | LeetCode #51
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: place exactly one queen per row, top to bottom. Keep three sets of what is
already attacked: columns, "/" diagonals (row + col is constant) and "\" diagonals
(row - col is constant), so checking a square is O(1). Undo each placement after.
Time O(n!), space O(n^2) for the board (the sets and recursion are O(n)).
"""
from typing import List


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # Step 1: attacked columns and diagonals, the board, and the answer list
        cols = set()
        pos_diag = set()   # row + col
        neg_diag = set()   # row - col
        board = [["."] * n for _ in range(n)]
        res = []

        def backtrack(r: int) -> None:
            # Step 2: base case - a queen sits in every row, save a copy of the board
            if r == n:
                res.append(["".join(row) for row in board])
                return
            for c in range(n):
                # Step 3: skip squares attacked by a queen in an earlier row
                if c in cols or (r + c) in pos_diag or (r - c) in neg_diag:
                    continue
                # Step 4: place the queen, fill the next row, then remove it
                cols.add(c)
                pos_diag.add(r + c)
                neg_diag.add(r - c)
                board[r][c] = "Q"
                backtrack(r + 1)
                cols.remove(c)
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)
                board[r][c] = "."

        backtrack(0)
        return res


if __name__ == "__main__":
    s = Solution()
    five = s.solveNQueens(5)
    assert len(five) == 10
    assert ["Q....", "..Q..", "....Q", ".Q...", "...Q."] in five   # first board found
    assert s.solveNQueens(1) == [["Q"]]                           # trivial board
    assert s.solveNQueens(2) == [] and s.solveNQueens(3) == []    # impossible sizes
    assert len(s.solveNQueens(6)) == 4
    assert len(s.solveNQueens(8)) == 92
    print("all tests passed")
