# N Queens

**NeetCode 150** · Backtracking · Hard · LeetCode #51

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Place `n` chess queens on an `n × n` board so that no two of them share a row, a column or a
diagonal (so none can capture another). Return every such arrangement, each drawn as `n`
strings where `Q` is a queen and `.` is an empty square.

```python
def solveNQueens(self, n: int) -> List[List[str]]
```

**Example:** `n = 5` → 10 boards. One of them:

```
Q . . . .
. . Q . .
. . . . Q
. Q . . .
. . . Q .
```

## Key idea

Every row must hold exactly one queen, so decide **row by row**: for row `r`, try each column.
To check "is this square attacked?" in O(1), keep three sets: used **columns**, used `/`
diagonals (all squares on one have the same `r + c`) and used `\` diagonals (same `r - c`).
Brute force over all ways to put n queens on n² squares is astronomically larger; going row by
row with instant pruning cuts it to at most n! partial boards.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Set up:** the sets `cols`, `pos_diag` (r + c), `neg_diag` (r − c), an all-`.` board, `res`.
2. **Base case:** when `r == n`, every row has a queen: save the board as strings.
3. **Skip attacked squares:** for each column `c`, `continue` if `c`, `r + c` or `r − c` is
   already in its set.
4. **Place, recurse, remove:** add to all three sets, write `Q`, call `backtrack(r + 1)`, then
   undo all four changes.

## Visual

What `backtrack(r)` does for each row:

```mermaid
flowchart TD
    A["backtrack at row r"] --> B{"r equals n?"}
    B -->|"yes"| C["save board, return"]
    B -->|"no"| D["try next column c"]
    D --> E{"c, r+c or r-c already used?"}
    E -->|"yes"| D
    E -->|"no"| F["place queen, add to 3 sets"]
    F --> G["backtrack at row r+1"]
    G --> H["remove queen, take out of 3 sets"]
    H --> I{"more columns in this row?"}
    I -->|"yes"| D
    I -->|"no"| J["return to row r-1"]
```

Trace for `n = 5` up to the first full board (sets shown *after* placing):

| Row r | Columns tried → reason rejected | Placed at | `cols` | `pos_diag` (r+c) | `neg_diag` (r−c) |
|---|---|---|---|---|---|
| 0 | c0 ok | (0,0) | {0} | {0} | {0} |
| 1 | c0 column, c1 r−c = 0 | (1,2) | {0,2} | {0,3} | {0,−1} |
| 2 | c0 column, c1 r+c = 3, c2 column, c3 r−c = −1 | (2,4) | {0,2,4} | {0,3,6} | {0,−1,−2} |
| 3 | c0 column | (3,1) | {0,2,4,1} | {0,3,6,4} | {0,−1,−2,2} |
| 4 | c0, c1, c2 column | (4,3) | {0,1,2,3,4} | {0,3,6,4,7} | {0,−1,−2,2,1} |
| 5 | r == n → **save board** | | | | |

After saving, the search undoes (4,3), keeps trying columns, backs up to earlier rows, and so
on until it has found all 10 boards.

```
r - c is constant along "\" :      r + c is constant along "/" :
 0 -1 -2 -3 -4                     0  1  2  3  4
 1  0 -1 -2 -3                     1  2  3  4  5
 2  1  0 -1 -2                     2  3  4  5  6
```

## Complexity

- **Time:** O(n!). Row 0 has n choices, row 1 at most n − 1 safe columns, and so on; each full
  board also costs O(n²) to copy out.
- **Space:** O(n²) for the board; the sets and the recursion are O(n).

Brute force: choose n of the n² squares and test each choice, C(n², n) options, which is
hopeless beyond tiny n.

## Common mistakes

- Mixing up the diagonals: `r + c` and `r − c` each describe one direction; using `r + c` twice
  misses half the attacks.
- Forgetting to remove the queen from *all three* sets (and the board) when backtracking.
- Saving `board` itself instead of a fresh list of strings: later changes overwrite the answer.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [n-queens](https://leetcode.com/problems/n-queens/)
