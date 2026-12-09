# Pow(x, n)

**NeetCode 150** · Math & Geometry · Medium · LeetCode #50

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Write your own power function: given a decimal number `x` and a whole number `n` (which can be
negative, zero or positive, anywhere in the 32-bit range), return `x` raised to the `n`. You are not
supposed to lean on `**` or `math.pow`.

```python
def myPow(self, x: float, n: int) -> float
```

**Example:** `x = 2.0`, `n = 13` → `8192.0`. With `n = -2` it would be `1 / 2² = 0.25`.

## Key idea

Multiplying `x` by itself n times is O(n), and n can be about two billion. Instead use
**exponentiation by squaring**: write n in binary, e.g. 13 = 8 + 4 + 1, so x¹³ = x⁸ · x⁴ · x¹.
The powers x, x², x⁴, x⁸ … come from squaring over and over, so only about log₂ n
multiplications are needed. A negative n is just `(1/x)` to the power `|n|`.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Negative exponent:** if `n < 0`, replace `x` with `1 / x` and `n` with `-n`. Start `result = 1.0`.
2. **Walk the bits of n** from lowest to highest while `n > 0`.
3. **Bit is 1:** the current `x` (which equals the original x to the power 2^k) is part of the
   answer, so `result *= x`.
4. **Next bit:** square `x` (`x *= x`) and drop the bit just used (`n >>= 1`).

## Visual

```mermaid
flowchart TD
    A{"n less than 0?"} -->|"yes"| B["x = 1/x, n = -n"]
    A -->|"no"| C["result = 1"]
    B --> C
    C --> D{"n greater than 0?"}
    D -->|"no"| G["Return result"]
    D -->|"yes"| E{"Lowest bit of n is 1?"}
    E -->|"yes"| F["result = result * x"]
    E -->|"no"| H["x = x * x, shift n right by 1"]
    F --> H
    H --> D
```

Trace for `x = 2`, `n = 13` (binary `1101`):

| Step | n (binary) | lowest bit | x at this bit | result after |
|---|---|---|---|---|
| 1 | `1101` | 1 | 2 (= 2¹) | 2 |
| 2 | `110` | 0 | 4 (= 2²) | 2 |
| 3 | `11` | 1 | 16 (= 2⁴) | 32 |
| 4 | `1` | 1 | 256 (= 2⁸) | 8192 |
| 5 | `0` | stop | | **8192** |

```
 n = 13 =   1     1     0     1      (bits, high to low)
            |     |     |     |
 x powers: 2^8   2^4   2^2   2^1
 used?     yes   yes   no    yes   -> 256 * 16 * 2 = 8192
```

## Complexity

- **Time:** O(log n). One loop round per bit of n (at most 31 or 32).
- **Space:** O(1). The recursive version (`half = myPow(x, n // 2)`) is also O(log n) time but
  uses O(log n) stack.

The brute force (multiply n times) is O(n) time, too slow for n near 2³¹.

## Common mistakes

- Forgetting negative n, or doing `-n` on a fixed-width int in other languages (−2³¹ has no
  positive 32-bit partner; Python ints don't have this problem).
- Squaring `x` before using it for the current bit, which shifts every power by one.
- Computing `x ** (n // 2)` twice in the recursive version, which makes it O(n) again.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [powx-n](https://leetcode.com/problems/powx-n/)
