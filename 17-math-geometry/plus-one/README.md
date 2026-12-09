# Plus One

**NeetCode 150** · Math & Geometry · Easy · LeetCode #66

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A non-negative whole number is stored as a list of its digits, most significant digit first, with
no leading zeros (except the number 0 itself). Add 1 to the number and return the new digit list.

```python
def plusOne(self, digits: List[int]) -> List[int]
```

**Example:** `[1, 2, 9, 9]` (1299) → `[1, 3, 0, 0]` (1300).

## Key idea

Do it exactly like on paper, starting at the last digit. A digit below 9 just goes up by one and
the job is finished. A 9 turns into 0 and passes a carry left. Only when **every** digit is 9 does
the number need one extra digit in front. Converting to an `int` and back works in Python but
dodges the point of the exercise (and would overflow in most languages).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Walk from the last digit** (`i = len(digits) - 1`) towards the first.
2. **Digit below 9:** add 1 and return right away, nothing further changes.
3. **Digit is 9:** set it to 0, the carry moves to `i - 1`.
4. **All digits were 9:** the loop finishes without returning, so the answer is `[1]` followed by
   all those zeros.

## Visual

```mermaid
flowchart TD
    A["i = last index"] --> B{"digit at i less than 9?"}
    B -->|"yes"| C["Add 1 to digit at i, return digits"]
    B -->|"no"| D["Set digit at i to 0, carry: i -= 1"]
    D --> E{"i at least 0?"}
    E -->|"yes"| B
    E -->|"no"| F["Return 1 followed by digits"]
```

Trace for `[1, 2, 9, 9]`:

| Step | i | digits[i] | Action | digits after |
|---|---|---|---|---|
| 1 | 3 | 9 | 9 → 0, carry | `[1, 2, 9, 0]` |
| 2 | 2 | 9 | 9 → 0, carry | `[1, 2, 0, 0]` |
| 3 | 1 | 2 | 2 → 3, **return** | `[1, 3, 0, 0]` |

```
    1  2  9  9
 +           1
 -------------
    1  3  0  0
       ↑  ↑  ↑
       |  └──┴── 9s became 0, carry moved left
       └──────── first digit below 9 absorbs the carry
```

## Complexity

- **Time:** O(n) in the worst case (all 9s); usually it stops at the last digit.
- **Space:** O(1) extra, except the all-9s case which builds a list one longer, O(n).

The "join to int, add 1, split back" approach is also O(n) but relies on unlimited-size integers.

## Common mistakes

- Forgetting the all-9s case and returning `[0, 0, 0]` for `[9, 9, 9]`.
- Continuing the loop after adding 1 to a non-9 digit.
- Walking from the front of the list: carries move right to left.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [plus-one](https://leetcode.com/problems/plus-one/)
