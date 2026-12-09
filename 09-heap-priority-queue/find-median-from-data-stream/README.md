# Find Median From Data Stream

**NeetCode 150** · Heap / Priority Queue · Hard · LeetCode #295

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Numbers arrive one by one. Build a `MedianFinder` class: `addNum` stores a number and `findMedian`
returns the median of everything stored so far. With an odd count the median is the middle value
once sorted; with an even count it's the average of the two middle values.

```python
class MedianFinder:
    def __init__(self)
    def addNum(self, num: int) -> None
    def findMedian(self) -> float
```

**Example:** add 5 → median `5.0`; add 15 → `10.0`; add 1 → `5.0`; add 3 → `4.0`
(sorted: 1, 3, 5, 15, middle two are 3 and 5).

## Key idea

The median only depends on the one or two values in the **middle**. Split the numbers into a
lower half and an upper half: a **max-heap** for the lower half gives its largest value, and a
**min-heap** for the upper half gives its smallest. Those two tops are exactly the middle values.
Keeping a sorted list instead needs an O(n) insert each time; the heaps make every insert O(log n)
and every median O(1).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Two heaps:** `small` (lower half, stored negated so it acts as a max-heap) and `large` (upper half).
2. **Add through small:** push `num` into `small`, then move `small`'s largest into `large`. This
   keeps every value in `small` ≤ every value in `large`, wherever `num` belongs.
3. **Rebalance:** if `large` is now bigger than `small`, move `large`'s smallest back. So
   `len(small)` is `len(large)` or `len(large) + 1`.
4. **Median:** if `small` is bigger, its top is the median; otherwise average the two tops.

## Visual

What `addNum` does:

```mermaid
flowchart TD
    A["addNum x"] --> B["Push x into small, the max-heap"]
    B --> C["Move top of small into large, the min-heap"]
    C --> D{"large bigger than small?"}
    D -->|"yes"| E["Move top of large back into small"]
    D -->|"no"| F["Sizes are fine"]
    E --> G["Median: top of small, or average of both tops"]
    F --> G
```

Trace for adding 5, 15, 1, 3 (heaps shown as plain values, sorted for reading):

| add | small after push | moved to large | moved back | small | large | median |
|---|---|---|---|---|---|---|
| 5 | [5] | 5 | 5 | [5] | [] | 5.0 |
| 15 | [5, 15] | 15 | — | [5] | [15] | (5 + 15) / 2 = 10.0 |
| 1 | [1, 5] | 5 | 5 | [1, 5] | [15] | 5.0 |
| 3 | [1, 3, 5] | 5 | — | [1, 3] | [5, 15] | (3 + 5) / 2 = 4.0 |

```
after all four:   small (max-heap)  |  large (min-heap)
                       1   3        |   5   15
                           ^ top    |   ^ top
                    median = (3 + 5) / 2 = 4.0
```

## Complexity

- **Time:** O(log n) per `addNum` (a constant number of heap pushes and pops), O(1) per `findMedian`.
- **Space:** O(n) for the two heaps.

The brute force (keep a list, sort on every `findMedian`) is O(n log n) per query; a sorted list
with `bisect.insort` is O(n) per insert.

## Common mistakes

- Forgetting to negate when moving values in or out of `small` (Python only has a min-heap).
- Pushing straight into one heap based on a comparison, then forgetting to rebalance sizes.
- Integer division for the even case: use `/ 2.0` (or `/ 2` in Python 3), not `// 2`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [find-median-from-data-stream](https://leetcode.com/problems/find-median-from-data-stream/)
