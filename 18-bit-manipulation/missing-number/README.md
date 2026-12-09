# Missing Number

**NeetCode 150** · Bit Manipulation · Easy · LeetCode #268

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A list of length `n` holds distinct numbers taken from `0, 1, 2, …, n`. That range has `n + 1`
numbers, so exactly one is absent. Return the absent one, ideally in one pass with O(1) extra
memory.

```python
def missingNumber(self, nums: List[int]) -> int
```

**Example:** `nums = [4, 0, 1, 3]` (so `n = 4`, range 0..4) → `2`.

## Key idea

XOR the full range `0..n` together with every value in the list. Every number that is present
appears **twice** (once from the range, once from the list) and cancels to 0; the missing number
appears only once and is what's left. The list indices `0..n-1` plus `n` itself give the range for
free. The sum trick (`n(n+1)/2 - sum(nums)`) is equally good in Python; sorting or a set is slower
or uses more memory.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start with `res = n`**, the one range value that is not also an index.
2. **XOR in each index and each value:** `res ^= i ^ nums[i]` for every `i`.
3. **Return `res`:** all present numbers have cancelled, only the missing one remains.

## Visual

```mermaid
flowchart TD
    A["res = n"] --> B{"Another index i?"}
    B -->|"yes"| C["res = res XOR i XOR nums at i"]
    C --> B
    B -->|"no"| D["Each present number was XORed twice and cancelled"]
    D --> E["Return res: the missing number"]
```

Trace for `nums = [4, 0, 1, 3]` (3 bits are enough):

| Step | i | nums[i] | i ^ nums[i] (binary) | res before | res after (binary) |
|---|---|---|---|---|---|
| start | | | | | `100` (4 = n) |
| 1 | 0 | 4 | `000 ^ 100 = 100` | `100` | `000` |
| 2 | 1 | 0 | `001 ^ 000 = 001` | `000` | `001` |
| 3 | 2 | 1 | `010 ^ 001 = 011` | `001` | `010` |
| 4 | 3 | 3 | `011 ^ 011 = 000` | `010` | `010` = **2** |

```
 range 0..4 :  0  1  2  3  4
 list       :  0  1     3  4      (order doesn't matter for XOR)
               x  x     x  x      each pair cancels
 left over  :        2
```

## Complexity

- **Time:** O(n). One pass.
- **Space:** O(1).

Sorting then scanning is O(n log n); putting values in a set and checking 0..n is O(n) time but
O(n) space.

## Common mistakes

- Starting `res` at 0 instead of `n`: the range then only covers `0..n-1`, so the result is wrong
  whether or not `n` is in the list.
- Assuming the list is sorted: it isn't, and the XOR method doesn't need it.
- With the sum method in other languages, `n(n+1)/2` can overflow; XOR never does.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [missing-number](https://leetcode.com/problems/missing-number/)
