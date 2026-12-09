# Rotting Oranges

**NeetCode 150** · Graphs · Medium · LeetCode #994

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Each grid cell is empty (`0`), a fresh orange (`1`) or a rotten orange (`2`). Every minute, each
rotten orange spoils the fresh oranges directly above, below, left and right of it. Return how
many minutes pass until no fresh orange is left, or `-1` if some fresh orange can never be reached.

```python
def orangesRotting(self, grid: List[List[int]]) -> int
```

**Example:**

```
minute 0     minute 1     minute 2
1 1 0        1 2 0        2 2 0
0 2 1   ->   0 2 2   ->   0 2 2
1 1 1        1 2 1        2 2 2
```

Answer: **2**.

## Key idea

The rot spreads exactly like a **multi-source BFS**: all rotten oranges are sources at time 0,
and each BFS layer is one minute. Process the queue one full layer at a time and count the
layers. Also count the fresh oranges up front: when it hits 0 we're done, and if BFS runs out
while some are still fresh, the answer is `-1`. Simulating minute by minute with a full grid
scan each time costs O((m · n)²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Initial scan:** queue every rotten orange, count the fresh ones.
2. **One layer per minute:** while the queue is non-empty and `fresh > 0`, pop exactly
   `len(queue)` cells, then add 1 to `minutes`.
3. **Spread:** for each popped cell, turn each fresh neighbour rotten, decrement `fresh`, and queue it.
4. **Result:** `minutes` if `fresh == 0`, else `-1`.

## Visual

```mermaid
flowchart TD
    A["Queue all rotten, count fresh"] --> B{"Queue non-empty and fresh above 0?"}
    B -->|"yes"| C["Pop every cell of the current layer"]
    C --> D["Rot fresh neighbours, fresh minus 1 each, queue them"]
    D --> E["minutes += 1"]
    E --> B
    B -->|"no"| F{"fresh == 0?"}
    F -->|"yes"| G["Return minutes"]
    F -->|"no"| H["Return -1"]
```

Trace:

| Minute ends | Layer popped | Newly rotten | `fresh` after | Queue after |
|---|---|---|---|---|
| start | | | 6 | (1,1) |
| 1 | (1,1) | (2,1), (0,1), (1,2) | 3 | (2,1), (0,1), (1,2) |
| 2 | (2,1), (0,1), (1,2) | (2,2), (2,0), (0,0) | 0 | (2,2), (2,0), (0,0) |
| stop | | `fresh == 0` → loop ends | | return **2** |

## Complexity

- **Time:** O(m · n). Each cell is queued at most once.
- **Space:** O(m · n) for the queue.

Brute force: each minute, scan the whole grid and rot the neighbours of rotten oranges; up to
m · n minutes × m · n per scan = O((m · n)²).

## Common mistakes

- Adding 1 to `minutes` after the last layer even though it rotted nothing (an off-by-one). The
  `fresh > 0` loop condition avoids it.
- Forgetting the "no fresh oranges at all" case: the answer is `0`, not `-1`.
- Rotting a neighbour without marking it immediately, so it's queued twice in the same minute.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [rotting-oranges](https://leetcode.com/problems/rotting-oranges/)
