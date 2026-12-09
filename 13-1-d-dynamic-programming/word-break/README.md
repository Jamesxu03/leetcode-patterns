# Word Break

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #139

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a string `s` with no spaces and a list of dictionary words, can you cut `s` into pieces so
that every piece is a dictionary word? Words may be used any number of times.

```python
def wordBreak(self, s: str, wordDict: List[str]) -> bool
```

**Example:** `s = "catsdog"`, words `["cat", "cats", "dog"]` → `True` ("cats" + "dog"). Taking
"cat" first leaves "sdog", which fails, so a greedy choice can go wrong.

## Key idea

Let `dp[i]` mean "the first `i` letters can be cut into words". The prefix of length `i` works
exactly when some word `w` **ends at position `i`** and the prefix before it, `dp[i - len(w)]`,
also works. Filling `dp` left to right reuses every earlier answer, while trying all cuts
recursively without a cache is exponential.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Base case:** `dp[0] = True` (the empty prefix needs no words), all others `False`.
2. **Does some word end here?** For each `i`, try every word `w`: if `start = i - len(w) >= 0`,
   `dp[start]` is `True` and `s[start:i] == w`, set `dp[i] = True`.
3. **Answer:** `dp[len(s)]`.

## Visual

Which earlier cells make each `True` cell (edge label = the word that fits):

```mermaid
flowchart LR
    D0["dp 0 = True"] -->|"cat"| D3["dp 3 = True, but sdog fails"]
    D0 -->|"cats"| D4["dp 4 = True"]
    D4 -->|"dog"| D7["dp 7 = True"]
```

The dp array filling up for `"catsdog"`:

| i | prefix | word ending at i with a True start | dp[i] |
|---|---|---|---|
| 0 | "" | base case | True |
| 1 | "c" | none | False |
| 2 | "ca" | none | False |
| 3 | "cat" | "cat" from dp[0] | True |
| 4 | "cats" | "cats" from dp[0] | True |
| 5 | "catsd" | none | False |
| 6 | "catsdo" | none | False |
| 7 | "catsdog" | "dog" from dp[4] | **True** |

```
s:    c  a  t  s  d  o  g
i:   0  1  2  3  4  5  6  7
dp:  T  F  F  T  T  F  F  T
     |--cats-----|--dog---|
```

## Complexity

- **Time:** O(n · m · L) for `n` letters, `m` words of length up to `L` (each slice comparison is O(L)).
- **Space:** O(n). The dp array.

Brute force recursion over every possible first word is exponential in `n`.

## Common mistakes

- Greedy matching (always take the first or longest word that fits).
- Forgetting `dp[0] = True`, so nothing ever becomes True.
- Off-by-one between "first i letters" and "index i": `dp` has `len(s) + 1` cells.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [word-break](https://leetcode.com/problems/word-break/)
