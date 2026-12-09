# Meeting Rooms

**NeetCode 150** · Intervals · Easy · LeetCode #252

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of meetings as `[start, end]` times. Could one person attend every single meeting?
That is only possible if no two meetings overlap. A meeting ending at 3 and another starting at 3
is fine. (Premium on LeetCode; this follows NeetCode's version with `[start, end]` lists.)

```python
def canAttendMeetings(self, intervals: List[List[int]]) -> bool
```

**Example:** `[[9,10],[1,3],[4,6]]` → `True`. `[[1,5],[4,8]]` → `False` (both run from 4 to 5).

## Key idea

After **sorting by start time**, if any two meetings overlap then some **neighbouring** pair
overlaps too, because a meeting that clashes with a later one also clashes with everything in
between that starts before it ends. So one pass comparing each meeting with the previous one is
enough. Comparing every pair is O(n²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sort** meetings by start time.
2. **Check neighbours:** if any meeting starts before the previous one ends, return `False`;
   otherwise return `True`.

## Visual

```mermaid
flowchart TD
    A["Sort meetings by start"] --> B["Take the next meeting i"]
    B --> C{"start of i less than end of i - 1?"}
    C -->|"yes"| D["Return False"]
    C -->|"no"| E{"More meetings?"}
    E -->|"yes"| B
    E -->|"no"| F["Return True"]
```

The first example, sorted, on a number line (gaps between every bar):

```
              0  1  2  3  4  5  6  7  8  9 10
[1, 3]           [=====]
[4, 6]                    [=====]
[9, 10]                                  [==]
```

The second example, where the bars overlap between 4 and 5:

```
              0  1  2  3  4  5  6  7  8
[1, 5]           [===========]
[4, 8]                    [===========]
```

Trace for `[[9,10],[1,3],[4,6]]` after sorting to `[[1,3],[4,6],[9,10]]`:

| i | Meeting | Previous end | Starts before previous end? | Result so far |
|---|---|---|---|---|
| 1 | [4, 6] | 3 | 4 before 3? no | ok |
| 2 | [9, 10] | 6 | 9 before 6? no | ok |
| end | | | | **True** |

## Complexity

- **Time:** O(n log n). Sorting dominates.
- **Space:** O(n) for the sorted copy (O(1) extra if sorting in place).

Brute force checks every pair: O(n²).

## Common mistakes

- Using `<=` so back-to-back meetings (`[1,3]`, `[3,6]`) count as a clash.
- Forgetting to sort first.
- Not handling an empty list (no meetings means `True`).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [meeting-rooms](https://leetcode.com/problems/meeting-rooms/)
