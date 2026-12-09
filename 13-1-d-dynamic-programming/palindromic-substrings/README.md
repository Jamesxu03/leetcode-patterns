# Palindromic Substrings

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #647

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Count how many contiguous pieces of the string `s` are palindromes. Pieces at different positions
count separately even if they contain the same letters.

```python
def countSubstrings(self, s: str) -> int
```

**Example:** `s = "aba"` → `4`: `"a"` (index 0), `"b"`, `"a"` (index 2), and `"aba"`.

## Key idea

Every palindrome has exactly one centre (a letter, or a gap between two letters). Expanding from a
centre, **each successful step is a new palindrome**: if `s[l..r]` is a palindrome and the next
two letters outside match, the bigger piece is one too. So expand from all `2n - 1` centres and
count every match. Checking all O(n²) substrings one by one costs O(n³).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Both centre types:** for each `center`, start at `(center, center)` and `(center, center + 1)`.
2. **Count while expanding:** while the ends are inside and equal, `count += 1`, then widen.
3. **No double counting:** each palindrome is found from its own single centre only, so `count`
   is already the answer.

## Visual

The expansion loop, with the counter:

```mermaid
flowchart TD
    A["For each centre: odd start and even start"] --> B{"Ends inside and equal?"}
    B -->|"yes"| C["count = count + 1"]
    C --> D["Widen: l - 1, r + 1"]
    D --> B
    B -->|"no"| E["Next centre"]
    E --> A
```

Trace for `"aba"`:

| Centre | Type | Matches found | count after |
|---|---|---|---|
| 0 | odd | "a" | 1 |
| 0 | even | a vs b fails | 1 |
| 1 | odd | "b", then a = a gives "aba" | 3 |
| 1 | even | b vs a fails | 3 |
| 2 | odd | "a" | 4 |
| 2 | even | out of bounds | **4** |

```
s:  a  b  a
       ^        "b"   (centre 1)
    ^     ^     "aba" (same centre, one step wider)
```

## Complexity

- **Time:** O(n²). 2n - 1 centres, up to n/2 expansions each.
- **Space:** O(1).

Brute force checks every substring: O(n³). A 2-D DP table is O(n²) time but O(n²) space.

## Common mistakes

- Forgetting even-length centres (`"bb"` in `"abba"`).
- Counting only once per centre instead of once per successful expansion.
- Counting **distinct** palindromes: the problem counts positions, so `"a"` twice is 2.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [palindromic-substrings](https://leetcode.com/problems/palindromic-substrings/)
