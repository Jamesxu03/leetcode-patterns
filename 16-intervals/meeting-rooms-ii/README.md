# Meeting Rooms II

**NeetCode 150** · Intervals · Medium · LeetCode #253

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get meetings as `[start, end]` times. Each meeting needs a room for its whole duration, and a
room can be reused as soon as the previous meeting in it ends (a meeting ending at 4 frees the room
for one starting at 4). What is the smallest number of rooms that fits every meeting? (Premium on
LeetCode; this follows NeetCode's version with `[start, end]` lists.)

```python
def minMeetingRooms(self, intervals: List[List[int]]) -> int
```

**Example:** `[[1,4],[2,6],[5,8],[7,9]]` → `2`. Never more than two meetings run at once.

## Key idea

The number of rooms needed is the **peak number of meetings happening at the same moment**. Which
meeting ends doesn't matter, only **how many** have ended, so sort the start times and end times as
two separate lists. Sweep through the starts; before each start, release one room for every end
time at or before it. Checking every time point against every meeting is O(n · range); a min-heap of
end times also works in O(n log n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sort separately:** `starts` and `ends`, each ascending.
2. **Free finished rooms:** for the next start `s`, move the `ends` pointer forward past every end
   `<= s`, decreasing `rooms` each time.
3. **Take a room:** `rooms += 1`, and `peak = max(peak, rooms)`.

## Visual

The sweep:

```mermaid
flowchart TD
    A["Sort starts and ends separately"] --> B["Next start s"]
    B --> C{"Next end at most s?"}
    C -->|"yes"| D["rooms - 1, move end pointer"]
    D --> C
    C -->|"no"| E["rooms + 1"]
    E --> F["peak = max(peak, rooms)"]
    F --> B
```

The example on a number line. The `running` row counts meetings in progress from each time `t`
up to `t + 1` (a meeting ending at `t` is already gone), and its peak is the answer:

```
              0  1  2  3  4  5  6  7  8  9
[1, 4]           [========]
[2, 6]              [===========]
[5, 8]                       [========]
[7, 9]                             [=====]
running:         1  2  2  1  2  1  2  1  0
```

Trace with `starts = [1, 2, 5, 7]` and `ends = [4, 6, 8, 9]`:

| Start s | Ends freed (at most s) | rooms after freeing | rooms after taking one | peak |
|---|---|---|---|---|
| 1 | none | 0 | 1 | 1 |
| 2 | none | 1 | 2 | 2 |
| 5 | 4 | 1 | 2 | 2 |
| 7 | 6 | 1 | 2 | **2** |

## Complexity

- **Time:** O(n log n). Two sorts, then one linear sweep.
- **Space:** O(n). The two sorted lists.

Brute force: for every meeting, count how many others are running at its start, O(n²).

## Common mistakes

- Using `<` instead of `<=` when freeing rooms, so a meeting ending at 4 blocks one starting at 4.
- Sorting the meetings by start and only comparing neighbours (that answers Meeting Rooms I, not this).
- Returning the final `rooms` instead of the **peak**.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [meeting-rooms-ii](https://leetcode.com/problems/meeting-rooms-ii/)
