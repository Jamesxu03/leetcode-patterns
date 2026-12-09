# Walls And Gates

**NeetCode 150** · Graphs · Medium · LeetCode #286

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A grid describes a building: `-1` is a wall, `0` is a gate, and `INF = 2147483647` is an empty
room. Moving up, down, left or right (never through walls), overwrite every empty room **in
place** with the number of steps to its nearest gate. Rooms that can't reach any gate stay `INF`.

```python
def wallsAndGates(self, rooms: List[List[int]]) -> None
```

(This one is premium on LeetCode. NeetCode's free version is called "Islands and Treasure": same
grid, same in-place fill, so `solution.py` also exposes the method as `islandsAndTreasure`.)

**Example** (`INF` written as `∞`):

```
before            after
∞  -1   0         2  -1   0
∞   ∞   ∞         1   2   1
0  -1   ∞         0  -1   2
```

## Key idea

Run **one BFS starting from all gates at once** (multi-source BFS). BFS spreads in rings, one
step per ring, so the first time it reaches a room is via the shortest route from whichever gate
is closest. That room's value then stops being `INF`, which doubles as the visited check. A BFS
from each room separately (or from each gate separately) repeats work: O((m · n)²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Queue every gate:** scan the grid and push each `0`.
2. **BFS:** pop a cell and look at its 4 neighbours.
3. **Fill unvisited rooms only:** if a neighbour is `INF`, set it to `rooms[r][c] + 1` and push
   it. Walls (`-1`), gates and already-filled rooms are left alone.

## Visual

```mermaid
flowchart TD
    A["Push every gate into the queue"] --> B{"Queue empty?"}
    B -->|"yes"| C["Done: rooms filled in place"]
    B -->|"no"| D["Pop cell r, c"]
    D --> E["Look at the 4 neighbours"]
    E --> F{"Neighbour inside grid and INF?"}
    F -->|"yes"| G["Set it to value at r, c plus 1 and push it"]
    F -->|"no"| H["Skip: wall, gate or already filled"]
    G --> B
    H --> B
```

Trace on the example (queue holds `(row, col)`):

| Ring | Popped | Rooms filled this pop | Queue after |
|---|---|---|---|
| start | | | (0,2), (2,0) |
| 0 → 1 | (0,2) | (1,2) = 1 | (2,0), (1,2) |
| 0 → 1 | (2,0) | (1,0) = 1 | (1,2), (1,0) |
| 1 → 2 | (1,2) | (2,2) = 2, (1,1) = 2 | (1,0), (2,2), (1,1) |
| 1 → 2 | (1,0) | (0,0) = 2 ((1,1) already filled) | (2,2), (1,1), (0,0) |
| 2 | (2,2), (1,1), (0,0) | nothing new | empty |

```
BFS rings from both gates:
2  #  G
1  2  1
G  #  2
```

## Complexity

- **Time:** O(m · n). Each cell enters the queue at most once.
- **Space:** O(m · n) for the queue in the worst case.

Brute force: a separate BFS from every empty room to find its nearest gate, O((m · n)²).

## Common mistakes

- Running a separate BFS from each gate and taking minimums: correct but O(gates · m · n).
- Checking `rooms[nr][nc] != -1` instead of `== INF`: already-filled rooms get overwritten with
  larger values.
- Returning the grid instead of modifying it in place (the method returns `None`).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [walls-and-gates](https://leetcode.com/problems/walls-and-gates/)
