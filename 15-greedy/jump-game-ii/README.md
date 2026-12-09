# Jump Game II

**NeetCode 150** · Greedy · Medium · LeetCode #45

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Same row of squares as Jump Game: each number is the longest forward jump allowed from that square.
This time the last square is **guaranteed** to be reachable. Return the **fewest** jumps needed to
get there from the first square.

```python
def jump(self, nums: List[int]) -> int
```

**Example:** `nums = [1, 4, 1, 1, 1, 1]` → `2`: jump 1 to index 1, then jump 4 to index 5.

## Key idea

Think of it as BFS by levels without a queue. The **window** `[l, r]` holds every index reachable
with exactly `jumps` jumps. Everything reachable with one more jump is the next window, from `r + 1`
up to the farthest `i + nums[i]` over the current window. Count windows until the window covers the
last index. A DP that tries every jump from every square is O(n²); the window scan touches each
index once.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start:** `jumps = 0`, window `l = r = 0`.
2. **Loop while the window doesn't contain the last index:** `while r < len(nums) - 1`.
3. **Farthest reach:** `farthest = max(i + nums[i])` for `i` in `l..r`.
4. **Next window:** `l, r = r + 1, farthest`, and `jumps += 1`.

## Visual

```mermaid
flowchart TD
    A["jumps = 0, window l = r = 0"] --> B{"r reaches last index?"}
    B -->|"yes"| C["return jumps"]
    B -->|"no"| D["farthest = max of i + nums at i for i in l to r"]
    D --> E["l = r + 1, r = farthest"]
    E --> F["jumps = jumps + 1"]
    F --> B
```

Trace for `nums = [2, 1, 3, 1, 1, 2]` (last index 5):

| Step | Window l..r | Reaches from window | farthest | New window | jumps |
|---|---|---|---|---|---|
| 1 | 0..0 | 0 + 2 = 2 | 2 | 1..2 | 1 |
| 2 | 1..2 | 1 + 1 = 2, 2 + 3 = 5 | 5 | 3..5 | 2 |
| 3 | 3..5 | r = 5 is the last index, stop | | | **2** |

```
index:   0 | 1   2 | 3   4   5
nums:    2 | 1   3 | 1   1   2
level:   0 |   1   |     2
```

Path: `0 → 2 → 5`.

## Complexity

- **Time:** O(n). Each index is inside exactly one window.
- **Space:** O(1).

The DP version (`min jumps to reach i` from every earlier index) is O(n²).

## Common mistakes

- Looping `while r < len(nums)` instead of `len(nums) - 1`: that counts one jump too many.
- Jumping greedily to the square with the biggest number: the right choice is the square whose
  **reach** `i + nums[i]` is biggest.
- Forgetting that a one-element list needs 0 jumps.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [jump-game-ii](https://leetcode.com/problems/jump-game-ii/)
