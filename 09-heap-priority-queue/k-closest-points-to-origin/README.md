# K Closest Points to Origin

**NeetCode 150** · Heap / Priority Queue · Medium · LeetCode #973

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of points `[x, y]` on a plane and a number `k`. Return the `k` points that are
nearest to `(0, 0)` by straight-line distance, in any order. The answer is guaranteed to be unique.

```python
def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]
```

**Example:** `points = [[2, 2], [-1, 3], [0, -1], [4, 0]]`, `k = 2` → `[[0, -1], [2, 2]]`.
Squared distances are 8, 10, 1 and 16, so the two smallest are 1 and 8.

## Key idea

This is "top k smallest". Keep a heap of the best k candidates, but make it a **max-heap** by
distance: then the worst of the kept points is on top, and when a new point pushes the count to
k + 1, popping the top removes the farthest one. That's O(n log k), better than sorting all n points
(O(n log n)) when k is small. Use `x*x + y*y` without the square root; it ranks points the same way.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Squared distance:** `dist = x*x + y*y`.
2. **Push, negated:** `heappush(heap, (-dist, x, y))`, so the largest distance is the heap's top.
3. **Drop the farthest:** if the heap now has k + 1 entries, `heappop` once.
4. **Return the rest:** the k remaining entries, converted back to `[x, y]`.

## Visual

Per point:

```mermaid
flowchart TD
    A["Next point x, y"] --> B["dist = x*x + y*y"]
    B --> C["Push -dist, x, y"]
    C --> D{"Heap size more than k?"}
    D -->|"yes"| E["Pop top: the farthest kept point"]
    D -->|"no"| F["Keep all"]
    E --> G{"More points?"}
    F --> G
    G -->|"yes"| A
    G -->|"no"| H["Return the k points in the heap"]
```

Trace for `k = 2`:

| Point | dist | Heap after push (as distances) | Popped | Heap kept |
|---|---|---|---|---|
| [2, 2] | 8 | {8} | — | {8} |
| [-1, 3] | 10 | {10, 8} | — | {10, 8} |
| [0, -1] | 1 | {10, 8, 1} | 10 → [-1, 3] | {8, 1} |
| [4, 0] | 16 | {16, 8, 1} | 16 → [4, 0] | {8, 1} |

Result: `[[2, 2], [0, -1]]` (any order is accepted).

## Complexity

- **Time:** O(n log k). Each point costs one push and at most one pop on a heap of size k + 1.
- **Space:** O(k) for the heap.

Alternatives: sort by distance and slice (O(n log n)); `heapify` all points and pop k times
(O(n + k log n)); quickselect (O(n) on average).

## Common mistakes

- Using a min-heap of size k and popping the top: that throws away the **closest** point.
- Taking `sqrt` (slower, and floats can tie oddly); squared distances are enough.
- Returning the heap tuples (with the negated distance) instead of converting back to `[x, y]`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [k-closest-points-to-origin](https://leetcode.com/problems/k-closest-points-to-origin/)
