# Car Fleet

**NeetCode 150** · Stack · Medium · LeetCode #853

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Several cars drive along a single-lane road toward the same destination at mile `target`. Car `i`
starts at `position[i]` (all different) and drives at `speed[i]`. A car can never pass the car in
front of it: if it catches up, it slows down and the two travel together as one group (a "fleet").
Catching up exactly at the destination still counts as one fleet. How many fleets arrive?

```python
def carFleet(self, target: int, position: List[int], speed: List[int]) -> int
```

**Example:** `target = 12`, `position = [10, 8, 0, 5]`, `speed = [2, 4, 2, 1]` → `2`.
The cars at 10 and 8 both need 1 hour and arrive together. The car at 5 needs 7 hours; the car at
0 would need only 6, so it catches the car at 5 and they arrive together.

## Key idea

Only the car **directly ahead** matters, so process cars from the one closest to the target
backwards. Work in *arrival times* `(target - p) / s` rather than simulating movement. If a car's
solo arrival time is less than or equal to the fleet in front of it, it catches up and merges
(and from then on moves at the slower fleet's pace); otherwise it becomes a new, slower fleet.
Simulating the cars hour by hour is slow and fiddly.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sort, closest first:** `sorted(zip(position, speed), reverse=True)`.
2. **Solo arrival time:** `time = (target - p) / s`; push it onto the stack.
3. **Merge if it catches up:** if the new time is `<=` the time just below it on the stack, pop it:
   it joins that fleet and does not change the fleet's arrival time.
4. **Count fleets:** the stack height is the answer.

## Visual

```mermaid
flowchart TD
    A["Sort cars by position, closest to target first"] --> B["Next car: time = (target - p) / s"]
    B --> C["Push time"]
    C --> D{"Time at most the fleet ahead?"}
    D -->|"yes"| E["Pop it: car joins that fleet"]
    D -->|"no"| F["Keep it: new fleet"]
    E --> G{"More cars?"}
    F --> G
    G -->|"yes"| B
    G -->|"no"| H["Return stack size"]
```

Trace for `target = 12`, cars sorted as `(10, 2), (8, 4), (5, 1), (0, 2)`:

| Step | Car (p, s) | Solo time | Compare with top | Stack after |
|---|---|---|---|---|
| 1 | (10, 2) | 1 | nothing ahead | `[1]` |
| 2 | (8, 4) | 1 | 1 ≤ 1 → merge, pop | `[1]` |
| 3 | (5, 1) | 7 | 7 > 1 → new fleet | `[1, 7]` |
| 4 | (0, 2) | 6 | 6 ≤ 7 → merge, pop | `[1, 7]` |
| end | | | 2 fleets | |

The road at the start (C1 is the car closest to the target T), with each car's solo arrival time:

```
mile:  0    2    4    5    6    8   10   12
       C4             C3        C2   C1   T
time:  6h             7h        1h   1h
       C4 catches C3  -> fleet B (7h)
                                C2 catches C1 -> fleet A (1h)
```

## Complexity

- **Time:** O(n log n) for the sort; the stack pass is O(n).
- **Space:** O(n) for the sorted pairs and the stack.

A step-by-step simulation of every car's position over time is much slower and needs care with
fractional meeting points.

## Common mistakes

- Sorting by position ascending: you must start from the car **closest to the target**.
- Using `<` instead of `<=`: cars that meet exactly at the target are one fleet.
- Using integer division for the time: `(target - p) // s` loses fractions and merges cars wrongly.
- Comparing against the previous *car* instead of the previous *fleet*: a merged car must be popped
  so the slower leader's time stays on top.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [car-fleet](https://leetcode.com/problems/car-fleet/)
