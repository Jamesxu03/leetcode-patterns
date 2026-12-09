# Binary Search

**NeetCode 150** · Binary Search · Easy · LeetCode #704

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of distinct integers sorted from smallest to largest, and a value `target`. Return
the position of `target` in the list, or `-1` if it isn't there. The search must take O(log n) time.

```python
def search(self, nums: List[int], target: int) -> int
```

**Example:** `nums = [-3, 0, 4, 8, 15, 21]`, `target = 21` → `5`. With `target = 5` → `-1`.

## Key idea

Because the list is sorted, one comparison with the **middle** element tells you which half the
target must be in (if it's anywhere). Discarding half the range each step means at most about
log₂(n) steps. Checking every element from left to right is O(n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Search range:** `l = 0`, `r = len(nums) - 1`. The target can only be in `nums[l..r]`.
2. **Look at the middle:** `m = l + (r - l) // 2`. If `nums[m] == target`, return `m`.
3. **Discard a half:** if `nums[m] < target`, everything up to `m` is too small, so `l = m + 1`;
   otherwise everything from `m` on is too big, so `r = m - 1`.
4. **Not found:** when `l > r` the range is empty; return `-1`.

## Visual

```mermaid
flowchart TD
    A["l = 0, r = n - 1"] --> B{"l at most r?"}
    B -->|"no"| C["Return -1"]
    B -->|"yes"| D["m = middle of l and r"]
    D --> E{"Compare nums at m with target"}
    E -->|"equal"| F["Return m"]
    E -->|"smaller"| G["l = m + 1"]
    E -->|"bigger"| H["r = m - 1"]
    G --> B
    H --> B
```

Trace for `nums = [-3, 0, 4, 8, 15, 21]`, `target = 21`:

| Step | l | r | m | nums[m] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 4 | 4 < 21 → `l = 3` |
| 2 | 3 | 5 | 4 | 15 | 15 < 21 → `l = 5` |
| 3 | 5 | 5 | 5 | 21 | found → return 5 |

```
step 1:  [ -3,  0,  4,  8, 15, 21 ]
           l        m           r
step 2:  [ -3,  0,  4,  8, 15, 21 ]
                        l  m    r
step 3:  [ -3,  0,  4,  8, 15, 21 ]
                                lmr
```

## Complexity

- **Time:** O(log n). The range halves every iteration.
- **Space:** O(1). Only three indices.

The brute force (linear scan) is O(n) time.

## Common mistakes

- Looping with `while l < r` and then missing the case where the last remaining element is the target.
- Writing `l = m` or `r = m` instead of `m + 1` / `m - 1`: the range can stop shrinking and loop forever.
- In languages with fixed-size integers, `(l + r) // 2` can overflow; `l + (r - l) // 2` is the safe habit.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [binary-search](https://leetcode.com/problems/binary-search/)
