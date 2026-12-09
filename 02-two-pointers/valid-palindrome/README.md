# Valid Palindrome

**NeetCode 150** · Two Pointers · Easy · LeetCode #125

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a string, throw away everything that isn't a letter or a digit and treat upper- and
lowercase as the same. Does what's left read the same forwards and backwards? Return `True` or
`False`. An empty result counts as a palindrome.

```python
def isPalindrome(self, s: str) -> bool
```

**Example:** `s = "Top spot!"` → `True`: the letters are `topspot`, which reversed is still `topspot`.

## Key idea

Compare the string from **both ends at once** with two pointers, skipping junk characters on the
fly. Building a cleaned lowercase copy and comparing it with its reverse also works in O(n) time,
but needs O(n) extra memory; the pointer version needs none.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Skip junk on the left:** while `s[l]` isn't alphanumeric, `l += 1`.
2. **Skip junk on the right:** while `s[r]` isn't alphanumeric, `r -= 1`.
3. **Compare ignoring case:** if `s[l].lower() != s[r].lower()`, return `False`.
4. **Move inward:** `l += 1`, `r -= 1`; when the pointers meet, return `True`.

Both skip loops also check `l < r` so they can't run off the string.

## Visual

```mermaid
flowchart TD
    A["l = 0, r = last index"] --> B{"l less than r?"}
    B -->|"no"| G["Return True"]
    B -->|"yes"| C["Skip non letters and digits at l, then at r"]
    C --> D{"Lowercase s at l equals lowercase s at r?"}
    D -->|"no"| E["Return False"]
    D -->|"yes"| F["l = l + 1, r = r - 1"]
    F --> B
```

Trace for `s = "Top spot!"` (indices 0–8):

| Step | l | r | after skipping | compare | Result |
|---|---|---|---|---|---|
| 1 | 0 | 8 | r skips `!` → 7 | `T` vs `t` | match |
| 2 | 1 | 6 | | `o` vs `o` | match |
| 3 | 2 | 5 | | `p` vs `p` | match |
| 4 | 3 | 4 | l skips space → 4 | `s` vs `s` (same cell) | match, pointers cross → return `True` |

```
index:  0 1 2 3 4 5 6 7 8
char:   T o p _ s p o t !
        l→              ←r
```

## Complexity

- **Time:** O(n). Each pointer moves across the string at most once.
- **Space:** O(1). Only two indices.

The "clean, then compare with the reverse" approach is O(n) time and O(n) space.

## Common mistakes

- Forgetting `l < r` inside the skip loops, which can run past the other pointer or off the end.
- Forgetting digits: `isalnum()` keeps them, `isalpha()` would wrongly drop them.
- Comparing without `.lower()`, so `"T"` and `"t"` don't match.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [valid-palindrome](https://leetcode.com/problems/valid-palindrome/)
