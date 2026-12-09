# Permutation In String

**NeetCode 150** · Sliding Window · Medium · LeetCode #567

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Two lowercase strings, `s1` and `s2`. Is there a block of consecutive characters in `s2` that
uses exactly the letters of `s1`, in any order? Return `True` if some rearrangement of `s1`
appears inside `s2` as a contiguous piece, otherwise `False`.

```python
def checkInclusion(self, s1: str, s2: str) -> bool
```

**Example:** `s1 = "ca"`, `s2 = "xbacz"` → `True`: the piece `"ac"` (indices 2–3) is `"ca"` rearranged.

## Key idea

A rearrangement of `s1` is any piece of `s2` with the **same letter counts** and the same length.
So slide a window of length `len(s1)` across `s2`, adding one letter on the right and removing
one on the left. Comparing two 26-long count arrays at every position is already O(26·n); the
NeetCode trick keeps a running `matches` = number of letters whose counts agree, and only the two
letters that changed can change it, so each slide is O(1). Trying every permutation of `s1` is
O(n!).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Count the first window:** `c1` for `s1`, `c2` for `s2[0 : len(s1)]`.
2. **Count agreeing letters:** `matches` = how many of the 26 positions have `c1[i] == c2[i]`.
3. **Add on the right:** increase `c2` for `s2[r]`. If it now equals `c1`, `matches += 1`; if it
   just went one past `c1`, `matches -= 1`.
4. **Remove on the left:** decrease `c2` for `s2[l]`, with the mirror rule, then `l += 1`.
5. **Check:** before each slide (and once after the loop) return `True` if `matches == 26`.

## Visual

```mermaid
flowchart TD
    A["Count s1 and the first window of s2"] --> B["matches = letters with equal counts"]
    B --> C{"matches = 26?"}
    C -->|"yes"| D["Return True"]
    C -->|"no"| E{"Any characters left to add?"}
    E -->|"no"| F["Return False"]
    E -->|"yes"| G["Add s2 at r: update its count and matches"]
    G --> H["Remove s2 at l: update its count and matches, l = l + 1"]
    H --> C
```

Trace for `s1 = "ca"`, `s2 = "xbacz"` (`c1`: a1 c1; only letters with non-zero counts shown):

| Step | window | added | removed | `c2` after | matches | 26? |
|---|---|---|---|---|---|---|
| start | `xb` | | | x1 b1 | 22 (a, b, c, x differ) | no |
| 1 | `ba` | a → a1 = c1 (+1) | x → x0 = c1 (+1) | b1 a1 | 24 | no |
| 2 | `ac` | c → c1 = c1 (+1) | b → b0 = c1 (+1) | a1 c1 | 26 | **yes** → `True` |

```
s2:     x  b  a  c  z
index:  0  1  2  3  4
       [x  b]               start
          [b  a]            step 1
             [a  c]         step 2: counts a1 c1 match s1
```

## Complexity

- **Time:** O(n) for n = `len(s2)`, plus O(26) setup. Each slide does constant work.
- **Space:** O(1). Two arrays of 26 counts.

Comparing full count arrays on each slide is O(26·n). Sorting every window is O(n · m log m)
for m = `len(s1)`. Generating all permutations of `s1` is O(m!).

## Common mistakes

- Forgetting to check the **last** window after the loop ends.
- Updating `matches` wrongly: going from equal to unequal must subtract 1, but only when the count
  moves *one step away* from `c1`, not on every change.
- Not handling `len(s1) > len(s2)` first, which reads past the end of `s2` while building the first window.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [permutation-in-string](https://leetcode.com/problems/permutation-in-string/)
