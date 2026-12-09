# Last Stone Weight

**NeetCode 150** · Heap / Priority Queue · Easy · LeetCode #1046

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have a pile of stones with positive integer weights. Each round, pick the two heaviest and
smash them together: if they weigh the same both disappear, otherwise only a stone with the
difference of their weights survives. Keep going until at most one stone is left; return its weight,
or 0 if none remain.

```python
def lastStoneWeight(self, stones: List[int]) -> int
```

**Example:** `[6, 3, 9, 2]` → `2`. Smash 9 and 6 → a 3 is left; smash 3 and 3 → nothing; only 2 remains.

## Key idea

Every round asks for "the two largest right now", and the pile changes after every round. A
**max-heap** answers that in O(log n) per pop and push. Re-sorting the list every round would cost
O(n log n) per round, O(n² log n) overall. Python only has a min-heap, so store `-weight`.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Max-heap:** negate every weight and `heapify`.
2. **Take the two heaviest:** pop twice (and negate back).
3. **Push the leftover:** if `first != second`, push `-(first - second)`.
4. **Answer:** when at most one stone is left, return it (negated back), or 0 for an empty heap.

## Visual

The loop:

```mermaid
flowchart TD
    A["Negate weights, heapify"] --> B{"At least 2 stones?"}
    B -->|"yes"| C["Pop heaviest: first, pop next: second"]
    C --> D{"first = second?"}
    D -->|"yes"| B
    D -->|"no"| E["Push first - second back"]
    E --> B
    B -->|"no"| F["Return last stone, or 0"]
```

Trace for `[6, 3, 9, 2]` (heap shown as real weights, heaviest first):

| Round | Stones before | first | second | Pushed back | Stones after |
|---|---|---|---|---|---|
| 1 | 9, 6, 3, 2 | 9 | 6 | 3 | 3, 3, 2 |
| 2 | 3, 3, 2 | 3 | 3 | — | 2 |
| end | 2 | — | — | — | return **2** |

## Complexity

- **Time:** O(n log n). Each round removes at least one stone, so at most n − 1 rounds of O(log n) work.
- **Space:** O(n) for the heap.

The brute force (sort the list every round) is O(n² log n).

## Common mistakes

- Forgetting to negate when pushing the leftover back, so it lands at the wrong end of the heap.
- Returning `heap[0]` without negating it.
- Crashing on an empty heap at the end (`[4, 4]`): return 0 in that case.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [last-stone-weight](https://leetcode.com/problems/last-stone-weight/)
