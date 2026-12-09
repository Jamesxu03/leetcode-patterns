# Longest Palindromic Substring

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #5

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a string `s`, return the longest contiguous piece of it that reads the same forwards and
backwards. If several are equally long, any of them is accepted (this solution returns the first).

```python
def longestPalindrome(self, s: str) -> str
```

**Example:** `s = "xabay"` → `"aba"`.

## Key idea

A palindrome is symmetric around its **centre**, which is either a single letter (odd length) or
the gap between two letters (even length). There are only `2n - 1` centres, and from each one we
can grow outwards while the two ends match. Checking every substring separately is O(n³); a 2-D
DP table `isPal[i][j]` gets O(n²) time but also O(n²) memory. Centre expansion is O(n²) time and
O(1) memory.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Both centre types:** for every index `center`, try `(l, r) = (center, center)` and
   `(center, center + 1)`.
2. **Expand while the ends match:** while `l` and `r` are inside the string and `s[l] == s[r]`,
   move `l` left and `r` right.
3. **Keep the longest:** the loop stops one step too far, so the palindrome is `s[l + 1 .. r - 1]`.
   If it is longer than the best so far, remember its bounds.

## Visual

What happens at one centre:

```mermaid
flowchart TD
    A["Pick a centre: l and r"] --> B{"l and r inside and s at l equals s at r?"}
    B -->|"yes"| C["l = l - 1, r = r + 1"]
    C --> B
    B -->|"no"| D["Palindrome is from l + 1 to r - 1"]
    D --> E{"Longer than best?"}
    E -->|"yes"| F["best = this one"]
    E -->|"no"| G["Next centre"]
    F --> G
```

Expanding at centre 2 of `"xabay"`:

```
index:  0  1  2  3  4
s:      x  a  b  a  y
              ^          start l = r = 2 ("b")
           ^     ^       a == a, grow  -> "aba"
        ^           ^    x != y, stop
```

Trace over all centres (odd centre, then even centre):

| Centre | Type | Expansion | Palindrome found | Best so far |
|---|---|---|---|---|
| 0 | odd | x | "x" | "x" |
| 0 | even | x vs a fails | none | "x" |
| 1 | odd | a, then x vs b fails | "a" | "x" |
| 1 | even | a vs b fails | none | "x" |
| 2 | odd | b, a = a, then x vs y fails | "aba" | **"aba"** |
| 2 | even | b vs a fails | none | "aba" |
| 3 | odd | a, then b vs y fails | "a" | "aba" |
| 4 | odd | y | "y" | "aba" |

## Complexity

- **Time:** O(n²). 2n - 1 centres, each expanding up to n/2 times.
- **Space:** O(1). Only indices are stored.

Brute force checks all O(n²) substrings in O(n) each: O(n³).

## Common mistakes

- Only trying odd centres, so `"zbbq"` returns `"z"` instead of `"bb"`.
- Off-by-one when reading the result: after the loop, `l` and `r` are one step **past** the palindrome.
- Building substrings inside the loop (slow); store indices and slice once at the end.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [longest-palindromic-substring](https://leetcode.com/problems/longest-palindromic-substring/)
