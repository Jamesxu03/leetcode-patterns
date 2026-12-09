# Intervals

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- The input is a list of `[start, end]` pairs: meetings, bookings, ranges on a number line.
- The question is about **overlap**: merge them, count clashes, remove the fewest, find how many
  happen at once, or which range covers a point.
- A brute force would compare every pair of intervals (O(n²)).

## Core idea
**Sort first**, almost always by start. Once sorted, an interval can only interact with the most
recent one you kept, so a single left-to-right pass with "compare to the last one" replaces all
pairwise checks. Two intervals `[a, b]` and `[c, d]` with `a <= c` overlap exactly when `c <= b`
(or `c < b` if touching doesn't count: read the problem carefully). For "how many at once" problems,
sort the start and end times separately and sweep; for "best interval per query" problems, sweep the
queries in order with a heap.

## How it runs
The sort-then-sweep loop that Merge Intervals, Insert Interval and Non Overlapping Intervals share:

```mermaid
flowchart TD
    A["Sort intervals by start"] --> B["last = first interval"]
    B --> C["Next interval: start, end"]
    C --> D{"start at most last end?"}
    D -->|"yes, overlap"| E["Combine with last: merge, drop one, or count a clash"]
    D -->|"no, gap"| F["Close last, this one becomes last"]
    E --> C
    F --> C
```

```
sorted:   [=====]
             [======]        overlap: start is at most the last end
                        [==] gap: start is after the last end
          ----------------------------------> time
```

## Code template
```python
def sweep(intervals):
    # Step 1: sort by start
    intervals = sorted(intervals)
    result = [list(intervals[0])]
    for start, end in intervals[1:]:
        last = result[-1]
        if start <= last[1]:
            # Step 2: overlap with the last kept interval: combine (here: merge)
            last[1] = max(last[1], end)
        else:
            # Step 3: gap: start a new group
            result.append([start, end])
    return result
```

## Example walkthrough
[Merge Intervals](merge-intervals/README.md) is the template exactly. Its README draws the sorted
intervals as bars on a number line and traces how `[1,4]` and `[3,5]` join into `[1,5]` while
`[6,8]` and `[10,12]` start new groups. The other problems change only step 2: Non Overlapping
Intervals counts a removal and keeps the earlier end; Meeting Rooms returns `False` at the first
overlap.

## Common mistakes
- Forgetting to sort (unless the problem promises sorted input, like Insert Interval).
- Getting the touching case wrong: `[1,3]` and `[3,5]` overlap in Merge Intervals but are fine in
  Meeting Rooms and Non Overlapping Intervals.
- Setting the merged end to the new interval's end instead of the **max** of both ends.
- Mutating the input lists while merging; copy them first if the caller still needs them.

## Problems in this category
| Problem | Difficulty | Key trick |
|---|---|---|
| [Insert Interval](insert-interval/README.md) | Medium | Three runs: before, overlapping (merge), after |
| [Merge Intervals](merge-intervals/README.md) | Medium | Sort by start, extend the last merged interval |
| [Non Overlapping Intervals](non-overlapping-intervals/README.md) | Medium | On overlap, drop the one that ends later |
| [Meeting Rooms](meeting-rooms/README.md) | Easy | Sort, then any clash is between neighbours |
| [Meeting Rooms II](meeting-rooms-ii/README.md) | Medium | Sort starts and ends separately; peak of the sweep |
| [Minimum Interval to Include Each Query](minimum-interval-to-include-each-query/README.md) | Hard | Sorted queries plus a min-heap by size, lazy pops |
