# Minimum Window Substring

**NeetCode 150** · Sliding Window · Hard · LeetCode #76

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a string `s` and a string `t` (letters, case matters). Find the **shortest** block of
consecutive characters in `s` that contains every character of `t`, counting repeats (if `t` has
two `A`s, the block needs at least two `A`s). Return that block, or `""` if no block works. The
answer is unique when it exists.

```python
def minWindow(self, s: str, t: str) -> str
```

**Example:** `s = "CBDAEBA"`, `t = "AB"` → `"BA"` (the last two characters).

## Key idea

Use a variable-size window: **expand** `r` until the window covers `t`, then **shrink** `l` as
far as possible while it still covers `t`, recording the smallest valid window. To avoid
re-comparing whole count maps, track `have` = number of distinct characters of `t` whose count in
the window is high enough; the window is valid exactly when `have == need`. Checking every
substring is O(n²) windows, each needing a count check.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Targets:** `need_count` from `t`, `need = len(need_count)`, `have = 0`, empty `window`.
2. **Grow:** add `s[r]` to `window`; if its count just reached `need_count[s[r]]`, `have += 1`.
3. **Record and shrink:** while `have == need`, save the window if it's the smallest so far, then
   remove `s[l]`; if that drops a needed count below target, `have -= 1`; `l += 1`.
4. **Return:** the best window, or `""` if none was found.

## Visual

```mermaid
flowchart TD
    A["Count t into need_count, have = 0, l = 0"] --> B["Next r: add s at r to window"]
    B --> C{"Count of s at r just reached its target?"}
    C -->|"yes"| D["have = have + 1"]
    C -->|"no"| E{"have = need?"}
    D --> E
    E -->|"yes"| F["Save window if smallest so far"]
    F --> G["Remove s at l, l = l + 1, have = have - 1 if a target broke"]
    G --> E
    E -->|"no"| H{"More characters?"}
    H -->|"yes"| B
    H -->|"no"| I["Return best window or empty string"]
```

Trace for `s = "CBDAEBA"`, `t = "AB"` (need = 2):

| r | s[r] | have after grow | Shrinking (l, window, action) | best |
|---|---|---|---|---|
| 0 | C | 0 | | none |
| 1 | B | 1 | | none |
| 2 | D | 1 | | none |
| 3 | A | 2 | l=0 `CBDA` save (4), drop C; l=1 `BDA` save (3), drop B → have 1 | `BDA` |
| 4 | E | 1 | | `BDA` |
| 5 | B | 2 | l=2 `DAEB` (4), drop D; l=3 `AEB` (3, not smaller), drop A → have 1 | `BDA` |
| 6 | A | 2 | l=4 `EBA` (3), drop E; l=5 `BA` save (2), drop B → have 1 | **`BA`** |

```
index:  0 1 2 3 4 5 6
char:   C B D A E B A
          [B D A]          first valid window that can't shrink: length 3
                  [B A]    final answer: length 2
```

## Complexity

- **Time:** O(n + m). Building `need_count` is O(m); `r` and `l` each move forward at most n times.
- **Space:** O(m + k): the count maps, where k is the number of distinct characters in `s`.

Brute force: check all O(n²) substrings, each in O(n) or O(alphabet), so O(n³) or O(n² · 52).

## Common mistakes

- Incrementing `have` every time a needed character is added, instead of only when its count
  **reaches exactly** the target (extra copies shouldn't count twice).
- Decrementing `have` on every removal, instead of only when a count drops **below** its target.
- Recording the window after shrinking instead of before, which saves an invalid window.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [minimum-window-substring](https://leetcode.com/problems/minimum-window-substring/)
