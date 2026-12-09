# Valid Anagram

**NeetCode 150** · Arrays & Hashing · Easy · LeetCode #242

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Two strings `s` and `t` are given. Decide whether `t` can be made by shuffling the letters of
`s`, using every letter exactly as many times as it appears in `s`. Return `True` or `False`.

```python
def isAnagram(self, s: str, t: str) -> bool
```

**Example:** `s = "dusty"`, `t = "study"` → `True`: both have one each of d, u, s, t, y.

## Key idea

Order doesn't matter, only **how many of each character**. Build one counter: add 1 for every
character of `s`, subtract 1 for every character of `t`. If they're anagrams, everything cancels
to zero. Sorting both strings and comparing also works but costs O(n log n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Check lengths:** if `len(s) != len(t)`, return `False` immediately.
2. **Count characters:** walk both strings together; `count[a] += 1` for `s`, `count[b] -= 1` for `t`.
3. **Check every count is zero:** any non-zero count means a character is extra or missing.

## Visual

```mermaid
flowchart TD
    A["Start"] --> B{"Same length?"}
    B -->|"no"| C["Return False"]
    B -->|"yes"| D["For each position: count of s char +1, count of t char -1"]
    D --> E{"Every count equal to 0?"}
    E -->|"yes"| F["Return True"]
    E -->|"no"| G["Return False"]
```

Trace for `s = "aab"`, `t = "abb"` (not anagrams):

| Step | char from s | char from t | `count` after |
|---|---|---|---|
| 1 | a | a | `{a: 0}` |
| 2 | a | b | `{a: 1, b: -1}` |
| 3 | b | b | `{a: 1, b: -1}` |
| check | | | `a` is 1 → return `False` |

```
s:  a a b      count  a: +1   (one a too many in s)
t:  a b b             b: -1   (one b too many in t)
```

## Complexity

- **Time:** O(n). One pass to count, one pass over at most 26 keys.
- **Space:** O(1). The counter holds at most 26 lowercase letters (O(k) for a k-letter alphabet).

Sorting both strings and comparing is O(n log n) time.

## Common mistakes

- Forgetting the length check and then only looping over `s`, which misses extra letters in `t`.
- Using two sets: `set("aab") == set("abb")` is `True` but the counts differ.
- Checking only that counts are non-negative instead of exactly zero.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [valid-anagram](https://leetcode.com/problems/valid-anagram/)
