# 3Sum

**NeetCode 150** · Two Pointers · Medium · LeetCode #15

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a list of integers, find every group of three numbers (taken from three different
positions) whose sum is exactly 0. Report each distinct group of **values** only once, even if
the list has repeated numbers that could form it several ways. Order doesn't matter.

```python
def threeSum(self, nums: List[int]) -> List[List[int]]
```

**Example:** `nums = [3, -2, 1, 0, -1, -2]` → `[[-2, -1, 3], [-1, 0, 1]]`. The two `-2`s could each
make `-2 + -1 + 3`, but that triplet is listed once.

## Key idea

**Sort**, then fix the first number `a`. The other two must sum to `-a`, and they live in a
sorted slice to the right, which is exactly [Two Sum II](../two-sum-ii-input-array-is-sorted/README.md):
two pointers from both ends. Sorting also puts equal values next to each other, so duplicates are
skipped by comparing with the neighbour. Trying every triple is O(n³), and deduplicating that
with a set is messy.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sort:** `nums.sort()`.
2. **Stop early:** if `a > 0`, every number after it is bigger, so no zero sum is possible; `break`.
3. **Skip a repeated first number:** if `a == nums[i - 1]`, `continue`.
4. **Two pointers:** `l = i + 1`, `r = n - 1`; sum too big → `r -= 1`, too small → `l += 1`.
5. **Record and skip duplicates:** on a zero sum, save the triplet, move both pointers, then keep
   moving `l` while it equals the previous value.

## Visual

```mermaid
flowchart TD
    A["Sort nums"] --> B["Next index i, a = nums at i"]
    B --> C{"a greater than 0?"}
    C -->|"yes"| Z["Return res"]
    C -->|"no"| D{"Same value as previous a?"}
    D -->|"yes"| B
    D -->|"no"| E["l = i + 1, r = last index"]
    E --> F{"l less than r?"}
    F -->|"no"| B
    F -->|"yes"| G{"a + nums at l + nums at r"}
    G -->|"more than 0"| H["r = r - 1"]
    G -->|"less than 0"| I["l = l + 1"]
    G -->|"equal to 0"| J["Save triplet, move l and r, skip equal l values"]
    H --> F
    I --> F
    J --> F
```

Trace for `nums = [3, -2, 1, 0, -1, -2]`, sorted to `[-2, -2, -1, 0, 1, 3]`:

| i | a | l | r | sum | Action | res |
|---|---|---|---|---|---|---|
| 0 | -2 | 1 | 5 | -2 − 2 + 3 = -1 | l → 2 | |
| 0 | -2 | 2 | 5 | -2 − 1 + 3 = 0 | save, l → 3, r → 4 | `[-2, -1, 3]` |
| 0 | -2 | 3 | 4 | -2 + 0 + 1 = -1 | l → 4, stop (l = r) | |
| 1 | -2 | | | | same as previous a, skip | |
| 2 | -1 | 3 | 5 | -1 + 0 + 3 = 2 | r → 4 | |
| 2 | -1 | 3 | 4 | -1 + 0 + 1 = 0 | save, l → 4, r → 3, stop | `[-1, 0, 1]` |
| 3 | 0 | 4 | 5 | 0 + 1 + 3 = 4 | r → 4, stop | |
| 4 | 1 | | | | a greater than 0, break | |

```
sorted:  [ -2 , -2 , -1 ,  0 ,  1 ,  3 ]
index:      0    1    2    3    4    5
            a         l              r     (i = 0, second row of the trace)
```

## Complexity

- **Time:** O(n²). Sorting is O(n log n); then for each of n values of `a`, the pointer sweep is O(n).
- **Space:** O(1) extra besides the output (Python's sort itself uses up to O(n)).

Brute force over every triple is O(n³). A hash-set version of the inner search is also O(n²)
but uses O(n) extra memory and makes duplicate handling harder.

## Common mistakes

- Not skipping duplicate values of `a`, which outputs the same triplet twice.
- Skipping duplicates **before** using a value (comparing `nums[i]` with `nums[i + 1]`), which
  misses triplets like `[-1, -1, 2]` where the repeat is part of the answer.
- After a match, moving only one pointer: the loop then finds the same triplet again or stalls.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [3sum](https://leetcode.com/problems/3sum/)
