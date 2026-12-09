# Reverse Integer

**NeetCode 150** · Bit Manipulation · Medium · LeetCode #7

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Take a 32-bit signed integer and write its decimal digits in the opposite order, keeping the sign.
If the reversed number doesn't fit in a 32-bit signed integer (−2³¹ to 2³¹ − 1), return 0. Pretend
the machine can't hold anything bigger than 32 bits, so you can't just compute the big number and
compare it afterwards.

```python
def reverse(self, x: int) -> int
```

**Example:** `x = -3920` → `-293` (the trailing zero becomes a leading zero and disappears).
`x = 1999999999` → `0`, because 9999999991 is too big.

## Key idea

Pop digits off the end with `% 10` and push them onto the answer with `res * 10 + digit`. The only
tricky part is overflow: check **before** pushing whether `res * 10 + digit` would pass the limit.
Rearranged so no big number is ever formed: overflow happens exactly when
`res > (limit - digit) // 10`. Converting to a string and back is easy in Python but needs the
64-bit (or unlimited) number the problem says to avoid.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sign:** remember `sign`, work on `abs(x)`. The limit is `2³¹ − 1` for positive answers and
   `2³¹` for negative ones.
2. **Pop:** `x, digit = divmod(x, 10)`.
3. **Overflow check:** if `res > (limit - digit) // 10`, return 0.
4. **Push:** `res = res * 10 + digit`. Repeat from step 2 until `x` is 0.
5. **Sign back:** return `sign * res`.

## Visual

```mermaid
flowchart TD
    A["sign, x = abs x, res = 0"] --> B{"x = 0?"}
    B -->|"yes"| C["Return sign * res"]
    B -->|"no"| D["Pop: digit = x mod 10, x = x // 10"]
    D --> E{"res greater than (limit - digit) // 10?"}
    E -->|"yes"| F["Return 0: would overflow"]
    E -->|"no"| G["Push: res = res * 10 + digit"]
    G --> B
```

Trace for `x = -3920` (sign −1, limit 2³¹ = 2147483648):

| Step | x before | digit | (limit − digit) // 10 | overflow? | res after |
|---|---|---|---|---|---|
| 1 | 3920 | 0 | 214748364 | no | 0 |
| 2 | 392 | 2 | 214748364 | no | 2 |
| 3 | 39 | 9 | 214748363 | no | 29 |
| 4 | 3 | 3 | 214748364 | no | 293 |
| end | 0 | | | | sign · 293 = **−293** |

For `x = 1999999999` the last check is `res = 999999999` against `(2147483647 − 1) // 10 =
214748364`: 999999999 is bigger, so return 0 without ever building 9999999991.

```
 x:    3 9 2 0          res:   2 9 3
       | | | |                 ^ ^ ^
       | | | '-- popped first, becomes a leading 0 (vanishes)
       | | '---- popped 2nd -> first digit of res
       | '------ popped 3rd
       '-------- popped last -> last digit of res
```

## Complexity

- **Time:** O(number of digits) = O(log |x|), at most 10 rounds for 32-bit input.
- **Space:** O(1).

The string version (`int(str(abs(x))[::-1])` then a range check) is also O(digits) but relies on
building a number bigger than 32 bits.

## Common mistakes

- Using Python's `%` and `//` directly on a negative `x`: `-3920 % 10` is 0 but `-391 % 10` is 9
  and `-391 // 10` is −40, so the digits come out wrong. Work on `abs(x)`.
- Checking overflow after the push: in a real 32-bit setting the overflow has already happened.
- Using the same limit for both signs: negative answers may go one further, down to −2³¹.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [reverse-integer](https://leetcode.com/problems/reverse-integer/)
