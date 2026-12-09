# Multiply Strings

**NeetCode 150** · Math & Geometry · Medium · LeetCode #43

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Two non-negative whole numbers are given as strings of digits, possibly far too long for any
built-in integer type. Return their product, also as a string of digits. You may not just convert
the whole strings to integers.

```python
def multiply(self, num1: str, num2: str) -> str
```

**Example:** `num1 = "23"`, `num2 = "45"` → `"1035"`.

## Key idea

Do the multiplication you learned in school, but add every partial product straight into one
result array. If digits are numbered from the right starting at 0, digit `i` of `num1` times digit
`j` of `num2` belongs to **position `i + j`** of the result, and anything above 9 carries into
position `i + j + 1`. The product of an m-digit and an n-digit number has at most m + n digits, so
one array of that size is enough. Writing out each partial product as a string and adding strings
works too, but is clumsier and slower in practice.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Zero shortcut:** if either string is `"0"`, return `"0"`.
2. **Result slots:** `res = [0] * (m + n)`, lowest digit first. Reverse both strings so index 0 is the
   ones digit.
3. **Multiply every digit pair:** `res[i + j] += a[i] * b[j]`, then move the overflow:
   `res[i + j + 1] += res[i + j] // 10` and `res[i + j] %= 10`.
4. **Clean up:** pop leading zeros (they sit at the end of `res`), reverse, and join into a string.

## Visual

```mermaid
flowchart TD
    A{"num1 or num2 is 0?"} -->|"yes"| B["Return 0"]
    A -->|"no"| C["res = m+n zeros, reverse both strings"]
    C --> D["Next digit pair: i in num1, j in num2"]
    D --> E["res at i+j += digit i * digit j"]
    E --> F["Carry res at i+j // 10 into slot i+j+1, keep the remainder"]
    F --> G{"More pairs?"}
    G -->|"yes"| D
    G -->|"no"| H["Strip leading zeros, reverse, join"]
```

Trace for `"23" × "45"` (reversed: `a = "32"`, `b = "54"`):

| Step | i, j | a[i] × b[j] | res (slot 0 → 3) after carrying |
|---|---|---|---|
| start | | | `[0, 0, 0, 0]` |
| 1 | 0, 0 | 3 × 5 = 15 | `[5, 1, 0, 0]` |
| 2 | 0, 1 | 3 × 4 = 12 | `[5, 3, 1, 0]` (slot 1: 1 + 12 = 13) |
| 3 | 1, 0 | 2 × 5 = 10 | `[5, 3, 2, 0]` (slot 1: 3 + 10 = 13) |
| 4 | 1, 1 | 2 × 4 = 8 | `[5, 3, 0, 1]` (slot 2: 2 + 8 = 10) |
| end | | | reversed → `"1035"` |

```
            2   3
         ×  4   5
         --------
           1  1 5      23 x 5
       +   9  2        23 x 4, shifted one place
       ----------
         1 0  3 5
 slot:   3 2  1 0      digit i of num1 and digit j of num2 land in slot i+j
```

## Complexity

- **Time:** O(m · n). Every digit pair is multiplied once.
- **Space:** O(m + n) for the result array.

Converting with `int()` would be O(1) to write but is forbidden; adding m shifted partial-product
strings one by one is also O(m · n) but with more copying.

## Common mistakes

- Making the result array only `max(m, n)` or `m + n - 1` long: the final carry has nowhere to go.
- Forgetting to strip leading zeros: `"12" × "34"` has 4 slots but the product 408 needs only 3,
  so the raw result would read `"0408"`.
- Mixing up directions: index from the right (reverse first), or the slot formula changes to
  `i + j + 1` with carry into `i + j`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [multiply-strings](https://leetcode.com/problems/multiply-strings/)
