# Hand of Straights

**NeetCode 150** · Greedy · Medium · LeetCode #846

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You hold some cards, each showing an integer (duplicates possible). Decide whether you can split
**all** of them into groups of exactly `groupSize` cards where each group is a run of consecutive
values, like `7, 8, 9`.

```python
def isNStraightHand(self, hand: List[int], groupSize: int) -> bool
```

**Example:** `hand = [1, 2, 4, 5]`, `groupSize = 2` → `True`: groups `[1, 2]` and `[4, 5]`.

## Key idea

Look at the **smallest card left**. Nothing smaller exists, so it can't sit in the middle or end of
a run: it **must start** a group. That forces the whole group `first, first+1, …, first+groupSize-1`.
Remove those cards and repeat. A min-heap of the distinct values gives the smallest one quickly, and
a count map says how many copies remain. Trying every way to form groups (backtracking) is
exponential; this greedy never has to undo a choice.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Even split:** if `len(hand) % groupSize != 0`, return False.
2. **Count and heap:** `count = Counter(hand)`; heapify the distinct values.
3. **Smallest starts a group:** `first = heap[0]`.
4. **Use one of each value** `first .. first + groupSize - 1`; if any count is 0, return False.
5. **Pop values that run out:** a value that hits 0 must be the heap's minimum, otherwise a smaller
   value still has cards that can never be grouped, so return False.

## Visual

```mermaid
flowchart TD
    A{"card count divisible by groupSize?"} -->|"no"| B["return False"]
    A -->|"yes"| C["count values, min-heap of distinct values"]
    C --> D{"heap empty?"}
    D -->|"yes"| E["return True"]
    D -->|"no"| F["first = smallest value in heap"]
    F --> G["for v from first to first + groupSize - 1"]
    G --> H{"count of v is 0?"}
    H -->|"yes"| B
    H -->|"no"| I["count of v minus 1, pop v if it hit 0"]
    I --> J{"group complete?"}
    J -->|"no"| G
    J -->|"yes"| D
```

Trace for `hand = [5, 3, 4, 6, 7, 5]`, `groupSize = 3`:

| Step | first | Group taken | counts after | heap after |
|---|---|---|---|---|
| 2 | | | `{3:1, 4:1, 5:2, 6:1, 7:1}` | `[3, 4, 5, 6, 7]` |
| 3–5 | 3 | `[3, 4, 5]` | `{5:1, 6:1, 7:1}` | `[5, 6, 7]` (3 and 4 popped) |
| 3–5 | 5 | `[5, 6, 7]` | `{}` | `[]` |
| end | | | | heap empty → **True** |

```
sorted:  3  4  5  5  6  7
         └─────┘  └─────┘
          group    group
```

## Complexity

- **Time:** O(n log n). Building the heap and each pop are log-time; each card is used once.
- **Space:** O(n) for the counts and heap.

Backtracking over all ways to form groups is exponential. (Sorting the distinct values instead of a
heap gives the same O(n log n).)

## Common mistakes

- Starting a group from an arbitrary card instead of the smallest: you can strand low cards.
- Forgetting the divisibility check, which is the cheapest way to reject.
- Popping from the heap without checking that the value that ran out is the minimum.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [hand-of-straights](https://leetcode.com/problems/hand-of-straights/)
