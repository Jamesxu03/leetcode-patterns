"""
Surrounded Regions | NeetCode 150 | Graphs | Medium | LeetCode #130
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: flip the question. An "O" region survives only if it touches the border,
so flood-fill from every border "O" and mark those cells safe ("T"). Then every
"O" left is surrounded: turn it into "X", and turn the "T"s back into "O".
Time O(m * n), space O(m * n) worst case for the stack.
"""
from typing import List


class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """Capture surrounded regions in place."""
        rows, cols = len(board), len(board[0])

        def mark_safe(r: int, c: int) -> None:
            stack = [(r, c)]
            board[r][c] = "T"
            while stack:
                cr, cc = stack.pop()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                        board[nr][nc] = "T"
                        stack.append((nr, nc))

        # Step 1: flood-fill from every "O" on the border, marking it safe as "T"
        for r in range(rows):
            for c in range(cols):
                on_border = r in (0, rows - 1) or c in (0, cols - 1)
                if on_border and board[r][c] == "O":
                    mark_safe(r, c)
        # Step 2: any "O" still left can't reach the border, so capture it
        # Step 3: restore the safe cells back to "O"
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"


def grid(lines: List[str]) -> List[List[str]]:
    return [list(line) for line in lines]


if __name__ == "__main__":
    s = Solution()
    b = grid(["XXXXX", "XOOXO", "XXXXO", "XOXXX"])
    s.solve(b)
    assert b == grid(["XXXXX", "XXXXO", "XXXXO", "XOXXX"])
    b = grid(["XXX", "XOX", "XXX"])                 # single trapped O
    s.solve(b)
    assert b == grid(["XXX", "XXX", "XXX"])
    b = grid(["OOO", "OOO", "OOO"])                 # every O connects to the border
    s.solve(b)
    assert b == grid(["OOO", "OOO", "OOO"])
    b = grid(["XXXX", "XOOX", "XOXX", "XOXX"])      # interior O linked to a border O survives
    s.solve(b)
    assert b == grid(["XXXX", "XOOX", "XOXX", "XOXX"])
    b = grid(["O"])
    s.solve(b)
    assert b == grid(["O"])
    print("all tests passed")
