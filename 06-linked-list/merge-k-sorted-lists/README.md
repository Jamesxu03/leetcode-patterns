# Merge K Sorted Lists

**NeetCode 150** · Linked List · Hard · LeetCode #23

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You're given an array of `k` linked lists, each sorted ascending (some may be empty, and the array
itself may be empty). Combine all of them into a single sorted linked list and return its head.

```python
def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]
```

**Example:** `[1 → 5 → 9, 2 → 6, 3 → 4 → 10, 7]` → `1 → 2 → 3 → 4 → 5 → 6 → 7 → 9 → 10`.

## Key idea

We already know how to merge **two** sorted lists in linear time
([Merge Two Sorted Lists](../merge-two-sorted-lists/README.md)). Merging them one at a time into a
growing result re-walks the big result k times: O(N·k). Instead, merge in **pairs, like a
tournament**: k lists → k/2 → k/4 → ... → 1. There are about log k rounds and each round touches
every node once, so the total is O(N log k). (A min-heap of the k current heads gives the same bound.)

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Empty input:** if `lists` is empty, return `None`.
2. **Merge in pairs:** while more than one list remains, merge `lists[0]` with `lists[1]`,
   `lists[2]` with `lists[3]`, and so on (an odd one out is merged with `None`, i.e. kept as is).
   The results become the next round's `lists`.
3. **One left:** return `lists[0]`.

## Visual

The merge rounds form a tree (the leaves are the input lists):

```mermaid
flowchart TD
    L1["1, 5, 9"] --> M1["merge: 1, 2, 5, 6, 9"]
    L2["2, 6"] --> M1
    L3["3, 4, 10"] --> M2["merge: 3, 4, 7, 10"]
    L4["7"] --> M2
    M1 --> R["merge: 1, 2, 3, 4, 5, 6, 7, 9, 10"]
    M2 --> R
```

Trace of the rounds:

| Round | Lists before | Pairs merged | Lists after |
|---|---|---|---|
| 1 | `[1,5,9]`, `[2,6]`, `[3,4,10]`, `[7]` | (0, 1), (2, 3) | `[1,2,5,6,9]`, `[3,4,7,10]` |
| 2 | `[1,2,5,6,9]`, `[3,4,7,10]` | (0, 1) | `[1,2,3,4,5,6,7,9,10]` |
| end | one list | | return it |

Inside one pairwise merge (round 2), pointers re-link existing nodes, nothing is copied:

```
a:   1 -> 2 -> 5 -> 6 -> 9
b:   3 -> 4 -> 7 -> 10

D -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 9 -> 10       (D = dummy, result is D.next)
     a    a    b    b    a    a    b    a    b         (which list each node came from)
```

## Complexity

- **Time:** O(N log k), where N is the total number of nodes: about log₂ k rounds, each O(N).
- **Space:** O(k) for the list of merged heads each round; nodes are re-linked, not copied.

Brute force: put all N values in an array, sort, rebuild: O(N log N) time, O(N) space. Merging the
lists one after another into a single result: O(N·k) time.

## Common mistakes

- Merging sequentially (`result = merge(result, lists[i])`) and calling it optimal: it's O(N·k).
- Forgetting the odd list out in a round (`i + 1` out of range).
- Not handling `lists = []` or lists that contain `None`.
- With a heap in Python: pushing `(val, node)` crashes on equal values, because `ListNode` can't be
  compared. Push `(val, index, node)` instead.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [merge-k-sorted-lists](https://leetcode.com/problems/merge-k-sorted-lists/)
