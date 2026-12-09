# Valid Parenthesis String

**NeetCode 150** · Greedy · Medium · LeetCode #678

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A string contains only `(`, `)` and `*`. Each `*` is a wildcard you may turn into `(`, `)` or
nothing. Decide whether some choice of wildcards makes the brackets balanced: every `)` closes an
earlier `(`, and no `(` is left open at the end.

```python
def checkValidString(self, s: str) -> bool
```

**Example:** `s = "(*()"` → `True`. As `(` the wildcard gives `"((()"` and as nothing it gives
`"(()"`, both unbalanced, but as `)` it gives `"()()"`, which works.

## Key idea

Normally you'd track one number: how many `(` are still open. With wildcards that number becomes a
**range** `[lo, hi]` of possible open counts. `(` raises both ends, `)` lowers both, and `*` lowers
`lo` (treat as `)`) while raising `hi` (treat as `(`). If `hi` drops below 0, even the most generous
choices can't cover a `)`, so fail. `lo` is clamped at 0 because a negative open count is never a
real option. At the end, valid if 0 is in the range (`lo == 0`). Trying all 3^k wildcard choices is
exponential.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Range:** `lo = hi = 0`.
2. **Update both ends:** `(` → `lo+1, hi+1`; `)` → `lo-1, hi-1`; `*` → `lo-1, hi+1`.
3. **Too many `)`:** if `hi < 0`, return False.
4. **Clamp:** if `lo < 0`, set `lo = 0`.
5. **Answer:** `lo == 0`.

## Visual

```mermaid
flowchart TD
    A["lo = 0, hi = 0"] --> B["take next char"]
    B --> C{"which char?"}
    C -->|"open"| D["lo + 1, hi + 1"]
    C -->|"close"| E["lo - 1, hi - 1"]
    C -->|"star"| F["lo - 1, hi + 1"]
    D --> G{"hi less than 0?"}
    E --> G
    F --> G
    G -->|"yes"| H["return False"]
    G -->|"no"| I["lo = max of lo and 0"]
    I --> K{"more chars?"}
    K -->|"yes"| B
    K -->|"no"| J["return lo == 0"]
```

Trace for `s = "(*))"`:

| Step | ch | lo, hi after update | hi < 0? | lo after clamp | Possible open counts |
|---|---|---|---|---|---|
| 1 | `(` | 1, 1 | no | 1 | {1} |
| 2 | `*` | 0, 2 | no | 0 | {0, 1, 2} |
| 3 | `)` | −1, 1 | no | 0 | {0, 1} |
| 4 | `)` | −1, 0 | no | 0 | {0} |
| 5 | end | | | `lo == 0` → **True** | |

The winning choice: `*` acts as `(`, giving `"(())"`.

## Complexity

- **Time:** O(n). One pass.
- **Space:** O(1). Two counters.

Trying all three meanings for each of k wildcards is O(3^k · n). A two-stack method or an O(n²) DP
also work but are more code.

## Common mistakes

- Not clamping `lo` at 0: a long run of `*` would make `lo` negative and hide real problems.
- Checking `lo < 0` for failure instead of `hi < 0`.
- Returning `hi == 0` at the end: `hi` only says what's possible at the top of the range.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [valid-parenthesis-string](https://leetcode.com/problems/valid-parenthesis-string/)
