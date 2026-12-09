# Sliding Window Maximum

**NeetCode 150** · Sliding Window · Hard · LeetCode #239

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A window of fixed width `k` starts over the first `k` numbers of `nums` and moves right one step
at a time until it reaches the end. For every position of the window, report the largest number
inside it. Return those maxima in order (there are `n - k + 1` of them).

```python
def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]
```

**Example:** `nums = [4, 2, 12, 3, 8, 1]`, `k = 3` → `[12, 12, 12, 8]`.

## Key idea

Rescanning each window is O(n·k). Instead keep a **monotonic deque** of indices whose values
**decrease** from front to back. When a new number arrives, every smaller number at the back can
never be a maximum again (the new one is bigger *and* stays in the window longer), so pop them.
The front of the deque is then always the maximum of the current window; pop it from the front
once its index slides out.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Pop smaller values from the back:** while `nums[q[-1]] < nums[r]`, `q.pop()`.
2. **Add the new index:** `q.append(r)`.
3. **Drop the expired front:** if `q[0] <= r - k`, `q.popleft()`.
4. **Record the max:** once `r >= k - 1`, append `nums[q[0]]` to the output.

## Visual

```mermaid
flowchart TD
    A["q = empty deque of indices, out = empty"] --> B["Next index r"]
    B --> C{"Back of q has a smaller value than nums at r?"}
    C -->|"yes"| D["Pop it from the back"]
    D --> C
    C -->|"no"| E["Append r to the back"]
    E --> F{"Front index outside the window?"}
    F -->|"yes"| G["Pop it from the front"]
    F -->|"no"| H{"Window full, r at least k - 1?"}
    G --> H
    H -->|"yes"| I["Append nums at front to out"]
    H -->|"no"| B
    I --> B
```

Trace for `nums = [4, 2, 12, 3, 8, 1]`, `k = 3` (deque shown as index:value):

| r | nums[r] | popped from back | expired front | deque after | window | out |
|---|---|---|---|---|---|---|
| 0 | 4 | | | `[0:4]` | not full | |
| 1 | 2 | | | `[0:4, 1:2]` | not full | |
| 2 | 12 | 1:2, 0:4 | | `[2:12]` | 4 2 12 | `[12]` |
| 3 | 3 | | | `[2:12, 3:3]` | 2 12 3 | `[12, 12]` |
| 4 | 8 | 3:3 | | `[2:12, 4:8]` | 12 3 8 | `[12, 12, 12]` |
| 5 | 1 | | 2:12 (2 ≤ 5 − 3) | `[4:8, 5:1]` | 3 8 1 | `[12, 12, 12, 8]` |

```
nums:   4   2   12   3   8   1
index:  0   1    2   3   4   5
                    [3   8   1]     window at r = 5
deque (front → back):  8, 1         values decrease, front is the max
```

## Complexity

- **Time:** O(n). Every index is pushed once and popped at most once.
- **Space:** O(k). The deque never holds more than k indices (plus the output list).

Brute force rescans each window: O(n·k). A max-heap with lazy deletion is O(n log n).

## Common mistakes

- Storing **values** instead of indices in the deque: then you can't tell when the front expired.
- Popping with `<=` vs `<`: both give correct maxima, but be consistent; with `<` equal values stay.
- Starting to output before the first window is full (`r >= k - 1`).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [sliding-window-maximum](https://leetcode.com/problems/sliding-window-maximum/)
