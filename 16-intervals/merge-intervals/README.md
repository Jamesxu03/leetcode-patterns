# Merge Intervals

**NeetCode 150** · Intervals · Medium · LeetCode #56

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of `[start, end]` intervals in any order. Combine every group of overlapping
intervals (touching at an end point counts) into a single interval, and return the resulting
non-overlapping list.

```python
def merge(self, intervals: List[List[int]]) -> List[List[int]]
```

**Example:** `[[6,8],[1,4],[3,5],[10,12]]` → `[[1,5],[6,8],[10,12]]`.

## Key idea

**Sort by start.** After that, an interval can only overlap the most recent merged interval: if
it started before the last merged one ended, they join; otherwise there is a gap and every later
interval starts even further right. So one pass with "compare to the last one" finishes the job.
Comparing every pair is O(n²) and still needs repeated passes to chain merges.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sort by start** and put the first interval into `merged`.
2. **Overlap:** if `start <= merged[-1].end`, stretch it: `merged[-1].end = max(merged[-1].end, end)`.
3. **Gap:** otherwise append `[start, end]` as a new group.

## Visual

The loop after sorting:

```mermaid
flowchart TD
    A["Sort by start, merged = first interval"] --> B["Next interval: start, end"]
    B --> C{"start at most last merged end?"}
    C -->|"yes"| D["last end = max(last end, end)"]
    C -->|"no"| E["Append as a new group"]
    D --> B
    E --> B
```

The sorted example on a number line:

```
              0  1  2  3  4  5  6  7  8  9 10 11 12
[1, 4]           [========]
[3, 5]                 [=====]
[6, 8]                          [=====]
[10, 12]                                    [=====]
merged:          [===========]  [=====]     [=====]
```

Trace:

| Interval (sorted) | Last merged before | Overlap? | `merged` after |
|---|---|---|---|
| [1, 4] | none | first | [[1,4]] |
| [3, 5] | [1, 4] | 3 at most 4 → yes | [[1,5]] |
| [6, 8] | [1, 5] | 6 after 5 → no | [[1,5],[6,8]] |
| [10, 12] | [6, 8] | 10 after 8 → no | [[1,5],[6,8],[10,12]] |

## Complexity

- **Time:** O(n log n). Sorting dominates; the pass is O(n).
- **Space:** O(n). The sorted copy and the output.

Brute force: repeatedly merge any overlapping pair until none remain, O(n²) or worse.

## Common mistakes

- Forgetting to sort first (the input order is arbitrary).
- Setting the end to the new interval's end instead of the **max**: `[1,10]` then `[2,3]` would shrink to `[1,3]`.
- Using `<` so touching intervals like `[1,4]` and `[4,6]` don't merge.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [merge-intervals](https://leetcode.com/problems/merge-intervals/)
