# Letter Combinations of a Phone Number

**NeetCode 150** · Backtracking · Medium · LeetCode #17

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

On an old phone keypad, each digit from 2 to 9 stands for a few letters (2 = abc, 3 = def, …,
7 = pqrs, 9 = wxyz). Given a string of such digits, list every text you could get by picking one
letter for each digit, in order. An empty digit string gives an empty list.

```python
def letterCombinations(self, digits: str) -> List[str]
```

**Example:** `digits = "26"` → `["am", "an", "ao", "bm", "bn", "bo", "cm", "cn", "co"]`.

## Key idea

The number of digits isn't fixed, so you can't write one nested loop per digit. Recursion
gives you "one loop level per digit" for free: level `i` loops over the letters of
`digits[i]` and hands the partial string to level `i + 1`. Every path from the root to depth n
is one answer.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Keypad map and empty input:** the digit → letters dictionary; return `[]` if `digits` is empty.
2. **Base case:** when `i == len(digits)`, the string `cur` is complete: record it.
3. **Branch on letters:** for each letter `ch` of `digits[i]`, call `dfs(i + 1, cur + ch)`.

Because `cur + ch` creates a new string, there's nothing to undo after the call.

## Visual

Full tree for `"26"`: level 1 picks a letter for 2, level 2 a letter for 6.

```mermaid
flowchart TD
    R["empty"] -->|"a"| A["a"]
    R -->|"b"| B["b"]
    R -->|"c"| C["c"]
    A --> A1["am"]
    A --> A2["an"]
    A --> A3["ao"]
    B --> B1["bm"]
    B --> B2["bn"]
    B --> B3["bo"]
    C --> C1["cm"]
    C --> C2["cn"]
    C --> C3["co"]
```

Trace of the first few calls:

| Step | Call | `cur` | Letters to try | Action |
|---|---|---|---|---|
| 1 | dfs(0, "") | `""` | a, b, c | try a |
| 2 | dfs(1, "a") | `"a"` | m, n, o | try m |
| 3 | dfs(2, "am") | `"am"` | | i == 2 → **record** |
| 4 | dfs(2, "an") | `"an"` | | **record** |
| 5 | dfs(2, "ao") | `"ao"` | | **record** |
| 6 | dfs(1, "b") | `"b"` | m, n, o | try m, n, o → 3 more |
| 7 | dfs(1, "c") | `"c"` | m, n, o | 3 more → 9 in total |

```
digit:     2       6
letters:  a b c   m n o     ->  3 * 3 = 9 strings
```

## Complexity

- **Time:** O(n · 4ⁿ). Up to 4 letters per digit gives up to 4ⁿ strings, each of length n.
- **Space:** O(n) recursion depth (output not counted).

This is already the brute force in a sense: the output itself has up to 4ⁿ strings, so no method
can be asymptotically faster. An iterative version (grow a list of prefixes digit by digit) has
the same cost.

## Common mistakes

- Returning `[""]` for empty input instead of `[]`.
- Forgetting that 7 and 9 have **four** letters.
- Mixing styles: if you use a shared list with `append`/`pop`, don't also pass `cur + ch`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [letter-combinations-of-a-phone-number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)
