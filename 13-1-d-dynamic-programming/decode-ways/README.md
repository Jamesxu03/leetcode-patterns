# Decode Ways

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #91

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Letters were turned into numbers (A = 1, B = 2, ..., Z = 26) and glued together into one digit
string `s`, with no separators. Count how many different letter sequences could have produced `s`.
A piece can't start with `0`, so `"06"` is not a letter.

```python
def numDecodings(self, s: str) -> int
```

**Example:** `s = "1227"` → `3`: 1 2 2 7 (ABBG), 12 2 7 (LBG), 1 22 7 (AVG). `27` is too big.

## Key idea

Look at how the first `i` digits **end**: the last piece is either one digit (fine unless it is
`0`) or two digits (fine if they make 10 to 26). So
`dp(i) = dp(i - 1) [if the last digit works alone] + dp(i - 2) [if the last two work together]`.
Trying every split recursively is exponential because the same suffixes are re-decoded many times.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Base case:** `dp(0) = 1` (the empty prefix decodes one way). Keep `prev2 = dp(i - 2)` and
   `prev1 = dp(i - 1)`.
2. **Last digit alone:** if `s[i - 1] != "0"`, add `dp(i - 1)`.
3. **Last two digits together:** if `i >= 2` and `10 <= int(s[i-2:i]) <= 26`, add `dp(i - 2)`.

## Visual

Which earlier cells feed each cell for `"1227"` (edge label = the last piece):

```mermaid
flowchart LR
    D0["dp 0 = 1"] -->|"1"| D1["dp 1 = 1"]
    D1 -->|"2"| D2["dp 2 = 2"]
    D0 -->|"12"| D2
    D2 -->|"2"| D3["dp 3 = 3"]
    D1 -->|"22"| D3
    D3 -->|"7"| D4["dp 4 = 3"]
```

There is no edge from `dp 2` to `dp 4`, because `27` is not a letter.

The dp array filling up:

| i | prefix | last digit alone | last two digits | dp(i) | dp so far |
|---|---|---|---|---|---|
| 0 | "" | | | 1 | [1] |
| 1 | "1" | "1" ok → +dp(0) = 1 | none | 1 | [1, 1] |
| 2 | "12" | "2" ok → +dp(1) = 1 | "12" ok → +dp(0) = 1 | 2 | [1, 1, 2] |
| 3 | "122" | "2" ok → +dp(2) = 2 | "22" ok → +dp(1) = 1 | 3 | [1, 1, 2, 3] |
| 4 | "1227" | "7" ok → +dp(3) = 3 | "27" too big | **3** | [1, 1, 2, 3, 3] |

## Complexity

- **Time:** O(n). One pass, constant work per digit.
- **Space:** O(1). Two variables.

Brute force recursion over all splits is O(2^n).

## Common mistakes

- Treating `"0"` as a valid single piece, or `"05"` as a valid two-digit piece (it must be 10 to 26).
- Returning 1 for a string that starts with `0`: it has 0 decodings.
- Using `<= 26` but forgetting the `>= 10` part of the two-digit check.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [decode-ways](https://leetcode.com/problems/decode-ways/)
