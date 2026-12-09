# Counting Bits

**NeetCode 150** · Bit Manipulation · Easy · LeetCode #338

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a non-negative integer `n`, build a list of length `n + 1` where position `i` holds how many
1s are in the binary form of `i`, for every `i` from 0 to `n`. Aim for one pass, without counting
each number's bits from scratch.

```python
def countBits(self, n: int) -> List[int]
```

**Example:** `n = 7` → `[0, 1, 1, 2, 1, 2, 2, 3]`.

## Key idea

Shifting `i` right by one (`i >> 1`) chops off its last bit, and the result is a smaller number
whose answer is already in the list. The chopped bit is `i & 1`. So
**`bits[i] = bits[i >> 1] + (i & 1)`**: a one-line DP. Counting each number's bits separately
costs O(log n) per number, O(n log n) in total.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Answer list:** `bits = [0] * (n + 1)`; `bits[0] = 0` is already right.
2. **Fill left to right:** for `i` from 1 to `n`, `bits[i] = bits[i >> 1] + (i & 1)`. Since
   `i >> 1 < i`, the value we read is always filled in already.

## Visual

Each number depends on itself shifted right by one (edge label = the bit that was chopped off):

```mermaid
flowchart LR
    N7["7 = 111, bits 3"] -->|"+1"| N3["3 = 11, bits 2"]
    N6["6 = 110, bits 2"] -->|"+0"| N3
    N5["5 = 101, bits 2"] -->|"+1"| N2["2 = 10, bits 1"]
    N4["4 = 100, bits 1"] -->|"+0"| N2
    N3 -->|"+1"| N1["1 = 1, bits 1"]
    N2 -->|"+0"| N1
    N1 -->|"+1"| N0["0, bits 0"]
```

Trace for `n = 7`:

| i | i in binary | i >> 1 (binary) | bits[i >> 1] | i & 1 | bits[i] |
|---|---|---|---|---|---|
| 0 | `000` | | | | 0 |
| 1 | `001` | `000` | 0 | 1 | 1 |
| 2 | `010` | `001` | 1 | 0 | 1 |
| 3 | `011` | `001` | 1 | 1 | 2 |
| 4 | `100` | `010` | 1 | 0 | 1 |
| 5 | `101` | `010` | 1 | 1 | 2 |
| 6 | `110` | `011` | 2 | 0 | 2 |
| 7 | `111` | `011` | 2 | 1 | 3 |

```
 i = 6 = 1 1 0
         \_/ \
   6>>1 = 3   last bit 0
 bits[6] = bits[3] + 0 = 2
```

## Complexity

- **Time:** O(n). Constant work per number.
- **Space:** O(1) extra besides the output list.

Running Number of 1 Bits on every `i` is O(n log n) time.

## Common mistakes

- Writing `bits[i >> 1] + i & 1` without parentheses: `+` binds tighter than `&`, so it computes
  `(bits[i >> 1] + i) & 1`.
- Making the list length `n` instead of `n + 1`: `n` itself is included.
- The other common DP, `bits[i] = 1 + bits[i - offset]` (offset = biggest power of 2 not above `i`),
  needs the offset updated exactly when `i` hits the next power of 2; off-by-one there is easy.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [counting-bits](https://leetcode.com/problems/counting-bits/)
