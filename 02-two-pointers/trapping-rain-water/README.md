# Trapping Rain Water

**NeetCode 150** · Two Pointers · Hard · LeetCode #42

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

The list `height` describes a row of 1-wide columns of blocks standing side by side. After a
heavy rain, water settles in every dip between taller columns and runs off at the two ends. Return
the total number of 1×1 cells of water that stay trapped.

```python
def trap(self, height: List[int]) -> int
```

**Example:** `height = [3, 0, 1, 0, 2]` → `5`: water sits 2 deep at index 1, 1 deep at index 2
and 2 deep at index 3.

## Key idea

The water above bar `i` is `min(tallest bar on its left, tallest bar on its right) - height[i]`.
Precomputing both maxima in arrays works in O(n) but uses O(n) space. With **two pointers** you
only need the max on each side so far: if `left_max < right_max`, then the left side is the
bottleneck for the next bar on the left (whatever is further right is at least `right_max`), so
that bar's water is exactly `left_max - height[l]`. Settle that side, and mirror it on the right.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Pointers and side maxima:** `l = 0`, `r = n - 1`, `left_max = height[0]`, `right_max = height[-1]`.
2. **Pick the bottleneck side:** the side whose max is smaller.
3. **Settle the left:** if `left_max < right_max`: `l += 1`, `left_max = max(left_max, height[l])`,
   `water += left_max - height[l]`.
4. **Settle the right:** otherwise `r -= 1`, `right_max = max(right_max, height[r])`,
   `water += right_max - height[r]`.

Updating the max *before* adding water means a new tallest bar adds 0 instead of a negative amount.

## Visual

```mermaid
flowchart TD
    A["l = 0, r = last, left_max and right_max = end heights"] --> B{"l less than r?"}
    B -->|"no"| G["Return water"]
    B -->|"yes"| C{"left_max less than right_max?"}
    C -->|"yes"| D["l = l + 1, left_max = max of left_max and height at l"]
    D --> E["water = water + left_max - height at l"]
    C -->|"no"| F["r = r - 1, right_max = max of right_max and height at r"]
    F --> H["water = water + right_max - height at r"]
    E --> B
    H --> B
```

Trace for `height = [3, 0, 1, 0, 2]`:

| Step | left_max vs right_max | side | new l / r | height there | max after | water added | total |
|---|---|---|---|---|---|---|---|
| start | 3 vs 2 | | l = 0, r = 4 | | | | 0 |
| 1 | 3 ≥ 2 | right | r = 3 | 0 | right_max 2 | 2 | 2 |
| 2 | 3 ≥ 2 | right | r = 2 | 1 | right_max 2 | 1 | 3 |
| 3 | 3 ≥ 2 | right | r = 1 | 0 | right_max 2 | 2 | 5 |
| 4 | 3 ≥ 2 | right | r = 0 | 3 | right_max 3 | 0 | 5 |
| | | | l = r, stop | | | | **5** |

```
  3 | █
  2 | █  ~  ~  ~  █
  1 | █  ~  █  ~  █
    +---------------
      0  1  2  3  4        ~ = trapped water (5 cells)
```

## Complexity

- **Time:** O(n). Each step moves one pointer inward.
- **Space:** O(1). Four variables.

Brute force (for each bar, scan left and right for the maxima) is O(n²). Precomputed
`max_left` / `max_right` arrays give O(n) time but O(n) space. A monotonic stack also works in O(n).

## Common mistakes

- Adding water before updating the max, which can add a negative amount at a new tallest bar.
- Moving the side with the **larger** max: then you don't actually know that side's limit.
- Forgetting the empty list: `height[0]` would crash.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [trapping-rain-water](https://leetcode.com/problems/trapping-rain-water/)
