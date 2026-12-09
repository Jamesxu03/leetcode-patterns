# Product of Array Except Self

**NeetCode 150** · Arrays & Hashing · Medium · LeetCode #238

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a list of integers, build a new list of the same length where each position holds the
product of **all the other** numbers (everything except the one at that position). You must do it
in O(n) time and you're not allowed to use division.

```python
def productExceptSelf(self, nums: List[int]) -> List[int]
```

**Example:** `nums = [2, 3, 4, 5]` → `[60, 40, 30, 24]`; e.g. position 1 is `2 * 4 * 5 = 40`.

## Key idea

"Everything except i" splits into **everything left of i** times **everything right of i**.
Both are running products: sweep left to right keeping a `prefix` product, then right to left
keeping a `suffix` product. Recomputing the product for every i from scratch is O(n²), and
"total product / nums[i]" is banned (and breaks on zeros).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start at 1:** `res = [1] * n`.
2. **Left pass:** `prefix = 1`; for i from 0 up, set `res[i] = prefix`, then `prefix *= nums[i]`.
3. **Right pass:** `suffix = 1`; for i from n − 1 down, `res[i] *= suffix`, then `suffix *= nums[i]`.

Writing into `res[i]` *before* multiplying `nums[i]` in is what leaves `nums[i]` itself out.

## Visual

```mermaid
flowchart TD
    A["res = all 1s"] --> B["Left pass, i from 0 to n-1"]
    B --> C["res at i = prefix, then prefix = prefix * nums at i"]
    C --> D["Right pass, i from n-1 down to 0"]
    D --> E["res at i = res at i * suffix, then suffix = suffix * nums at i"]
    E --> F["Return res"]
```

Trace for `nums = [2, 3, 4, 5]`:

| Pass | i | prefix / suffix before | `res` after |
|---|---|---|---|
| left | 0 | prefix 1 | `[1, 1, 1, 1]` |
| left | 1 | prefix 2 | `[1, 2, 1, 1]` |
| left | 2 | prefix 6 | `[1, 2, 6, 1]` |
| left | 3 | prefix 24 | `[1, 2, 6, 24]` |
| right | 3 | suffix 1 | `[1, 2, 6, 24]` |
| right | 2 | suffix 5 | `[1, 2, 30, 24]` |
| right | 1 | suffix 20 | `[1, 40, 30, 24]` |
| right | 0 | suffix 60 | `[60, 40, 30, 24]` |

```
nums:          2    3    4    5
left product:  1    2    6   24
right product: 60  20    5    1
answer:        60  40   30   24   (left * right)
```

## Complexity

- **Time:** O(n). Two passes over the list.
- **Space:** O(1) extra. Only `prefix` and `suffix`; the output list isn't counted.

The brute force (multiply all others for each i) is O(n²). Separate `left` and `right` arrays
also work in O(n) time but use O(n) extra space.

## Common mistakes

- Multiplying `prefix *= nums[i]` **before** writing `res[i]`, which includes `nums[i]` itself.
- Using division: forbidden, and wrong when the list contains a zero.
- Resetting `res` between the passes instead of multiplying into it.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [product-of-array-except-self](https://leetcode.com/problems/product-of-array-except-self/)
