# Kth Largest Element In a Stream

**NeetCode 150** · Heap / Priority Queue · Easy · LeetCode #703

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Numbers arrive one at a time. Build a `KthLargest` class that is created with `k` and some starting
numbers, and whose `add(val)` stores one more number and returns the k-th largest of everything seen
so far (counting duplicates separately). There are always at least k numbers when `add` returns.

```python
class KthLargest:
    def __init__(self, k: int, nums: List[int])
    def add(self, val: int) -> int
```

**Example:** `k = 2`, start with `[5, 1, 8]`. Then `add(3)` → `5`, `add(9)` → `8`, `add(6)` → `8`,
`add(10)` → `9`.

## Key idea

Only the k largest values can ever matter: anything smaller than them will never be the k-th largest
again, because numbers are only added. Keep those k values in a **min-heap**; its top is the smallest
of the k largest, which is the answer. Sorting the whole list on every `add` would be O(n log n) per
call; the heap makes it O(log k).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Heapify the start:** copy `nums` and `heapq.heapify` it.
2. **Trim to k:** pop the smallest while the heap holds more than k values.
3. **Add one:** push `val`; if the size is now k + 1, pop the smallest.
4. **Answer:** return `heap[0]`.

## Visual

What happens on each `add`:

```mermaid
flowchart TD
    A["add val"] --> B["Push val onto the min-heap"]
    B --> C{"Heap size more than k?"}
    C -->|"yes"| D["Pop the smallest value"]
    C -->|"no"| E["Keep everything"]
    D --> F["Return heap top: the k-th largest"]
    E --> F
```

Trace for `k = 2`, start `[5, 1, 8]`:

| Call | Heap after push (sorted for reading) | Popped | Heap kept | Returns |
|---|---|---|---|---|
| init | [1, 5, 8] | 1 | [5, 8] | — |
| add(3) | [3, 5, 8] | 3 | [5, 8] | 5 |
| add(9) | [5, 8, 9] | 5 | [8, 9] | 8 |
| add(6) | [6, 8, 9] | 6 | [8, 9] | 8 |
| add(10) | [8, 9, 10] | 8 | [9, 10] | 9 |

```
all values seen after add(10):  1 3 5 6 8 | 9 10
                                 ignored   | heap (k = 2), top = 9
```

## Complexity

- **Time:** O(n + (n − k) log n) to build (heapify, then trim), O(log k) per `add`.
- **Space:** O(k) for the heap after trimming.

The brute force (append and sort, then index) is O(n log n) per `add`.

## Common mistakes

- Using a max-heap: its top is the largest, not the k-th largest.
- Keeping every value and calling `heapq.nlargest(k, ...)` on each `add`: correct, but O(n) per call.
- Forgetting the trimming in `__init__` when `nums` has more than k values.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [kth-largest-element-in-a-stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/)
