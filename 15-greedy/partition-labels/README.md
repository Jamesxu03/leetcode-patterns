# Partition Labels

**NeetCode 150** · Greedy · Medium · LeetCode #763

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Cut a lowercase string into as many consecutive pieces as possible so that every letter lives in
**only one** piece (all copies of `a` in the same piece, all copies of `b` in the same piece, and so
on). Return the lengths of the pieces, left to right.

```python
def partitionLabels(self, s: str) -> List[int]
```

**Example:** `s = "xxyzzy"` → `[2, 4]`: `"xx"` and `"yzzy"`. The `y`s force `z` into the same piece.

## Key idea

A piece that contains a letter must stretch at least to that letter's **last** occurrence. So
precompute the last index of every letter, then walk the string keeping `end` = the furthest last
index of any letter seen in the current piece. When the position reaches `end`, nothing inside the
piece appears later, so cut there; cutting as early as possible gives the most pieces. Checking
every possible cut by scanning the rest of the string is O(n²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Last positions:** `last = {ch: i for i, ch in enumerate(s)}` (later indices overwrite earlier).
2. **Grow and stretch:** for each `i`, `size += 1` and `end = max(end, last[ch])`.
3. **Cut:** when `i == end`, append `size` and reset it to 0.

## Visual

```mermaid
flowchart TD
    A["record last index of every letter"] --> B["take char at i"]
    B --> C["size = size + 1"]
    C --> D["end = max of end and last index of char"]
    D --> E{"i == end?"}
    E -->|"yes"| F["cut: save size, size = 0"]
    E -->|"no"| G["piece continues"]
    F --> H{"more chars?"}
    G --> H
    H -->|"yes"| B
    H -->|"no"| I["return the sizes"]
```

Trace for `s = "abacdcd"` (last: a→2, b→1, c→5, d→6):

| Step | i | ch | last[ch] | end | size | Cut? |
|---|---|---|---|---|---|---|
| 1 | 0 | a | 2 | 2 | 1 | no |
| 2 | 1 | b | 1 | 2 | 2 | no |
| 3 | 2 | a | 2 | 2 | 3 | **yes** → [3] |
| 4 | 3 | c | 5 | 5 | 1 | no |
| 5 | 4 | d | 6 | 6 | 2 | no |
| 6 | 5 | c | 5 | 6 | 3 | no |
| 7 | 6 | d | 6 | 6 | 4 | **yes** → [3, 4] |

```
index:  0 1 2 | 3 4 5 6
s:      a b a | c d c d
        └─3─┘   └──4──┘
```

## Complexity

- **Time:** O(n). Two passes over the string.
- **Space:** O(1). At most 26 entries in `last`.

The brute force re-scans the rest of the string at each candidate cut: O(n²).

## Common mistakes

- Storing the **first** index of each letter instead of the last.
- Setting `end = last[ch]` instead of `max(end, last[ch])`, which can shrink the piece.
- Returning the cut positions instead of the piece lengths.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [partition-labels](https://leetcode.com/problems/partition-labels/)
