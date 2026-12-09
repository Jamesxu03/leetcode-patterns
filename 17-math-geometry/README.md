# Math & Geometry

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- The input is a **grid you must transform in place** (rotate, walk in a spiral, wipe rows and columns).
- Numbers come as **digit lists or strings** and you must do school arithmetic by hand (add one,
  multiply), usually because the values are too big for normal integers.
- A process **repeats on a number** (digit-square sums, powers) and you need to notice a cycle or a
  shortcut like repeated squaring.
- Points on a plane where a shape (square, rectangle) is **fixed by a couple of its corners**.

## Core idea
There's no single algorithm here: these problems reward careful simulation plus one small piece of
math that removes extra work. For grids, keep explicit **boundaries or markers** (four walls for a
spiral, the first row and column as flags) so you never need a copy. For arithmetic, work
**digit by digit from the least significant end** and push the carry along. For repeated
processes, look for a **mathematical identity**: a rotation is a transpose plus a row flip, x¹³ is
x⁸ · x⁴ · x¹, a square is fixed by its diagonal. Most solutions end up O(size of input) time and
O(1) extra space.

## How it runs
Picking the technique:

```mermaid
flowchart TD
    A["Read the problem"] --> B{"In-place grid change?"}
    B -->|"yes"| C{"Rotate, walk or wipe?"}
    C -->|"rotate"| D["Transpose, then reverse each row"]
    C -->|"walk"| E["Four walls: top, bottom, left, right"]
    C -->|"wipe"| F["Use row 0 and column 0 as markers"]
    B -->|"no"| G{"Digits or big numbers?"}
    G -->|"yes"| H["Digit loop from the right with a carry"]
    G -->|"no"| I{"Repeated process or power?"}
    I -->|"power"| J["Square the base, read exponent bits"]
    I -->|"cycle"| K["Slow and fast pointers"]
    I -->|"geometry"| L["Fix a diagonal, count the other corners"]
```

## Code template
Two templates cover most of the category.

```python
# Grid boundary walk (spiral-style traversal)
def walk(matrix):
    # Step 1: set the four walls
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
    out = []
    while top <= bottom and left <= right:
        # Step 2: process one side, then move that wall inward
        for c in range(left, right + 1):
            out.append(matrix[top][c])
        top += 1
        # ... the other three sides, checking that the walls haven't crossed
    return out


# Digit-by-digit arithmetic with a carry (lowest digit first)
def add_digits(a, b):
    # Step 1: walk both numbers from the last digit
    i, j, carry, out = len(a) - 1, len(b) - 1, 0, []
    while i >= 0 or j >= 0 or carry:
        # Step 2: column sum plus carry
        total = carry + (a[i] if i >= 0 else 0) + (b[j] if j >= 0 else 0)
        # Step 3: keep one digit, carry the rest
        out.append(total % 10)
        carry = total // 10
        i, j = i - 1, j - 1
    # Step 4: digits were produced lowest first
    return out[::-1]
```

## Example walkthrough
[Spiral Matrix](spiral-matrix/README.md) on a 4 x 3 grid:

```
  1 →  2 →  3        walls start at top=0, bottom=3, left=0, right=2
            ↓
  4 →  5    6        lap 1: top row (1 2 3), right column (6 9 12),
  ↑    ↓    ↓               bottom row (11 10), left column (7 4)
  7    8    9        lap 2: walls are now top=1, bottom=2, left=1, right=1
  ↑         ↓               top row (5), right column (8)
 10 ← 11 ← 12        then left > right, so stop
```

1. Walls `top=0, bottom=3, left=0, right=2`. Read row 0: `1, 2, 3`; `top` becomes 1.
2. Read column 2 from row 1 to 3: `6, 9, 12`; `right` becomes 1.
3. Walls haven't crossed, so read row 3 backwards: `11, 10` (`bottom` 2), then column 0 upwards:
   `7, 4` (`left` 1).
4. Second lap: row 1 gives `5` (`top` 2), column 1 gives `8` (`right` 0). Now `left > right`: done.

Result: `[1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]`.

## Common mistakes
- Writing results into the grid while you still need the original values (Set Matrix Zeroes,
  Rotate Image): decide the order of passes first.
- Off-by-one in backward `range`s: `range(right, left - 1, -1)` includes `left`.
- Forgetting the final carry (Plus One on all 9s, the top slot in Multiply Strings).
- Negative inputs: negative exponents in Pow, and Python's `%` / `//` rounding towards minus
  infinity on negative numbers.

## Problems (roadmap order)
| Problem | Difficulty | Key trick |
|---|---|---|
| [Rotate Image](rotate-image/README.md) | Medium | Transpose, then reverse each row |
| [Spiral Matrix](spiral-matrix/README.md) | Medium | Four walls that move inward; stop when they cross |
| [Set Matrix Zeroes](set-matrix-zeroes/README.md) | Medium | First row and column as markers, plus a flag for row 0 |
| [Happy Number](happy-number/README.md) | Easy | Cycle detection with slow and fast pointers |
| [Plus One](plus-one/README.md) | Easy | Carry from the right; all 9s means a new leading 1 |
| [Pow(x, n)](powx-n/README.md) | Medium | Square the base, multiply in when the exponent bit is 1 |
| [Multiply Strings](multiply-strings/README.md) | Medium | Digit i times digit j goes to slot i + j |
| [Detect Squares](detect-squares/README.md) | Medium | Pick the diagonal corner, multiply the other corners' counts |
