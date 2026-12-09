"""
Valid Sudoku | NeetCode 150 | Arrays & Hashing | Medium | LeetCode #36
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: keep one set per row, one per column and one per 3x3 box. Visit every filled
cell once; if its digit is already in its row, column or box set, the board is invalid.
The box for cell (r, c) is (r // 3, c // 3).
Time O(81) = O(1), space O(81) = O(1).
"""
from collections import defaultdict
from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Step 1: one set of seen digits per row, per column, per 3x3 box
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)
        for r in range(9):
            for c in range(9):
                d = board[r][c]
                if d == ".":
                    continue
                # Step 2: find the box this cell belongs to
                box = (r // 3, c // 3)
                # Step 3: a repeat in the row, column or box means invalid
                if d in rows[r] or d in cols[c] or d in boxes[box]:
                    return False
                # Step 4: record the digit in all three sets
                rows[r].add(d)
                cols[c].add(d)
                boxes[box].add(d)
        return True


def make_board(lines: List[str]) -> List[List[str]]:
    """Build a 9x9 board from 9 strings of 9 characters ('.' = empty)."""
    return [list(line) for line in lines]


if __name__ == "__main__":
    s = Solution()
    empty = ["........."] * 9
    assert s.isValidSudoku(make_board(empty)) is True   # nothing filled in

    good = [
        "1.......9",
        ".2.......",
        "..3......",
        "...4.....",
        "....5....",
        ".....6...",
        "......7..",
        ".......8.",
        "9.......1",
    ]
    assert s.isValidSudoku(make_board(good)) is True

    row_clash = ["7...7...."] + ["........."] * 8      # two 7s in row 0
    assert s.isValidSudoku(make_board(row_clash)) is False

    col_clash = ["3........"] + ["........."] * 7 + ["3........"]   # two 3s in column 0
    assert s.isValidSudoku(make_board(col_clash)) is False

    box_clash = ["5........", "..5......"] + ["........."] * 7     # two 5s in the top-left box
    assert s.isValidSudoku(make_board(box_clash)) is False
    print("all tests passed")
