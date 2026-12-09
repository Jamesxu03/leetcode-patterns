# Two Sum II Input Array Is Sorted

**NeetCode 150** · Two Pointers · Medium · LeetCode #167

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Same as Two Sum, but the list `numbers` is already sorted from smallest to largest, positions are
counted **starting at 1**, and you must use only O(1) extra memory. Exactly one pair of different
positions adds up to `target`; return those two positions, smaller first.

```python
def twoSum(self, numbers: List[int], target: int) -> List[int]
```

**Example:** `numbers = [1, 4, 6, 9, 12]`, `target = 15` → `[3, 4]`, because `6 + 9 = 15`.

## Key idea

Sorting lets you reason about the **sum** of the two ends. If `numbers[l] + numbers[r]` is too big,
the biggest number `numbers[r]` can't pair with anything (even the smallest makes it too big), so
throw it away. If the sum is too small, throw away `numbers[l]` for the mirror reason. Each step
removes one candidate, so it's O(n). A hash map also gives O(n) but needs O(n) memory, which this
problem doesn't allow.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Pointers at both ends:** `l = 0`, `r = len(numbers) - 1`.
2. **Too big:** if the sum is greater than `target`, `r -= 1`.
3. **Too small:** if the sum is less than `target`, `l += 1`.
4. **Exact match:** return `[l + 1, r + 1]` (1-indexed).

## Visual

```mermaid
flowchart TD
    A["l = 0, r = last index"] --> B["total = numbers at l + numbers at r"]
    B --> C{"Compare total with target"}
    C -->|"greater"| D["r = r - 1"]
    C -->|"less"| E["l = l + 1"]
    C -->|"equal"| F["Return l + 1, r + 1"]
    D --> B
    E --> B
```

Trace for `numbers = [1, 4, 6, 9, 12]`, `target = 15`:

| Step | l | r | numbers[l] + numbers[r] | vs 15 | Move |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 1 + 12 = 13 | less | l → 1 |
| 2 | 1 | 4 | 4 + 12 = 16 | greater | r → 3 |
| 3 | 1 | 3 | 4 + 9 = 13 | less | l → 2 |
| 4 | 2 | 3 | 6 + 9 = 15 | **equal** | return `[3, 4]` |

```
numbers:  [ 1 ,  4 ,  6 ,  9 , 12 ]
index:      0    1    2    3    4
answer:              l    r          → positions 3 and 4 (1-indexed)
```

## Complexity

- **Time:** O(n). Each step moves one pointer inward, at most n − 1 steps.
- **Space:** O(1). Two indices.

Brute force over all pairs is O(n²). Binary-searching the partner for each number is O(n log n).

## Common mistakes

- Returning 0-indexed positions: this problem wants `l + 1` and `r + 1`.
- Moving the wrong pointer (e.g. `l += 1` when the sum is too big), which makes the sum even bigger.
- Using `l <= r`, which can pair a number with itself.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [two-sum-ii-input-array-is-sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)
