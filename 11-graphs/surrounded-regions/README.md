# Surrounded Regions

**NeetCode 150** · Graphs · Medium · LeetCode #130

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A board holds `"X"` and `"O"` cells. A group of `"O"`s connected up/down/left/right is
**captured** if none of its cells is on the edge of the board, because then it's fully fenced in
by `"X"`s. Change every captured `"O"` to `"X"`, in place. Groups touching the edge stay as they are.

```python
def solve(self, board: List[List[str]]) -> None
```

**Example:**

```
before          after
X X X X X       X X X X X
X O O X O       X X X X O
X X X X O       X X X X O
X O X X X       X O X X X
```

The two `O`s in row 1 are fenced in; the right-hand pair and the bottom `O` touch the edge.

## Key idea

Deciding "is this region surrounded?" region by region is awkward. Flip it around: a region
**survives** exactly when it's connected to an edge `"O"`. So flood-fill from every edge `"O"`
and mark those cells safe (`"T"`). Whatever `"O"` is still unmarked afterwards must be
surrounded. Three simple passes, each cell touched a constant number of times.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Mark safe from the border:** for every `"O"` on the border, flood-fill its region and turn
   it into `"T"`.
2. **Capture:** in a final pass, every remaining `"O"` becomes `"X"`.
3. **Restore:** in the same pass, every `"T"` turns back into `"O"`.

## Visual

```mermaid
flowchart TD
    A["Look at each border cell"] --> B{"Is it O?"}
    B -->|"no"| A
    B -->|"yes"| C["Flood fill its region, mark every cell T"]
    C --> A
    A --> D["Final pass over every cell"]
    D --> E{"Cell value?"}
    E -->|"O"| F["Surrounded: set to X"]
    E -->|"T"| G["Safe: set back to O"]
    E -->|"X"| H["Leave it"]
```

Trace on the example:

| Pass | Cell | What happens |
|---|---|---|
| border | (1,4) `O` on right edge | flood: (1,4) → (2,4), both become `T` |
| border | (3,1) `O` on bottom edge | flood: just (3,1), becomes `T` |
| border | (1,1), (1,2) | not on the border, untouched |
| final | (1,1), (1,2) still `O` | captured → `X` |
| final | (1,4), (2,4), (3,1) are `T` | restored → `O` |

```
after the border pass
X X X X X
X O O X T
X X X X T
X T X X X
```

## Complexity

- **Time:** O(m · n). Each cell is flood-filled at most once and visited once in the final pass.
- **Space:** O(m · n) worst case for the flood-fill stack.

Brute force: for every `"O"` region, search it to see whether it reaches the border, then
capture it: up to O((m · n)²) if regions are re-explored from each cell.

## Common mistakes

- Flood-filling from interior `"O"`s and trying to decide afterwards: much messier than starting
  at the border.
- Doing the `"O" → "X"` and `"T" → "O"` changes in the wrong order across two passes, so the
  restored cells get captured too.
- Forgetting the corners or the last row/column when scanning the border.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [surrounded-regions](https://leetcode.com/problems/surrounded-regions/)
