# Insert Interval

**NeetCode 150** · Intervals · Medium · LeetCode #57

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of `[start, end]` intervals that is sorted by start and has no overlaps, plus one
new interval. Add the new interval to the list, merging anything it overlaps, so the result is
still sorted and overlap-free. Intervals that only touch at an end point (`[1, 3]` and `[3, 5]`)
count as overlapping.

```python
def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]
```

**Example:** `intervals = [[1,2],[4,6],[8,9],[11,13]]`, `newInterval = [5,10]` →
`[[1,2],[4,10],[11,13]]`. The new interval swallows `[4,6]` and `[8,9]`.

## Key idea

Because the list is sorted and non-overlapping, it falls into **three runs** relative to the new
interval: those that end before it starts, those that overlap it, and those that start after it
ends. Walk once: copy the first run, fold the middle run into one interval (min of starts, max of
ends), then copy the rest. Appending and re-sorting would cost O(n log n) for no reason.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Copy what ends before:** while `intervals[i].end < new.start`, append it unchanged.
2. **Merge the overlaps:** while `intervals[i].start <= new.end`, grow the new interval to
   `[min(starts), max(ends)]`. Then append the merged interval.
3. **Copy the rest:** everything left starts after the merged interval ends.

## Visual

The three phases of the pass:

```mermaid
flowchart TD
    A["i = 0, start and end = new interval"] --> B{"Interval i ends before start?"}
    B -->|"yes"| C["Copy it, i + 1"]
    C --> B
    B -->|"no"| D{"Interval i starts at or before end?"}
    D -->|"yes"| E["start = min, end = max, i + 1"]
    E --> D
    D -->|"no"| F["Append merged start, end"]
    F --> G["Copy all remaining intervals"]
```

The example on a number line:

```
              0  1  2  3  4  5  6  7  8  9 10 11 12 13
intervals:       [==]     [=====]     [==]     [=====]
new:                         [==============]
result:          [==]     [=================]  [=====]
```

Trace:

| i | Interval | Phase | `[start, end]` after | `result` after |
|---|---|---|---|---|
| 0 | [1, 2] | ends at 2, before 5 → copy | [5, 10] | [[1,2]] |
| 1 | [4, 6] | starts at 4, at most 10 → merge | [4, 10] | [[1,2]] |
| 2 | [8, 9] | starts at 8, at most 10 → merge | [4, 10] | [[1,2]] |
| 3 | [11, 13] | starts after 10 → append merged, copy rest | [4, 10] | [[1,2],[4,10],[11,13]] |

## Complexity

- **Time:** O(n). Each interval is looked at once.
- **Space:** O(n). The output list.

Brute force: append the new interval, sort, then run Merge Intervals: O(n log n).

## Common mistakes

- Using `<` instead of `<=` in the merge check, so touching intervals like `[1,3]` and `[3,5]` stay separate.
- Forgetting to append the merged interval when the overlap run is empty (new interval goes in a gap).
- Forgetting the empty-list case.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [insert-interval](https://leetcode.com/problems/insert-interval/)
