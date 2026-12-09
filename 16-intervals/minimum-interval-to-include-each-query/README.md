# Minimum Interval to Include Each Query

**NeetCode 150** · Intervals · Hard · LeetCode #1851

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get closed intervals `[left, right]` (the size of one is `right - left + 1`) and a list of query
numbers. For each query, find the **smallest** interval that contains it and report that size, or
`-1` if no interval contains it. Answers go back in the original query order.

```python
def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]
```

**Example:** intervals `[[1,3],[2,8],[5,6],[9,9]]`, queries `[2,5,7,9,10]` → `[3,2,7,1,-1]`.
Query 5 sits in `[2,8]` (size 7) and `[5,6]` (size 2), so the answer is 2.

## Key idea

Checking every interval for every query is O(n · q). Instead, **process queries in increasing
order** with the intervals sorted by left end. As the query moves right, more intervals have
started (push them into a **min-heap by size**) and some have ended. Ended intervals only matter
if they are on top of the heap, so pop them lazily. What's left on top is the smallest interval that
has started and not yet ended, which means it contains the query.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Queries in order:** loop over the sorted distinct queries.
2. **Push started intervals:** while the next interval's `left <= q`, push `(size, right)`.
3. **Drop ended intervals:** while the top's `right < q`, pop it. (Once ended, an interval never
   contains a later, larger query, so popping is safe.)
4. **Read the top:** its size is the answer for `q`, or `-1` if the heap is empty.
5. **Original order:** store answers in a dict and return them in the order the queries came.

## Visual

What happens for each query:

```mermaid
flowchart TD
    A["Sort intervals by left, sort queries"] --> B["Next query q"]
    B --> C["Push every interval with left at most q, keyed by size"]
    C --> D{"Top of heap ends before q?"}
    D -->|"yes"| E["Pop it"]
    E --> D
    D -->|"no"| F{"Heap empty?"}
    F -->|"yes"| G["Answer for q is -1"]
    F -->|"no"| H["Answer for q is the top size"]
    G --> B
    H --> B
```

The intervals on a number line (`|` is the single-point interval `[9, 9]`), with the queries
marked below:

```
              0  1  2  3  4  5  6  7  8  9 10
[1, 3]           [=====]
[2, 8]              [=================]
[5, 6]                       [==]
[9, 9]                                   |
queries:            ^        ^     ^     ^  ^
                    2        5     7     9  10
```

Trace (heap entries are `(size, right)`; smallest size on top):

| q | Pushed | Popped (ended before q) | Heap after | Answer |
|---|---|---|---|---|
| 2 | (3,3) (7,8) | none | (3,3) (7,8) | 3 |
| 5 | (2,6) | none | (2,6) (3,3) (7,8) | 2 |
| 7 | none | (2,6), (3,3) | (7,8) | 7 |
| 9 | (1,9) | none | (1,9) (7,8) | 1 |
| 10 | none | (1,9), (7,8) | empty | -1 |

Notice `(3,3)` stayed in the heap at q = 5 even though it had ended: it wasn't on top, so it didn't
matter until later.

## Complexity

- **Time:** O(n log n + q log q). Sorting both lists, and each interval is pushed and popped at most once.
- **Space:** O(n + q). The heap and the answers.

Brute force: for each query scan all intervals, O(n · q).

## Common mistakes

- Answering queries in sorted order but returning them in sorted order too: map them back.
- Forgetting the `+ 1` in the size of a closed interval.
- Popping intervals with `right <= q` instead of `right < q` (an interval ending exactly at q contains it).
- Duplicate queries: use a dict (or process each index) so every copy gets an answer.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [minimum-interval-to-include-each-query](https://leetcode.com/problems/minimum-interval-to-include-each-query/)
