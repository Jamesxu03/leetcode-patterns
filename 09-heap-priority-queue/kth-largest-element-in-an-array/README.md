# Kth Largest Element In An Array

**NeetCode 150** · Heap / Priority Queue · Medium · LeetCode #215

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given an unsorted list of integers and a number `k`, return the value that would be in position `k`
if the list were sorted from largest to smallest (position 1 is the maximum). Duplicates count as
separate positions. The challenge is to do it without fully sorting.

```python
def findKthLargest(self, nums: List[int], k: int) -> int
```

**Example:** `nums = [7, 2, 9, 4, 9, 1]`, `k = 3` → `7`. From largest down: 9, 9, **7**, 4, 2, 1.

## Key idea

We only care about the top k values. Keep them in a **min-heap** of size k: its top is the smallest
of the current top k, which is precisely the k-th largest so far. A new number either beats that top
(it gets in and the old top is popped) or it doesn't (pushed then popped right away). Sorting costs
O(n log n); the heap costs O(n log k), and quickselect can get O(n) on average.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Min-heap of the top k:** start with an empty list `heap`.
2. **Push every number:** `heappush(heap, x)`.
3. **Trim:** if `len(heap) > k`, pop the smallest.
4. **Answer:** `heap[0]`.

## Visual

Per number:

```mermaid
flowchart TD
    A["Next number x"] --> B["Push x onto the min-heap"]
    B --> C{"Heap size more than k?"}
    C -->|"yes"| D["Pop the smallest"]
    C -->|"no"| E["Keep it"]
    D --> F{"More numbers?"}
    E --> F
    F -->|"yes"| A
    F -->|"no"| G["Return heap top"]
```

Trace for `[7, 2, 9, 4, 9, 1]`, `k = 3` (heap shown sorted for reading):

| x | Heap after push | Popped | Heap kept | Top |
|---|---|---|---|---|
| 7 | [7] | — | [7] | 7 |
| 2 | [2, 7] | — | [2, 7] | 2 |
| 9 | [2, 7, 9] | — | [2, 7, 9] | 2 |
| 4 | [2, 4, 7, 9] | 2 | [4, 7, 9] | 4 |
| 9 | [4, 7, 9, 9] | 4 | [7, 9, 9] | 7 |
| 1 | [1, 7, 9, 9] | 1 | [7, 9, 9] | **7** |

## Complexity

- **Time:** O(n log k). Each number costs one push and at most one pop on a heap of size k + 1.
- **Space:** O(k).

Sorting is O(n log n). Quickselect (partition around a pivot like quicksort, but only recurse into
the side that holds position n − k) is O(n) on average but O(n²) in the worst case; the heap is the
safer choice in an interview unless asked for better.

## Common mistakes

- Using a max-heap of all n values and popping k times: works, but O(n + k log n) and more memory.
- Mixing up k-th largest with k-th smallest (index `n - k` vs `k - 1` in a sorted list).
- Removing duplicates first (e.g. with `set`): duplicates count as separate positions.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [kth-largest-element-in-an-array](https://leetcode.com/problems/kth-largest-element-in-an-array/)
