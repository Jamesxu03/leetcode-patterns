# Find The Duplicate Number

**NeetCode 150** · Linked List · Medium · LeetCode #287

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

An array has `n + 1` slots, and every value is a whole number from 1 to `n`. So at least one value
must repeat; in fact exactly one value repeats (possibly many times). Return that value without
changing the array and using only O(1) extra memory.

```python
def findDuplicate(self, nums: List[int]) -> int
```

**Example:** `nums = [1, 2, 3, 5, 4, 2]` → `2` (it sits at index 1 and index 5).

## Key idea

Treat each index as a node and `nums[i]` as its `next` pointer. Values are 1..n, so index 0 has
nobody pointing at it and is a safe start, and every pointer stays inside the array. The duplicate
value is pointed at by **two different indices**, which is exactly what creates the entrance of a
cycle. So this becomes "find where a linked list's cycle starts", solved by Floyd's tortoise and
hare in O(1) space. Sorting needs to modify the array, and a set needs O(n) space.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Meet inside the cycle:** `slow = nums[slow]`, `fast = nums[nums[fast]]` until they are equal.
2. **Find the entrance:** start `slow2` at 0. Move `slow` and `slow2` one link at a time. (Floyd's
   proof: the distance from the start to the entrance equals the distance from the meeting point
   forward to the entrance, measured in whole laps.)
3. **They meet at the duplicate:** the node where they meet is the cycle entrance; return it.

## Visual

```mermaid
flowchart TD
    A["slow = 0, fast = 0"] --> B["slow = nums at slow, fast = nums at nums at fast"]
    B --> C{"slow equals fast?"}
    C -->|"no"| B
    C -->|"yes"| D["slow2 = 0"]
    D --> E["slow = nums at slow, slow2 = nums at slow2"]
    E --> F{"slow equals slow2?"}
    F -->|"no"| E
    F -->|"yes"| G["Return slow: the duplicate"]
```

Trace for `nums = [1, 2, 3, 5, 4, 2]`:

| Phase | Step | slow | fast / slow2 | Equal? |
|---|---|---|---|---|
| 1 | start | 0 | fast = 0 | |
| 1 | 1 | nums[0] = 1 | fast = nums[nums[0]] = nums[1] = 2 | no |
| 1 | 2 | nums[1] = 2 | fast = nums[nums[2]] = nums[3] = 5 | no |
| 1 | 3 | nums[2] = 3 | fast = nums[nums[5]] = nums[2] = 3 | **yes** (meet at 3) |
| 2 | start | 3 | slow2 = 0 | |
| 2 | 1 | nums[3] = 5 | slow2 = nums[0] = 1 | no |
| 2 | 2 | nums[5] = 2 | slow2 = nums[1] = 2 | **yes** → return 2 |

The array drawn as a linked list (each arrow is `i → nums[i]`):

```
index:  0   1   2   3   4   5
nums:  [1,  2,  3,  5,  4,  2]

   0 --> 1 --> 2 --> 3 --> 5
               ^           |
               '-----------'      both 1 and 5 point at 2, so 2 is the cycle entrance

   phase 1 meets at 3 (inside the cycle); phase 2 walks 0 -> 1 -> 2 and 3 -> 5 -> 2

   4 --> 4   (a separate self-loop, never reached from index 0)
```

## Complexity

- **Time:** O(n). Each phase takes at most a few passes around the list.
- **Space:** O(1). Three integer pointers.

Alternatives: a hash set is O(n) time but O(n) space; sorting is O(n log n) and modifies the array;
comparing every pair is O(n²).

## Common mistakes

- Returning the phase-1 meeting point: it is *somewhere* in the cycle, not necessarily its entrance
  (in the example above they meet at 3, but the answer is 2).
- Using a `while slow != fast` loop with both starting at 0: it never runs. Move first, then compare.
- Starting the second walker at the meeting point or at `nums[0]` instead of at 0.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [find-the-duplicate-number](https://leetcode.com/problems/find-the-duplicate-number/)
