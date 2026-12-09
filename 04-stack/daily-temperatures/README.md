# Daily Temperatures

**NeetCode 150** · Stack · Medium · LeetCode #739

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have one temperature reading per day. For each day, report how many days you'd have to wait
until a strictly warmer day comes along. If no warmer day ever comes, report 0 for that day.

```python
def dailyTemperatures(self, temperatures: List[int]) -> List[int]
```

**Example:** `temperatures = [70, 68, 72, 71, 75]` → `[2, 1, 2, 1, 0]`. Day 0 (70°) waits until
day 2 (72°), so 2 days; the last day never sees anything warmer, so 0.

## Key idea

Keep the days that are **still waiting** for a warmer day on a stack. Those days always have
temperatures that go down from bottom to top (a *monotonic decreasing stack*): if a warmer day
were above a cooler one, it would already have answered it. When a new day arrives, it pops and
answers every cooler day on top. The obvious approach scans forward from every day, which is O(n²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Defaults and stack:** `res = [0] * n` and an empty `stack` of day indices.
2. **Answer cooler days:** for day `i` with temperature `t`, while the day `j` on top of the stack
   is cooler than `t`, pop it and set `res[j] = i - j`.
3. **Wait:** push `i`; it now waits for its own warmer day.

Days still on the stack at the end never found a warmer day, and keep their default 0.

## Visual

```mermaid
flowchart TD
    A["res all 0, empty stack"] --> B["Next day i with temperature t"]
    B --> C{"Stack not empty and top day is cooler than t?"}
    C -->|"yes"| D["Pop day j, res at j = i - j"]
    D --> C
    C -->|"no"| E["Push i"]
    E --> F{"More days?"}
    F -->|"yes"| B
    F -->|"no"| G["Return res"]
```

Trace for `[70, 68, 72, 71, 75]`. The stack shows `index(temp)`, bottom → top:

| i | t | Popped (and answer) | Stack after | `res` after |
|---|---|---|---|---|
| 0 | 70 | none | `0(70)` | `[0, 0, 0, 0, 0]` |
| 1 | 68 | none (70 is not cooler) | `0(70) 1(68)` | `[0, 0, 0, 0, 0]` |
| 2 | 72 | 1 → `res[1] = 1`, 0 → `res[0] = 2` | `2(72)` | `[2, 1, 0, 0, 0]` |
| 3 | 71 | none | `2(72) 3(71)` | `[2, 1, 0, 0, 0]` |
| 4 | 75 | 3 → `res[3] = 1`, 2 → `res[2] = 2` | `4(75)` | `[2, 1, 2, 1, 0]` |

Just before day 2 arrives, the waiting days form a "staircase" going down; 72 knocks it over:

```
temps:  70   68   72
                   #
         #         #
         #    #    #       stack (waiting): [0(70), 1(68)]
         #    #    #       72 is warmer than both -> pop 1, pop 0
index:   0    1    2
```

## Complexity

- **Time:** O(n). Each index is pushed once and popped at most once, so the inner `while` runs
  at most n times in total.
- **Space:** O(n). The stack can hold every index when temperatures only fall.

The brute force (for each day, scan forward for the first warmer day) is O(n²) time.

## Common mistakes

- Storing temperatures on the stack instead of **indices**: you need the index to compute `i - j`.
- Using `<=` in the pop condition: an equal temperature is not "warmer".
- Thinking the nested `while` makes it O(n²): count pushes and pops instead.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [daily-temperatures](https://leetcode.com/problems/daily-temperatures/)
