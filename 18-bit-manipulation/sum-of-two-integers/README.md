# Sum of Two Integers

**NeetCode 150** · Bit Manipulation · Medium · LeetCode #371

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Add two 32-bit signed integers `a` and `b` (they can be negative) and return the sum, **without
using `+` or `-`**. You have to build addition out of bit operations.

```python
def getSum(self, a: int, b: int) -> int
```

**Example:** `a = 11`, `b = 6` → `17`. With negatives: `a = 2`, `b = -5` → `-3`.

## Key idea

Adding in binary is two things at once: each column's digit **without carry** is `a ^ b`, and the
columns that produce a carry are `a & b`, which moves one column left: `(a & b) << 1`. Add those two
again, and repeat until the carry is 0. In Python there's an extra catch: ints have unlimited size,
so a negative number's carry would march left forever. Fix it by **masking to 32 bits**
(`& 0xFFFFFFFF`) at every step, and at the end turn a result with the 32nd bit set back into a
negative Python int.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **32-bit setup:** `MASK = 0xFFFFFFFF`, `MAX_INT = 0x7FFFFFFF`. Mask `a` and `b` so negatives
   become their 32-bit two's-complement patterns (e.g. −5 → `0xFFFFFFFB`).
2. **Add without `+`:** while `b != 0`: `a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK`. Now `a` is
   the partial sum and `b` the carry still to be added.
3. **Back to signed:** if `a <= MAX_INT` the result is non-negative, return it. Otherwise the sign
   bit is set: `~(a ^ MASK)` flips the low 32 bits and then flips everything, giving the
   negative Python int with the same 32-bit pattern.

## Visual

```mermaid
flowchart TD
    A["Mask a and b to 32 bits"] --> B{"carry b = 0?"}
    B -->|"no"| C["sum = a XOR b"]
    C --> D["carry = (a AND b) shifted left 1"]
    D --> E["a = sum, b = carry, both masked to 32 bits"]
    E --> B
    B -->|"yes"| F{"a greater than MAX_INT?"}
    F -->|"yes"| G["Return NOT (a XOR MASK): a negative number"]
    F -->|"no"| H["Return a"]
```

Trace for `a = 11`, `b = 6`:

| Round | a (binary) | b = carry (binary) | a ^ b | (a & b) << 1 |
|---|---|---|---|---|
| 1 | `01011` | `00110` | `01101` | `00100` |
| 2 | `01101` | `00100` | `01001` | `01000` |
| 3 | `01001` | `01000` | `00001` | `10000` |
| 4 | `00001` | `10000` | `10001` | `00000` |
| end | `10001` = **17** | `0` → stop | | |

Trace for `a = 2`, `b = −5` (32-bit hex):

| Round | a | b | a ^ b | (a & b) << 1 |
|---|---|---|---|---|
| 1 | `0x00000002` | `0xFFFFFFFB` | `0xFFFFFFF9` | `0x00000004` |
| 2 | `0xFFFFFFF9` | `0x00000004` | `0xFFFFFFFD` | `0x00000000` |
| end | `0xFFFFFFFD` | `0` → stop | | |

`0xFFFFFFFD` is above `MAX_INT`, so return `~(0xFFFFFFFD ^ 0xFFFFFFFF) = ~2 = -3`.

```
  column:   4 3 2 1 0
  a = 11:   0 1 0 1 1
  b =  6:   0 0 1 1 0
  a ^ b :   0 1 1 0 1    digits without carry
  a & b :   0 0 0 1 0    columns that carry ...
  << 1  :   0 0 1 0 0    ... into the next column up
```

## Complexity

- **Time:** O(32) = O(1). Each round the carry moves at least one column left, and the mask stops
  it after bit 31.
- **Space:** O(1).

There is no real brute force here (the obvious answer, `a + b`, is the thing you're not allowed to
use). Incrementing one by one would be O(|b|).

## Common mistakes

- No mask in Python: with a negative operand the carry never becomes 0 and the loop runs forever.
- Forgetting the final conversion: you return 4294967293 instead of −3.
- Masking only at the end instead of every round: the carry still grows without limit inside the loop.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [sum-of-two-integers](https://leetcode.com/problems/sum-of-two-integers/)
