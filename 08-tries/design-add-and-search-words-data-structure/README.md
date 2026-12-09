# Design Add And Search Words Data Structure

**NeetCode 150** · Tries · Medium · LeetCode #211

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Build a `WordDictionary` that stores lowercase words and answers pattern queries. A pattern is a
word where some letters may be replaced by `.`, and a `.` matches any single letter. `search`
returns whether **some** stored word matches the whole pattern (same length, every position fits).

```python
class WordDictionary:
    def __init__(self) -> None
    def addWord(self, word: str) -> None
    def search(self, word: str) -> bool
```

**Example:** after adding `"pen"`, `"pin"`, `"pine"`, `"pit"`: `search("..t")` → `True` (pit),
`search("p.ne")` → `True` (pine), `search("pi")` → `False` (only a prefix), `search(".....")` → `False`.

## Key idea

Without dots this is exactly the Trie `search`. A `.` just means "I don't know which child to
follow", so try **all** of them: that turns the walk into a DFS that backtracks when a branch fails.
The trie keeps this cheap, because only letters that actually exist after the current prefix are
tried. Checking the pattern against every stored word instead costs O(n · L) per search.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Trie node:** `children` dict and `is_end` flag.
2. **Add a word:** ordinary trie insert, marking the end.
3. **End of pattern:** in `dfs(i, node)`, if `i == len(word)` return `node.is_end`.
4. **Dot:** try `dfs(i + 1, child)` for every child; return `True` on the first success.
5. **Letter:** if that child is missing return `False`, otherwise continue into it.

## Visual

Recursion tree for `search("..t")` on the trie holding pen, pin, pine, pit:

```mermaid
flowchart TD
    A["dfs 0 at root: dot, try every child"] -->|"p"| B["dfs 1 at p: dot, try e then i"]
    B -->|"e"| C["dfs 2 at e: need t, only n exists: False"]
    B -->|"i"| D["dfs 2 at i: need t, found"]
    D -->|"t"| E["dfs 3 at t: pattern done, is_end True: True"]
```

The trie itself:

```
root
 └─ p
    ├─ e
    │  └─ n*          * = is_end
    └─ i
       ├─ n*
       │  └─ e*
       └─ t*
```

Trace for `search("..t")`:

| Call | i | Pattern char | Node | Action | Returns |
|---|---|---|---|---|---|
| 1 | 0 | `.` | root | try child p | (waits) |
| 2 | 1 | `.` | p | try child e | (waits) |
| 3 | 2 | `t` | e | no child `t` | `False` |
| 4 | 1 | `.` | p | e failed, try child i | (waits) |
| 5 | 2 | `t` | i | child `t` exists, go in | (waits) |
| 6 | 3 | — | t | end of pattern, `is_end` | `True`, passed all the way up |

## Complexity

- **Time:** `addWord` is O(L). `search` is O(L) with no dots; with dots it can branch at each
  dot, up to O(26^d · L) for d dots, but never more than the number of trie nodes.
- **Space:** O(total letters stored) for the trie, O(L) recursion depth.

The brute force (store a list, compare the pattern with every word) is O(n · L) per search.

## Common mistakes

- Returning `True` at the end of the pattern without checking `is_end` (`"pi"` would match).
- Returning the result of the **first** child tried for a dot instead of continuing to the others.
- Forgetting that length matters: `"...."` must not match three-letter words.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [design-add-and-search-words-data-structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/)
