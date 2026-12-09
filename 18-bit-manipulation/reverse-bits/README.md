# Reverse Bits

**NeetCode 150** · Bit Manipulation · Easy · LeetCode #190

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Treat the input as an unsigned number written with exactly 32 binary digits (leading zeros
included). Reverse the order of those 32 digits, so the last bit becomes the first, and return the
number that the reversed bit string represents.

```python
def reverseBits(self, n: int) -> int
```

**Example:** `n = 11` is `000…0001011` (28 zeros, then `1011`). Reversed it's `1101000…000`
(`1101`, then 28 zeros), which is `3489660928`.

## Key idea

Build the answer one bit at a time, like popping from one stack and pushing onto another: take
`n`'s lowest bit (`n & 1`), shift the answer left to make room and drop the bit in, then shift `n`
right. The **fixed 32 rounds** are what turn `n`'s leading zeros into trailing zeros of the answer.
Going through a string (`bin(n)[2:].zfill(32)[::-1]`) works but is the slow, non-bitwise way.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start with `res = 0`.**
2. **Always do 32 rounds**, even if `n` becomes 0 early.
3. **Move one bit:** `res = (res << 1) | (n & 1)`.
4. **Next bit of n:** `n >>= 1`.

## Visual

```mermaid
flowchart TD
    A["res = 0, round = 0"] --> B{"round less than 32?"}
    B -->|"no"| C["Return res"]
    B -->|"yes"| D["res = res shifted left 1, OR lowest bit of n"]
    D --> E["n = n shifted right 1, round += 1"]
    E --> B
```

Trace for `n = 11` (`1011`):

| Round | n (binary) before | n & 1 | res (binary) after |
|---|---|---|---|
| 1 | `1011` | 1 | `1` |
| 2 | `101` | 1 | `11` |
| 3 | `10` | 0 | `110` |
| 4 | `1` | 1 | `1101` |
| 5 … 32 | `0` | 0 | `1101` followed by one more `0` each round |
| end | | | `1101` + 28 zeros = **3489660928** |

```
 n   : 0000 0000 0000 0000 0000 0000 0000 1011
 res : 1101 0000 0000 0000 0000 0000 0000 0000
       ^^^^                               ^^^^
       the last four bits of n (1011), read backwards, become the first four of res
```

## Complexity

- **Time:** O(32) = O(1).
- **Space:** O(1).

The string version is also O(32) but builds strings. A divide-and-conquer version swaps halves,
then quarters, … with masks in 5 steps; worth knowing, not needed.

## Common mistakes

- Stopping when `n` becomes 0: the result is then missing the trailing zeros (here you'd return 13).
- Shifting `res` after adding the bit instead of before: the answer ends up shifted one place too far.
- In other languages, `>>` on a signed int drags the sign bit; Python's ints don't have this issue.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [reverse-bits](https://leetcode.com/problems/reverse-bits/)
