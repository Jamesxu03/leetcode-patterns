# Container With Most Water

**NeetCode 150** · Two Pointers · Medium · LeetCode #11

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Picture vertical walls standing at positions 0, 1, 2, … with heights given by the list `height`.
Pick any two walls; together with the ground they hold water up to the height of the **shorter**
wall, across the distance between them. Return the largest amount of water any pair can hold.
(The walls in between don't get in the way.)

```python
def maxArea(self, height: List[int]) -> int
```

**Example:** `height = [2, 5, 1, 4, 3]` → `9`: walls at index 1 (height 5) and index 4 (height 3)
hold `min(5, 3) * (4 - 1) = 9`.

## Key idea

Start with the **widest** pair (both ends). To beat it with a narrower pair, you need a taller
limiting wall. The shorter wall is the limit, and pairing it with anything closer can only give
less width at the same or lower height, so it's useless from now on: **move the shorter wall
inward**. Checking every pair is O(n²); this discards one wall per step, O(n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Widest container:** `l = 0`, `r = n - 1`, `best = 0`.
2. **Measure it:** `area = (r - l) * min(height[l], height[r])`; update `best`.
3. **Move the shorter wall:** if `height[l] < height[r]`, `l += 1`, else `r -= 1`. Repeat while `l < r`.

## Visual

```mermaid
flowchart TD
    A["l = 0, r = last index, best = 0"] --> B{"l less than r?"}
    B -->|"no"| F["Return best"]
    B -->|"yes"| C["area = (r - l) * min of the two heights"]
    C --> D["best = max of best and area"]
    D --> E{"height at l less than height at r?"}
    E -->|"yes"| G["l = l + 1"]
    E -->|"no"| H["r = r - 1"]
    G --> B
    H --> B
```

Trace for `height = [2, 5, 1, 4, 3]`:

| Step | l | r | heights | width | area | best | Move |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2, 3 | 4 | 8 | 8 | l (2 is shorter) |
| 2 | 1 | 4 | 5, 3 | 3 | 9 | **9** | r (3 is shorter) |
| 3 | 1 | 3 | 5, 4 | 2 | 8 | 9 | r |
| 4 | 1 | 2 | 5, 1 | 1 | 1 | 9 | r → l = r, stop |

```
height
  5 |    █
  4 |    █     █
  3 |    █  ~  █  █
  2 | █  █  ~  █  █
  1 | █  █  █  █  █
    +---------------
      0  1  2  3  4
         l        r     water level min(5, 3) = 3, width 4 - 1 = 3, area 9
```

## Complexity

- **Time:** O(n). Each step moves one pointer inward.
- **Space:** O(1).

The brute force checks all n(n − 1)/2 pairs: O(n²).

## Common mistakes

- Moving the **taller** wall: the area can only shrink, and you skip the real answer.
- Using the taller wall's height (or the sum) instead of the minimum.
- Width off by one: it's `r - l`, not `r - l + 1`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [container-with-most-water](https://leetcode.com/problems/container-with-most-water/)
