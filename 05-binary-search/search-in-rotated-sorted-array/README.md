# Search In Rotated Sorted Array

**NeetCode 150** · Binary Search · Medium · LeetCode #33

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A sorted list of distinct numbers has been rotated (a front piece moved to the back, possibly an
empty piece). Find the index of `target` in it, or return `-1` if it isn't there, in O(log n) time.

```python
def search(self, nums: List[int], target: int) -> int
```

**Example:** `nums = [20, 25, 2, 5, 9, 14, 17]`, `target = 25` → `1`. With `target = 6` → `-1`.

## Key idea

When you split a rotated range at the middle, the drop can only be on one side, so **at least one
half is normally sorted**. You can tell which by comparing `nums[l]` with `nums[m]`. For the sorted
half, "is the target in here?" is a simple range check on its two ends. If yes, keep that half;
if not, the target can only be in the other half. Finding the rotation point first and then doing
two searches also works but is more code; a linear scan is O(n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Check the middle:** `m = (l + r) // 2`; return `m` if `nums[m] == target`.
2. **Left half sorted** (`nums[l] <= nums[m]`): if `nums[l] <= target < nums[m]` go left
   (`r = m - 1`), else go right (`l = m + 1`).
3. **Right half sorted** (otherwise): if `nums[m] < target <= nums[r]` go right (`l = m + 1`),
   else go left (`r = m - 1`).
4. **Not found:** when `l > r`, return `-1`.

## Visual

```mermaid
flowchart TD
    A["l = 0, r = n - 1"] --> B{"l at most r?"}
    B -->|"no"| C["Return -1"]
    B -->|"yes"| D{"nums at m equals target?"}
    D -->|"yes"| E["Return m"]
    D -->|"no"| F{"Left half sorted: nums at l at most nums at m?"}
    F -->|"yes"| G{"Target between nums at l and nums at m?"}
    G -->|"yes"| H["r = m - 1"]
    G -->|"no"| I["l = m + 1"]
    F -->|"no, right half sorted"| J{"Target between nums at m and nums at r?"}
    J -->|"yes"| I
    J -->|"no"| H
    H --> B
    I --> B
```

Trace for `nums = [20, 25, 2, 5, 9, 14, 17]`, `target = 25`:

| Step | l | r | m | nums[l], nums[m], nums[r] | Sorted half | Target in it? | Update |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 20, 5, 17 | right (5..17) | no (25 > 17) | `r = 2` |
| 2 | 0 | 2 | 1 | 20, 25, 2 | `nums[1] == 25` | | return 1 |

And for `target = 14` in the same list:

| Step | l | r | m | nums[l], nums[m], nums[r] | Sorted half | Target in it? | Update |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 20, 5, 17 | right (5..17) | yes | `l = 4` |
| 2 | 4 | 6 | 5 | 9, 14, 17 | `nums[5] == 14` | | return 5 |

```
index:  0   1   2   3   4   5   6
nums:  20  25   2   5   9  14  17
        l           m           r
        '-----------'            l..m contains the drop (25 to 2): not sorted
                    '-----------'    m..r is sorted: 5 to 17, and 25 is not in it
```

## Complexity

- **Time:** O(log n). Each step discards half of the range.
- **Space:** O(1).

The brute force scans every element: O(n).

## Common mistakes

- Using `nums[l] < nums[m]` instead of `<=`: when `l == m` (two elements left) the left "half" is a
  single sorted element, and the strict check sends you the wrong way.
- Checking the range of the *unsorted* half: only the sorted half gives a trustworthy range test.
- Mixing strict and non-strict ends in the range checks (`nums[m]` is already known not to equal
  the target, so use `<` on that side).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [search-in-rotated-sorted-array](https://leetcode.com/problems/search-in-rotated-sorted-array/)
