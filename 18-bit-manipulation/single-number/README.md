# Single Number

**NeetCode 150** · Bit Manipulation · Easy · LeetCode #136

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a non-empty list of integers. Every value shows up exactly twice, except one value that
shows up only once. Find that lonely value, using linear time and only a constant amount of extra
memory.

```python
def singleNumber(self, nums: List[int]) -> int
```

**Example:** `[6, 3, 9, 3, 6]` → `9`.

## Key idea

XOR has three properties that solve this: `x ^ x = 0`, `x ^ 0 = x`, and the order of XORs doesn't
matter. XOR everything together and each pair wipes itself out, leaving only the single value. A
hash map or set of counts also works, but needs O(n) memory; sorting needs O(n log n) time.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start at 0:** `res = 0`, since XOR with 0 changes nothing.
2. **XOR every number in:** `res ^= x` for each `x`. Bit by bit, a column flips once per 1 it sees,
   so paired values flip it an even number of times and cancel.
3. **Return `res`:** only the unpaired value's bits are left.

## Visual

The running XOR for the example:

```mermaid
flowchart LR
    A["res = 0"] --> B["XOR 6: res = 6"]
    B --> C["XOR 3: res = 5"]
    C --> D["XOR 9: res = 12"]
    D --> E["XOR 3: res = 15"]
    E --> F["XOR 6: res = 9"]
    F --> G["Return 9"]
```

Trace for `[6, 3, 9, 3, 6]` in binary (4 bits are enough here):

| Step | x | x in binary | res before | res after (binary) | res after |
|---|---|---|---|---|---|
| 1 | 6 | `0110` | `0000` | `0110` | 6 |
| 2 | 3 | `0011` | `0110` | `0101` | 5 |
| 3 | 9 | `1001` | `0101` | `1100` | 12 |
| 4 | 3 | `0011` | `1100` | `1111` | 15 |
| 5 | 6 | `0110` | `1111` | `1001` | **9** |

```
 Regroup (order doesn't matter):
   (6 ^ 6) ^ (3 ^ 3) ^ 9
 =    0    ^    0    ^ 9  = 9
```

## Complexity

- **Time:** O(n). One pass.
- **Space:** O(1). One integer.

A counting dictionary is O(n) time and O(n) space; sorting and checking neighbours is O(n log n).

## Common mistakes

- Starting `res` at the first element and then also XOR-ing the first element again: it cancels
  itself out.
- Using `sum(set(nums)) * 2 - sum(nums)`: correct, but O(n) extra memory, which the problem rules out.
- Assuming negatives break XOR: Python XOR works on negative ints too (two's complement rules), and
  pairs still cancel.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [single-number](https://leetcode.com/problems/single-number/)
