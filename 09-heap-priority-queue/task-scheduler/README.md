# Task Scheduler

**NeetCode 150** · Heap / Priority Queue · Medium · LeetCode #621

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A CPU has a list of tasks, each labelled with a capital letter. Every time unit it either runs one
task or sits idle. After running a task with some label, it must wait at least `n` time units before
running another task with the **same** label. Tasks can be done in any order. Return the smallest
number of time units needed to finish them all, idle units included.

```python
def leastInterval(self, tasks: List[str], n: int) -> int
```

**Example:** `tasks = ["X", "X", "X", "Y", "Y", "Z"]`, `n = 2` → `7`, e.g. the order
`X Y Z X Y idle X`.

## Key idea

The task with the most copies left is the bottleneck, so it should always run as soon as it's
allowed. Simulate that: a **max-heap** of remaining counts tells us which task to run, and a
**queue** holds tasks that are cooling down, ordered by when they become available again. If
nothing is available, the CPU idles; instead of ticking one unit at a time we jump straight to the
next ready time. Trying all orders would be factorial; the greedy simulation is O(T).

(There is also a one-line formula: `max(len(tasks), (maxCount - 1) * (n + 1) + numberOfTasksWithMaxCount)`.)

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Count and heapify:** counts per label, negated into a max-heap; empty `cooldown` queue; `time = 0`.
2. **Idle jump:** each loop adds 1 to `time`; if the heap is empty, set `time` to the release time
   of the front of the queue.
3. **Run the busiest task:** pop the largest count, use one copy; if copies remain, append
   `(left, time + n)` to the queue.
4. **Release from cooldown:** if the front of the queue has release time `time`, push it back onto the heap.
5. **Answer:** when heap and queue are both empty, return `time`.

## Visual

One time unit of the simulation:

```mermaid
flowchart TD
    A["time = time + 1"] --> B{"Heap empty?"}
    B -->|"yes"| C["Idle: jump time to next ready time"]
    B -->|"no"| D["Pop busiest task, run one copy"]
    D --> E{"Copies left?"}
    E -->|"yes"| F["Queue it, release after time + n"]
    E -->|"no"| G["Task type finished"]
    C --> H{"Queue front ready now?"}
    F --> H
    G --> H
    H -->|"yes"| I["Push it back onto the heap"]
    H -->|"no"| J{"Heap or queue not empty?"}
    I --> J
    J -->|"yes"| A
    J -->|"no"| K["Return time"]
```

Trace for `X×3, Y×2, Z×1`, `n = 2` (counts shown positive):

| time | Runs | Heap after run | Cooldown queue (count, release after) | Released at end of unit |
|---|---|---|---|---|
| 1 | X | {Y:2, Z:1} | (X:2, 3) | — |
| 2 | Y | {Z:1} | (X:2, 3), (Y:1, 4) | — |
| 3 | Z | {} | (X:2, 3), (Y:1, 4) | X:2 → heap |
| 4 | X | {} | (Y:1, 4), (X:1, 6) | Y:1 → heap |
| 5 | Y | {} | (X:1, 6) | — |
| 6 | idle (jump) | {} | (X:1, 6) | X:1 → heap |
| 7 | X | {} | — | — → done, **7** |

```
time:  1  2  3  4  5  6     7
CPU:   X  Y  Z  X  Y  idle  X
```

## Complexity

- **Time:** O(T log 26) = O(T) for T tasks: each run is one heap operation on at most 26 labels, and
  idle stretches are skipped in one jump.
- **Space:** O(26) = O(1) for the heap, the queue and the counter.

Brute force (try every ordering) is factorial. The math formula above is O(T) as well.

## Common mistakes

- Setting the ready time to `time + n + 1` *and* checking `== time` after incrementing: off by one.
  With this loop, `time + n` is right because the check happens at the end of that later unit.
- Forgetting idle time when only one task type is left (`["A", "A", "A"]`, `n = 3` → 9, not 3).
- Ticking idle units one by one is fine but slow for big `n`; jumping is cleaner.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [task-scheduler](https://leetcode.com/problems/task-scheduler/)
