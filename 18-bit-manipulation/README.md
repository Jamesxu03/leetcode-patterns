# Bit Manipulation

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- The problem talks about **binary digits, 32-bit integers, or "without using + / extra memory"**.
- Every value appears **in pairs except one**, or one value is **missing from a range**: XOR
  cancels the pairs.
- You need to **count, clear or move individual bits** (popcount, reversing bits).
- Arithmetic must be built from scratch or must **respect 32-bit overflow**.

## Core idea
Work on the binary form directly with a handful of operators: `&` (both bits 1), `|` (either),
`^` (different), `~` (flip), `<<` and `>>` (shift). A few identities do most of the work:
`x ^ x = 0` and `x ^ 0 = x` (pairs cancel), `n & (n - 1)` clears the lowest 1 bit, `n & 1` reads
the lowest bit, and `i >> 1` drops it. Python's integers have no fixed width, so whenever the
problem means "32-bit", **mask with `0xFFFFFFFF`** and convert back to a signed value at the end.

## How it runs
Picking the trick:

```mermaid
flowchart TD
    A["Read the problem"] --> B{"Pairs cancel or one value missing?"}
    B -->|"yes"| C["XOR everything together"]
    B -->|"no"| D{"Count or remove 1 bits?"}
    D -->|"yes"| E["n AND (n - 1) clears the lowest 1"]
    D -->|"no"| F{"Rebuild bits in a new order?"}
    F -->|"yes"| G["Shift result left, OR in n AND 1, shift n right"]
    F -->|"no"| H{"Add without plus?"}
    H -->|"yes"| I["XOR for sum, AND shifted left for carry, mask to 32 bits"]
    H -->|"no"| J["Digit loop with an overflow check before each push"]
```

## Code template
```python
MASK = 0xFFFFFFFF      # keep 32 bits
MAX_INT = 0x7FFFFFFF   # largest positive 32-bit value


def bit_loop(n: int) -> int:
    # Step 1: start with an empty answer
    res = 0
    # Step 2: look at one bit at a time (fixed 32 rounds when the width matters)
    for _ in range(32):
        bit = n & 1            # read the lowest bit
        res = (res << 1) | bit  # or: count it, XOR it in, ...
        n >>= 1                # move to the next bit
    return res


def to_signed(x: int) -> int:
    # Step 3: turn a 32-bit pattern back into a Python int with the right sign
    x &= MASK
    return x if x <= MAX_INT else ~(x ^ MASK)


# Useful one-liners
# x ^ x == 0, x ^ 0 == x          -> pairs cancel (Single Number, Missing Number)
# n & (n - 1)                     -> clear the lowest 1 bit (Number of 1 Bits)
# bits[i] = bits[i >> 1] + (i & 1) -> reuse a smaller answer (Counting Bits)
```

## Example walkthrough
[Single Number](single-number/README.md) on `[6, 3, 9, 3, 6]`, XOR-ing left to right:

| Step | x (binary) | res (binary) after `res ^= x` |
|---|---|---|
| 1 | `0110` | `0110` |
| 2 | `0011` | `0101` |
| 3 | `1001` | `1100` |
| 4 | `0011` | `1111` |
| 5 | `0110` | `1001` = 9 |

Every bit column flips once per 1 it meets. The pairs 6, 6 and 3, 3 flip each column an even number
of times, so only 9's bits survive.

## Common mistakes
- Operator precedence: `+` and `-` bind tighter than `&`, `^`, `|`, and `<<` / `>>` bind tighter
  than `&` too. Write the parentheses.
- Forgetting the 32-bit mask in Python: negative numbers have "infinitely many" leading 1s, so loops
  that wait for 0 never stop.
- Stopping a 32-round loop early when `n` hits 0 (Reverse Bits needs those trailing zeros).
- Using Python's `%` and `//` on negative numbers: they round towards minus infinity.

## Watch it
- VisuAlgo: [bitmask](https://visualgo.net/en/bitmask) shows set, clear, toggle and lowest-bit
  operations on a live binary number.

## Problems (roadmap order)
| Problem | Difficulty | Key trick |
|---|---|---|
| [Single Number](single-number/README.md) | Easy | XOR everything; pairs cancel |
| [Number of 1 Bits](number-of-1-bits/README.md) | Easy | `n & (n - 1)` clears one 1 bit per round |
| [Counting Bits](counting-bits/README.md) | Easy | `bits[i] = bits[i >> 1] + (i & 1)` |
| [Reverse Bits](reverse-bits/README.md) | Easy | 32 rounds: shift result left, add n's lowest bit |
| [Missing Number](missing-number/README.md) | Easy | XOR all indices, n, and values |
| [Sum of Two Integers](sum-of-two-integers/README.md) | Medium | XOR is sum, AND shifted left is carry; mask to 32 bits |
| [Reverse Integer](reverse-integer/README.md) | Medium | Pop and push digits, check overflow before pushing |
