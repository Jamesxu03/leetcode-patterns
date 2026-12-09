# Longest Substring Without Repeating Characters

**NeetCode 150** · Sliding Window · Medium · LeetCode #3

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a string (letters, digits, spaces, symbols), find the longest stretch of **consecutive**
characters in which no character appears twice, and return its length.

```python
def lengthOfLongestSubstring(self, s: str) -> int
```

**Example:** `s = "abacdb"` → `4`: `"bacd"` (or `"acdb"`) has no repeats; any 5-long piece does.

## Key idea

Keep a **window** `s[l..r]` that never contains a repeat, plus a set of what's inside it. Move
`r` forward one character at a time; if the new character is already in the window, slide `l`
forward (removing characters from the set) until it isn't. Each character enters and leaves the
window at most once, so it's O(n). Checking every substring for repeats is O(n²) or worse.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Empty window:** `window = set()`, `l = 0`, `best = 0`.
2. **Shrink on a repeat:** while `s[r]` is in `window`, remove `s[l]` and `l += 1`.
3. **Add the new character:** `window.add(s[r])`.
4. **Record the size:** `best = max(best, r - l + 1)`.

## Visual

```mermaid
flowchart TD
    A["l = 0, window = empty set, best = 0"] --> B["Next r, c = s at r"]
    B --> C{"Is c already in window?"}
    C -->|"yes"| D["Remove s at l from window, l = l + 1"]
    D --> C
    C -->|"no"| E["Add c to window"]
    E --> F["best = max of best and r - l + 1"]
    F --> G{"More characters?"}
    G -->|"yes"| B
    G -->|"no"| H["Return best"]
```

Trace for `s = "abacdb"`:

| r | s[r] | Repeat? | Removed (l moves) | l | window after | size | best |
|---|---|---|---|---|---|---|---|
| 0 | a | no | | 0 | `{a}` | 1 | 1 |
| 1 | b | no | | 0 | `{a, b}` | 2 | 2 |
| 2 | a | yes | `a` (l → 1) | 1 | `{b, a}` | 2 | 2 |
| 3 | c | no | | 1 | `{b, a, c}` | 3 | 3 |
| 4 | d | no | | 1 | `{b, a, c, d}` | 4 | **4** |
| 5 | b | yes | `b` (l → 2) | 2 | `{a, c, d, b}` | 4 | 4 |

```
index:  0 1 2 3 4 5
char:   a b a c d b
          [b a c d]      window at r = 4, size 4
            [a c d b]    window at r = 5, size 4
```

## Complexity

- **Time:** O(n). `r` visits each character once, and `l` only ever moves forward, so the inner
  `while` runs at most n times in total.
- **Space:** O(m), where m is the number of distinct characters (bounded by the character set).

Brute force: check every substring for repeats, O(n²) with a set per start, O(n³) naively.

## Common mistakes

- Using `if` instead of `while` to shrink: one removal may not be enough to get rid of the repeat.
- Removing `s[r]` instead of `s[l]` when shrinking.
- Window size off by one: it's `r - l + 1`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [longest-substring-without-repeating-characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
