# Valid Sudoku

**NeetCode 150** · Arrays & Hashing · Medium · LeetCode #36

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a 9×9 grid of strings: a digit `"1"`–`"9"` or `"."` for an empty cell. Check only the
cells that are filled: no digit may appear twice in the same row, the same column, or the same
3×3 block. You don't have to solve the puzzle or check that it's solvable.

```python
def isValidSudoku(self, board: List[List[str]]) -> bool
```

**Example:** a board whose only filled cells are a `5` at (0, 0) and another `5` at (1, 2) →
`False`: they're in different rows and columns but in the same top-left 3×3 block.

## Key idea

Keep a **set for every row, every column, and every 3×3 box**, and visit each cell once. The
trick is naming the box: cell `(r, c)` lives in box `(r // 3, c // 3)`. Checking each row, then
each column, then each box in three separate sweeps also works, but one sweep with 27 sets is
cleaner.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **One set per unit:** `rows`, `cols`, `boxes` as `defaultdict(set)`.
2. **Find the box:** for a filled cell `(r, c)`, its box key is `(r // 3, c // 3)`.
3. **Check for a repeat:** if the digit is already in `rows[r]`, `cols[c]` or `boxes[box]`, return `False`.
4. **Record the digit:** add it to all three sets. If every cell passes, return `True`.

## Visual

```mermaid
flowchart TD
    A["Next cell r, c"] --> B{"Is it empty?"}
    B -->|"yes"| A
    B -->|"no"| C["box = (r // 3, c // 3)"]
    C --> D{"digit already in row r, column c, or box?"}
    D -->|"yes"| E["Return False"]
    D -->|"no"| F["Add digit to row, column and box sets"]
    F --> G{"More cells?"}
    G -->|"yes"| A
    G -->|"no"| H["Return True"]
```

Trace for a board with only `5` at (0, 0) and `5` at (1, 2):

| Step | cell (r, c) | digit | box | rows[r] | cols[c] | boxes[box] | Repeat? |
|---|---|---|---|---|---|---|---|
| 1 | (0, 0) | 5 | (0, 0) | `{}` | `{}` | `{}` | no → add |
| 2 | (1, 2) | 5 | (0, 0) | `{}` | `{}` | `{5}` | **yes** (box) → `False` |

How cells map to boxes (`r // 3, c // 3`):

```
        c: 0 1 2 | 3 4 5 | 6 7 8
r 0-2:   (0,0)   | (0,1) | (0,2)
r 3-5:   (1,0)   | (1,1) | (1,2)
r 6-8:   (2,0)   | (2,1) | (2,2)

row 0:  5 . . | . . .
row 1:  . . 5 | . . .     ← same box (0,0) as the 5 above
```

## Complexity

- **Time:** O(81) = O(1). Every cell is visited once; each set check is O(1).
- **Space:** O(81) = O(1). At most 9 digits in each of 27 sets.

For a general n×n board this is O(n²) time and space. Three separate sweeps (rows, columns,
boxes) have the same complexity, just more code.

## Common mistakes

- Wrong box index, e.g. `r // 3 + c // 3` (several boxes collide) instead of the pair `(r // 3, c // 3)`
  or `(r // 3) * 3 + c // 3`.
- Adding `"."` to the sets, so two empty cells look like a repeat.
- Trying to solve the puzzle: only the filled cells need to be consistent.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [valid-sudoku](https://leetcode.com/problems/valid-sudoku/)
