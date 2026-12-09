# Number of 1 Bits

**NeetCode 150** · Bit Manipulation · Easy · LeetCode #191

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a non-negative integer that fits in 32 bits, return how many of its binary digits are 1
(this count is also called the Hamming weight or popcount).

```python
def hammingWeight(self, n: int) -> int
```

**Example:** `n = 44`, binary `101100` → `3`.

## Key idea

`n - 1` flips the lowest 1 bit of `n` to 0 and every 0 below it to 1. So `n & (n - 1)` is `n` with
its **lowest 1 bit cleared** and everything else unchanged. Repeat until `n` is 0; the number of
rounds is the number of 1 bits. Checking all 32 positions one by one (`n & 1`, then shift) also
works but always does 32 rounds, even for a number like 1.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start the count at 0.**
2. **Clear the lowest 1 bit:** while `n` is not 0, do `n &= n - 1`.
3. **Count it:** `count += 1` each round. When `n` reaches 0, return `count`.

## Visual

```mermaid
flowchart TD
    A["count = 0"] --> B{"n = 0?"}
    B -->|"yes"| C["Return count"]
    B -->|"no"| D["n = n AND (n - 1): lowest 1 bit cleared"]
    D --> E["count += 1"]
    E --> B
```

Trace for `n = 44`:

| Round | n (binary) | n − 1 (binary) | n & (n − 1) | count |
|---|---|---|---|---|
| 1 | `101100` | `101011` | `101000` | 1 |
| 2 | `101000` | `100111` | `100000` | 2 |
| 3 | `100000` | `011111` | `000000` | 3 |
| end | `000000` | | stop | **3** |

```
   n     = 1 0 1 1 0 0
   n - 1 = 1 0 1 0 1 1     lowest 1 became 0, the zeros below became 1
   AND   = 1 0 1 0 0 0     so only that one bit disappears
                 ^
```

## Complexity

- **Time:** O(k), where k is the number of 1 bits (at most 32), so O(1) for 32-bit input.
- **Space:** O(1).

The bit-by-bit loop (`count += n & 1; n >>= 1`) is O(32) every time. `bin(n).count("1")` is a
handy one-liner but skips the point of the exercise.

## Common mistakes

- Writing `n & n - 1` and worrying about precedence: in Python `-` binds tighter than `&`, so it
  is correct, but `n & (n - 1)` is clearer.
- In languages with signed ints, shifting a negative number right with `>>` fills in 1s and never
  reaches 0. Python's input here is non-negative, so that can't happen.
- Using `n % 2` and `n // 2`: correct, but it's the slow bit-by-bit method in disguise.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [number-of-1-bits](https://leetcode.com/problems/number-of-1-bits/)
