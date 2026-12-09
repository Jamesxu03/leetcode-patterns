# Heap / Priority Queue

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it

- "k largest", "k smallest", "k closest", "k-th largest": keep a heap of size k.
- You repeatedly need the current biggest or smallest item while items keep being added or removed
  (smashing stones, scheduling the busiest task).
- Merging several already-sorted lists (news feeds, k sorted lists): heap of one "head" per list.
- A running median or other "middle" statistic over a stream: two heaps, one per half.

## Core idea

A heap is a tree stored in a list that always keeps its smallest item at index 0. Push and pop are
O(log n), peeking at the top is O(1), and `heapify` builds one from a list in O(n). Python's `heapq`
is a **min-heap** only; for a max-heap push negated values (or tuples starting with a negated key).
The main trick for top-k problems is to keep the heap at size k and pick the heap type so that the
item you'd throw away is on top: a min-heap for the k largest, a max-heap for the k smallest.

## How it runs

The "keep the best k" loop that most of these problems reduce to:

```mermaid
flowchart TD
    A["Empty heap, ordered so the worst kept item is on top"] --> B["Take next item"]
    B --> C["Push it onto the heap"]
    C --> D{"Heap size more than k?"}
    D -->|"yes"| E["Pop the top: the worst of the k + 1"]
    D -->|"no"| F{"More items?"}
    E --> F
    F -->|"yes"| B
    F -->|"no"| G["Heap holds the best k, top is the k-th best"]
```

## Code template

```python
import heapq


def k_largest(nums, k):
    # Step 1: a min-heap, so the smallest of the kept values is on top
    heap = []
    for x in nums:
        # Step 2: push every value
        heapq.heappush(heap, x)
        # Step 3: keep only k values by dropping the smallest
        if len(heap) > k:
            heapq.heappop(heap)
    # Step 4: heap holds the k largest; heap[0] is the k-th largest
    return heap


# Max-heap trick: store -x, and negate again when reading.
max_heap = [-x for x in [4, 9, 1]]
heapq.heapify(max_heap)
biggest = -max_heap[0]          # 9
```

## Example walkthrough

[Kth Largest Element In An Array](kth-largest-element-in-an-array/README.md) with
`nums = [7, 2, 9, 4, 9, 1]` and `k = 3`:

| x | Heap kept (sorted for reading) | Top |
|---|---|---|
| 7 | [7] | 7 |
| 2 | [2, 7] | 2 |
| 9 | [2, 7, 9] | 2 |
| 4 | [4, 7, 9] (2 popped) | 4 |
| 9 | [7, 9, 9] (4 popped) | 7 |
| 1 | [7, 9, 9] (1 popped right away) | **7** |

The same loop with a max-heap of distances solves [K Closest Points to Origin](k-closest-points-to-origin/README.md),
and keeping it alive between calls solves [Kth Largest Element In a Stream](kth-largest-element-in-a-stream/README.md).

## Common mistakes

- Choosing the wrong heap type for top-k (a max-heap of size k for the k **largest** throws away
  the best item).
- Forgetting to negate when pushing back into a "max-heap", or when reading its top.
- Assuming the heap list is sorted: only `heap[0]` is guaranteed; the rest is in heap order.
- Pushing tuples whose later items can't be compared when the first items tie (e.g. two custom
  objects); add a counter or an id as a tie-breaker.

## Watch it

- VisuAlgo, binary heap (insert, extract max, heapify): <https://visualgo.net/en/heap>

## Problems in this category

| Problem | Difficulty | Key trick |
|---|---|---|
| [Kth Largest Element In a Stream](kth-largest-element-in-a-stream/README.md) | Easy | Min-heap of size k; its top is the answer after each add |
| [Last Stone Weight](last-stone-weight/README.md) | Easy | Max-heap via negation; pop two, push the difference |
| [K Closest Points to Origin](k-closest-points-to-origin/README.md) | Medium | Max-heap of size k on squared distance |
| [Kth Largest Element In An Array](kth-largest-element-in-an-array/README.md) | Medium | Min-heap of size k (or quickselect for O(n) average) |
| [Task Scheduler](task-scheduler/README.md) | Medium | Max-heap of counts plus a cooldown queue; jump over idle time |
| [Design Twitter](design-twitter/README.md) | Medium | Merge each followee's sorted tweet list with a heap, stop at 10 |
| [Find Median From Data Stream](find-median-from-data-stream/README.md) | Hard | Max-heap for the lower half, min-heap for the upper half, sizes within 1 |
