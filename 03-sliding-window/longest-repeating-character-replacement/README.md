# Longest Repeating Character Replacement

**NeetCode 150** · Sliding Window · Medium · LeetCode #424

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have a string of uppercase letters and a budget `k`. You may overwrite up to `k` characters,
each with any uppercase letter you like. Afterwards, what's the longest stretch of consecutive
characters that are all the same letter? Return its length.

```python
def characterReplacement(self, s: str, k: int) -> int
```

**Example:** `s = "BAAACB"`, `k = 1` → `4`: overwrite the first `B` to get `"AAAA"` at indices 0–3.

## Key idea

For a window, the cheapest way to make it one letter is to keep its **most common letter** and
overwrite the rest. So a window is fine when `window length - max_freq <= k`. Slide a window:
grow with `r`, and when it needs more than `k` changes, move `l` forward. A neat detail: `max_freq`
never has to be decreased when `l` moves, because a window only beats `best` if some letter
reaches a **higher** count than before. Checking every substring is O(n²) or worse.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Counts and top count:** `count = {}`, `max_freq = 0`, `l = 0`, `best = 0`.
2. **Grow the window:** add `s[r]` to `count`; `max_freq = max(max_freq, count[s[r]])`.
3. **Shrink if too expensive:** while `(r - l + 1) - max_freq > k`, decrement `count[s[l]]`, `l += 1`.
4. **Record the length:** `best = max(best, r - l + 1)`.

## Visual

```mermaid
flowchart TD
    A["l = 0, counts empty, max_freq = 0"] --> B["Next r: count s at r, update max_freq"]
    B --> C{"window length - max_freq greater than k?"}
    C -->|"yes"| D["Decrease count of s at l, l = l + 1"]
    D --> C
    C -->|"no"| E["best = max of best and window length"]
    E --> F{"More characters?"}
    F -->|"yes"| B
    F -->|"no"| G["Return best"]
```

Trace for `s = "BAAACB"`, `k = 1`:

| r | s[r] | counts after adding | max_freq | len − max_freq | Shrink? | l | best |
|---|---|---|---|---|---|---|---|
| 0 | B | B1 | 1 | 1 − 1 = 0 | no | 0 | 1 |
| 1 | A | B1 A1 | 1 | 2 − 1 = 1 | no | 0 | 2 |
| 2 | A | B1 A2 | 2 | 3 − 2 = 1 | no | 0 | 3 |
| 3 | A | B1 A3 | 3 | 4 − 3 = 1 | no | 0 | **4** |
| 4 | C | B1 A3 C1 | 3 | 5 − 3 = 2 | drop `B` | 1 | 4 |
| 5 | B | A3 C1 B1 | 3 | 5 − 3 = 2 | drop `A` | 2 | 4 |

```
index:  0 1 2 3 4 5
char:   B A A A C B
       [B A A A]          r = 3: keep A, overwrite 1 B → length 4
         [A A A C]        r = 4 after shrinking: overwrite the C → still 4
```

## Complexity

- **Time:** O(n). `r` and `l` each move forward at most n times.
- **Space:** O(1). At most 26 letter counts.

Brute force: for every substring, compute its counts and check `length - max count <= k`: O(n²)
with running counts, O(n³) naively.

## Common mistakes

- Counting how many characters differ from `s[l]` instead of from the **most common** letter.
- Recomputing `max(count.values())` after every shrink: correct but slower, and not needed.
- Using the number of distinct letters instead of `length - max_freq` as the cost.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [longest-repeating-character-replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)
