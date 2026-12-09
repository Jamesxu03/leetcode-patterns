# Median of Two Sorted Arrays

**NeetCode 150** · Binary Search · Hard · LeetCode #4

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get two lists, each sorted ascending (one of them may be empty, but not both). Imagine merging
them into one sorted list and return its median: the middle value, or the average of the two middle
values if the combined length is even. The goal is O(log(m + n)) time, so actually merging is too slow.

```python
def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float
```

**Example:** `nums1 = [1, 4, 9]`, `nums2 = [2, 3, 7, 10, 12]` → `5.5`. Merged it would be
`[1, 2, 3, 4, 7, 9, 10, 12]`, and the two middle values are 4 and 7.

## Key idea

The median cuts the merged list into a **left half** and a **right half**. The left half is made of
some prefix of `A` (say `i` elements) plus some prefix of `B` (the other `half - i`). So the only
unknown is `i`, and we binary search it on the shorter array. A split is correct exactly when the
biggest left value of each array is ≤ the smallest right value of the other. Merging (even just up
to the middle) is O(m + n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Search the shorter array:** swap so `A` is the shorter; `half = total // 2`; search
   `i` in `0 .. len(A)`.
2. **Split both arrays:** `i = (l + r) // 2`, `j = half - i`. Read the four values around the two
   cuts, using `-inf` / `+inf` when a cut is at an edge.
3. **Valid split?** `a_left <= b_right` and `b_left <= a_right`.
4. **Median from the cut:** odd total → `min(a_right, b_right)`; even total →
   average of `max(a_left, b_left)` and `min(a_right, b_right)`.
5. **Adjust:** if `a_left > b_right`, too many come from `A`, so `r = i - 1`; otherwise too few,
   so `l = i + 1`.

## Visual

```mermaid
flowchart TD
    A1["Make A the shorter array, half = total // 2"] --> B1["l = 0, r = len of A"]
    B1 --> C1["i = middle of l and r, j = half - i"]
    C1 --> D1["Read a_left, a_right, b_left, b_right"]
    D1 --> E1{"a_left at most b_right and b_left at most a_right?"}
    E1 -->|"yes"| F1{"Total is odd?"}
    F1 -->|"yes"| G1["Return min of the right values"]
    F1 -->|"no"| H1["Return average of max left and min right"]
    E1 -->|"no"| I1{"a_left bigger than b_right?"}
    I1 -->|"yes"| J1["Too many from A: r = i - 1"]
    I1 -->|"no"| K1["Too few from A: l = i + 1"]
    J1 --> C1
    K1 --> C1
```

Trace for `A = [1, 4, 9]`, `B = [2, 3, 7, 10, 12]` (total 8, half 4):

| Step | l | r | i | j | a_left, a_right | b_left, b_right | Valid? | Update |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | 3 | 1, 4 | 7, 10 | no: 7 > 4 | `l = 2` |
| 2 | 2 | 3 | 2 | 2 | 4, 9 | 3, 7 | yes | even → (max(4, 3) + min(9, 7)) / 2 = **5.5** |

The cuts at step 1 (wrong) and step 2 (right):

```
step 1:  A:  1 | 4  9               left half: 1, 2 3 7   right half: 4 9, 10 12
         B:  2  3  7 | 10  12       7 (left) > 4 (right)  ->  take more from A

step 2:  A:  1  4 | 9               left half: 1 4, 2 3   right half: 9, 7 10 12
         B:  2  3 | 7  10  12       max left = 4, min right = 7  ->  median (4 + 7) / 2
```

## Complexity

- **Time:** O(log(min(m, n))). The binary search runs over the shorter array only.
- **Space:** O(1).

The brute force merges both lists (or walks two pointers to the middle): O(m + n).

## Common mistakes

- Searching over the longer array: then `j = half - i` can go negative or past the end of `B`.
- Forgetting the `-inf` / `+inf` sentinels when a cut sits at the very start or end of an array.
- Mixing up which value gives the odd-length median: with `half = total // 2` on the left, the
  median is the **smallest right** value.
- Returning an `int` for odd totals; the expected type is a float.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [median-of-two-sorted-arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/)
