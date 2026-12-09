# Jump Game

**NeetCode 150** · Greedy · Medium · LeetCode #55

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You start on the first square of a row. Each square holds a number: the **longest** jump you may
make from it (any shorter jump, forwards, is fine too). Decide whether you can land on the last
square.

```python
def canJump(self, nums: List[int]) -> bool
```

**Example:** `nums = [3, 0, 0, 0, 1]` → `False`. From index 0 you can reach indices 1 to 3, but all
of them hold 0, so index 4 is out of reach.

## Key idea

Work **backwards** with a `goal`: an index already known to reach the end. At first that's the last
index itself. Any index `i` with `i + nums[i] >= goal` can jump to the goal, so it becomes the new
goal (it's closer to the start, which only makes things easier). If the goal slides back to 0, the
start works. Trying every jump with recursion or DP is O(n²) or worse; this is one pass.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Goal starts at the end:** `goal = len(nums) - 1`.
2. **Scan right to left:** `i` from `len(nums) - 2` down to 0.
3. **Move the goal:** if `i + nums[i] >= goal`, set `goal = i`.
4. **Answer:** `goal == 0`.

## Visual

```mermaid
flowchart TD
    A["goal = last index"] --> B["i = next index to the left"]
    B --> C{"i + nums at i reaches goal?"}
    C -->|"yes"| D["goal = i"]
    C -->|"no"| E["leave goal where it is"]
    D --> F{"more indices to the left?"}
    E --> F
    F -->|"yes"| B
    F -->|"no"| G{"goal == 0?"}
    G -->|"yes"| H["return True"]
    G -->|"no"| I["return False"]
```

Trace for `nums = [1, 2, 0, 1, 0]` (goal starts at 4):

| Step | i | nums[i] | i + nums[i] | goal before | goal after |
|---|---|---|---|---|---|
| 1 | 3 | 1 | 4 | 4 | **3** |
| 2 | 2 | 0 | 2 | 3 | 3 (can't reach) |
| 3 | 1 | 2 | 3 | 3 | **1** |
| 4 | 0 | 1 | 1 | 1 | **0** → True |

```
index:  0   1   2   3   4
nums:  [1,  2,  0,  1,  0]
path:   0 → 1 ───────→ 3 → 4 ✓
```

## Complexity

- **Time:** O(n). One backwards pass.
- **Space:** O(1).

A DP "can index i reach the end?" that checks every jump length is O(n²); plain recursion is exponential.

## Common mistakes

- Only trying the maximum jump from each square: sometimes a shorter jump is the one that works.
- Using `>` instead of `>=` when comparing with the goal (landing exactly on it counts).
- Forgetting that a single-element list is already at the end (`True`).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [jump-game](https://leetcode.com/problems/jump-game/)
