# Word Search

**NeetCode 150** · Backtracking · Medium · LeetCode #79

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a grid of letters and a word. Decide whether you can spell the word by starting on some
cell and repeatedly stepping up, down, left or right to a neighbouring cell, picking up one
letter per cell. No cell may be used twice within the same spelling.

```python
def exist(self, board: List[List[str]], word: str) -> bool
```

**Example:** the board below and `word = "CATS"` → `True` (C → A → T along the top row, then down to S).

```
C A T
A X S
```

## Key idea

This is DFS with backtracking from every possible start cell. From a cell matching `word[i]`,
try the four neighbours for `word[i + 1]`. The cell must be **marked while it's on the current
path** (so the path can't loop back onto it) and **unmarked when we back out** (so a different
path may use it). Overwriting the letter with `#` and restoring it does this without an extra set.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Try every start cell:** the outer double loop calls `dfs(r, c, 0)` and returns `True` on
   the first success.
2. **Base case:** if `i == len(word)`, every letter has been matched: `True`.
3. **Dead end:** out of bounds, or the cell's letter isn't `word[i]` (this also covers cells
   already marked `#`): `False`.
4. **Choose:** remember the letter, mark the cell `#`, and try the 4 neighbours with `i + 1`.
5. **Un-choose:** put the letter back and return whether any neighbour succeeded.

## Visual

DFS from the `C` at row 0, col 0 for `"CATS"` (neighbour order: down, up, right, left):

```mermaid
flowchart TD
    A["r0 c0 is C, matches letter 0"] -->|"down"| B["r1 c0 is A, matches letter 1"]
    B -->|"all neighbours"| C["no T next to r1 c0: back out, unmark"]
    A -->|"right"| D["r0 c1 is A, matches letter 1"]
    D -->|"down"| E["r1 c1 is X, not T"]
    D -->|"right"| F["r0 c2 is T, matches letter 2"]
    F -->|"down"| G["r1 c2 is S, matches letter 3"]
    G --> H["i = 4 = len of word: True"]
```

Trace (`#` marks the cells on the current path):

| Step | Cell | Need `word[i]` | Board letter | Result | Path on board |
|---|---|---|---|---|---|
| 1 | (0,0) | C (i=0) | C | match, mark | `# A T / A X S` |
| 2 | (1,0) | A (i=1) | A | match, mark | `# A T / # X S` |
| 3 | neighbours of (1,0) | T (i=2) | out, `#`, X, out | all fail → unmark (1,0) | `# A T / A X S` |
| 4 | (0,1) | A (i=1) | A | match, mark | `# # T / A X S` |
| 5 | (1,1) | T (i=2) | X | fail | same |
| 6 | (0,2) | T (i=2) | T | match, mark | `# # # / A X S` |
| 7 | (1,2) | S (i=3) | S | match, mark | `# # # / A X #` |
| 8 | next call | i = 4 | | **True**, letters restored on the way out | `C A T / A X S` |

## Complexity

- **Time:** O(m · n · 3^L) with L = word length: every cell can start, and after the first
  step each cell has at most 3 unvisited neighbours to try.
- **Space:** O(L) for the recursion depth (marking in place needs no visited set).

Brute force (list every path of length L anywhere in the grid, then compare) is the same idea
without the early "wrong letter" cut-off, so it explores 4^L paths from every cell.

## Common mistakes

- Not restoring the letter after the recursive calls, so later start cells see a damaged board.
- Using a global `visited` set that is never cleared on backtrack: valid paths through a cell
  get blocked after one failed attempt.
- Checking `i == len(word)` *after* the bounds check: a word ending on an edge cell then fails
  when the next call steps off the grid.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [word-search](https://leetcode.com/problems/word-search/)
