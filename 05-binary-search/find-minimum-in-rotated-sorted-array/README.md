# Find Minimum In Rotated Sorted Array

**NeetCode 150** · Binary Search · Medium · LeetCode #153

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Take a sorted list of distinct numbers and "rotate" it: cut it somewhere and move the front piece
to the back (possibly cutting nowhere, so it stays sorted). Given the rotated list, return its
smallest value in O(log n) time.

```python
def findMin(self, nums: List[int]) -> int
```

**Example:** `nums = [15, 18, 22, 3, 7, 11]` → `3`. It was `[3, 7, 11, 15, 18, 22]` before the
first three numbers were moved to the back.

## Key idea

A rotated list is two sorted runs, and the minimum is where the second run starts (the "drop").
Compare the middle with the **right end**: if `nums[m] > nums[r]`, the drop must be somewhere after
`m`; otherwise `m..r` is one sorted run, so the minimum is `m` itself or to its left. Either way we
throw away half. A linear scan for the minimum is O(n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Range holds the minimum:** `l = 0`, `r = n - 1`; loop while `l < r`.
2. **Drop is to the right:** if `nums[m] > nums[r]`, set `l = m + 1` (`m` itself can't be the
   minimum, since `nums[r]` is smaller).
3. **Sorted on the right:** otherwise set `r = m` (keep `m`: it might be the minimum).
4. **One left:** when `l == r`, return `nums[l]`.

## Visual

```mermaid
flowchart TD
    A["l = 0, r = n - 1"] --> B{"l less than r?"}
    B -->|"no"| C["Return nums at l"]
    B -->|"yes"| D["m = middle of l and r"]
    D --> E{"nums at m bigger than nums at r?"}
    E -->|"yes"| F["Drop is right of m: l = m + 1"]
    E -->|"no"| G["m to r is sorted: r = m"]
    F --> B
    G --> B
```

Trace for `nums = [15, 18, 22, 3, 7, 11]`:

| Step | l | r | m | nums[m] | nums[r] | Decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 22 | 11 | 22 > 11 → `l = 3` |
| 2 | 3 | 5 | 4 | 7 | 11 | 7 ≤ 11 → `r = 4` |
| 3 | 3 | 4 | 3 | 3 | 7 | 3 ≤ 7 → `r = 3` |
| end | 3 | 3 | | | | return `nums[3] = 3` |

The two sorted runs, and where the first middle lands:

```
value
 22 |       #
 18 |    #  #
 15 | #  #  #              run 1: 15 18 22
 11 | #  #  #        #     run 2:  3  7 11
  7 | #  #  #     #  #
  3 | #  #  #  #  #  #
    +-------------------
      0  1  2  3  4  5
            ^m       ^r   22 > 11, so the drop is right of m
```

## Complexity

- **Time:** O(log n). The range halves each step.
- **Space:** O(1).

The brute force (`min(nums)`) is O(n).

## Common mistakes

- Comparing with `nums[l]` instead of `nums[r]`: when the list isn't rotated, `nums[m] >= nums[l]`
  sends you right, past the minimum.
- Setting `r = m - 1` in step 3: `m` itself may be the minimum.
- Using `while l <= r` with `r = m`: when `l == r` the range never shrinks and the loop never ends.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [find-minimum-in-rotated-sorted-array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)
