# Largest Rectangle In Histogram

**NeetCode 150** · Stack · Hard · LeetCode #84

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A bar chart has bars of width 1 standing side by side, with heights given by `heights`. Find the
area of the biggest axis-aligned rectangle that fits entirely inside the bars. The rectangle can
span several neighbouring bars, but its height is limited by the shortest bar it covers.

```python
def largestRectangleArea(self, heights: List[int]) -> int
```

**Example:** `heights = [3, 1, 4, 5, 2]` → `8`. The bars of height 4 and 5 sit next to each other,
so a rectangle of height 4 and width 2 fits.

## Key idea

For each bar, the best rectangle *using that bar's full height* stretches left and right until it
hits a shorter bar. A stack with **increasing heights** finds both ends in one pass: a bar is popped
exactly when a shorter bar appears on its right (its right end), and the bar below it on the stack
marks its left end. Trying every pair of left/right ends is O(n²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Stack of (start, height):** heights increase from bottom to top.
2. **Pop taller bars:** for bar `i` with height `h`, while the top is taller than `h`, pop
   `(idx, height)`, record `height * (i - idx)`, and set `start = idx`.
3. **Push with the earliest start:** push `(start, h)`. The new, shorter bar can stretch back over
   every bar it just popped.
4. **Finish the leftovers:** every bar still on the stack reaches the right edge, so its area is
   `height * (n - idx)`.

## Visual

```mermaid
flowchart TD
    A["Empty stack, max_area = 0"] --> B["Next bar i with height h, start = i"]
    B --> C{"Top of stack taller than h?"}
    C -->|"yes"| D["Pop idx, height: area = height * (i - idx)"]
    D --> E["Update max_area, start = idx"]
    E --> C
    C -->|"no"| F["Push start, h"]
    F --> G{"More bars?"}
    G -->|"yes"| B
    G -->|"no"| H["For each left on stack: area = height * (n - idx)"]
    H --> I["Return max_area"]
```

Trace for `heights = [3, 1, 4, 5, 2]` (stack entries are `(start, height)`):

| i | h | Popped → area | Pushed | Stack after | max_area |
|---|---|---|---|---|---|
| 0 | 3 | none | (0, 3) | `(0,3)` | 0 |
| 1 | 1 | (0,3) → 3 × 1 = 3 | (0, 1) | `(0,1)` | 3 |
| 2 | 4 | none | (2, 4) | `(0,1) (2,4)` | 3 |
| 3 | 5 | none | (3, 5) | `(0,1) (2,4) (3,5)` | 3 |
| 4 | 2 | (3,5) → 5 × 1 = 5, (2,4) → 4 × 2 = **8** | (2, 2) | `(0,1) (2,2)` | 8 |
| end | | (0,1) → 1 × 5 = 5, (2,2) → 2 × 3 = 6 | | | **8** |

The winning rectangle (`R`), found when bar 4 (height 2) pops the bar of height 4:

```
                #            heights: 3 1 4 5 2
            R   R            index:   0 1 2 3 4
    #       R   R
    #       R   R   #
    #   #   R   R   #        rectangle: height 4, columns 2..3 -> area 8
   ---------------------
    0   1   2   3   4
```

## Complexity

- **Time:** O(n). Each bar is pushed once and popped at most once.
- **Space:** O(n). The stack can hold every bar when heights only increase.

The brute force (for every start, extend right while tracking the minimum height) is O(n²).

## Common mistakes

- Forgetting the final pass over the stack: for `[1, 2, 3, 4, 5]` nothing is ever popped in the loop.
- Pushing the current bar with `start = i` instead of the leftmost popped start, which underestimates
  how far a short bar reaches to the left.
- Computing the width of a popped bar as `i - idx - 1` or similar: with stored start indices it is
  exactly `i - idx`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [largest-rectangle-in-histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/)
