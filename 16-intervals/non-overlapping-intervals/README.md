# Non Overlapping Intervals

**NeetCode 150** · Intervals · Medium · LeetCode #435

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a list of `[start, end]` intervals, remove as **few** as possible so that the ones left don't
overlap. Here, intervals that only touch (`[1,2]` and `[2,3]`) are fine together. Return how many
you have to remove.

```python
def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int
```

**Example:** `[[1,5],[2,3],[4,6],[6,8]]` → `1`. Removing `[1,5]` leaves `[2,3]`, `[4,6]`, `[6,8]`.

## Key idea

Sort by start and walk through, remembering the end of the last interval kept. When the next one
overlaps it, one of the two has to go, and the best choice is to **drop the one that ends later**:
the one that ends earlier blocks less of the future, so it can never lead to more removals. This
greedy choice is why one pass is enough. Trying every subset to keep is O(2^n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sort by start**; `prev_end` = end of the first interval, `removed = 0`.
2. **No overlap** (`start >= prev_end`): keep it, `prev_end = end`.
3. **Overlap:** `removed += 1`, and keep the earlier end: `prev_end = min(prev_end, end)`.

## Visual

The greedy decision for each interval:

```mermaid
flowchart TD
    A["Sort by start, prev end = first end"] --> B["Next interval: start, end"]
    B --> C{"start at least prev end?"}
    C -->|"yes, no overlap"| D["Keep it: prev end = end"]
    C -->|"no, overlap"| E["removed + 1"]
    E --> F["prev end = min(prev end, end)"]
    D --> B
    F --> B
```

The example on a number line (the long `[1, 5]` is the one to drop):

```
              0  1  2  3  4  5  6  7  8
[1, 5]           [===========]            removed
[2, 3]              [==]                  kept
[4, 6]                    [=====]         kept
[6, 8]                          [=====]   kept (touching 6 is fine)
```

Trace:

| Interval (sorted) | `prev_end` before | Overlap? | Action | `prev_end` after | `removed` |
|---|---|---|---|---|---|
| [1, 5] | | first | keep for now | 5 | 0 |
| [2, 3] | 5 | 2 before 5 → yes | drop the later end (5) | 3 | 1 |
| [4, 6] | 3 | 4 at least 3 → no | keep | 6 | 1 |
| [6, 8] | 6 | 6 at least 6 → no | keep | 8 | **1** |

## Complexity

- **Time:** O(n log n). Sorting dominates.
- **Space:** O(n). The sorted copy (O(1) extra if you sort in place).

Brute force over every subset of intervals to keep is O(2^n · n).

## Common mistakes

- Always dropping the **current** interval on overlap, even when the previous one ends later.
- Treating touching intervals as overlapping (use `>=`, not `>`).
- Returning the number kept instead of the number removed.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [non-overlapping-intervals](https://leetcode.com/problems/non-overlapping-intervals/)
