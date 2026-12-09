# Merge Two Sorted Lists

**NeetCode 150** · Linked List · Easy · LeetCode #21

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have two singly linked lists, each already sorted from small to large (either may be empty).
Combine them into one sorted linked list by re-linking the existing nodes, and return its first node.

```python
def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]
```

**Example:** `1 → 4 → 6` and `2 → 3 → 7` → `1 → 2 → 3 → 4 → 6 → 7`.

## Key idea

The smallest remaining node overall is always one of the **two current heads**, so compare them,
take the smaller, and repeat. A **dummy node** in front of the result means "attach to the tail"
works the same for the very first node as for every other one. Collecting all values, sorting and
rebuilding is O((m + n) log(m + n)) and ignores that the inputs are sorted.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Dummy node:** `dummy = ListNode()`, `tail = dummy`.
2. **Attach the smaller head:** while both lists have nodes, link the smaller head after `tail`,
   advance that list, and advance `tail`.
3. **Attach the leftover:** one list is empty; link the other (possibly empty) one after `tail`.
   Return `dummy.next`.

## Visual

```mermaid
flowchart TD
    A["dummy node, tail = dummy"] --> B{"Both lists non-empty?"}
    B -->|"yes"| C{"list1 head at most list2 head?"}
    C -->|"yes"| D["tail.next = list1, advance list1"]
    C -->|"no"| E["tail.next = list2, advance list2"]
    D --> F["tail = tail.next"]
    E --> F
    F --> B
    B -->|"no"| G["tail.next = whichever list is left"]
    G --> H["Return dummy.next"]
```

Trace for `1 → 4 → 6` and `2 → 3 → 7`:

| Step | list1 head | list2 head | Take | Result so far |
|---|---|---|---|---|
| 1 | 1 | 2 | 1 (list1) | `1` |
| 2 | 4 | 2 | 2 (list2) | `1 → 2` |
| 3 | 4 | 3 | 3 (list2) | `1 → 2 → 3` |
| 4 | 4 | 7 | 4 (list1) | `1 → 2 → 3 → 4` |
| 5 | 6 | 7 | 6 (list1) | `1 → 2 → 3 → 4 → 6` |
| 6 | None | 7 | attach rest of list2 | `1 → 2 → 3 → 4 → 6 → 7` |

The pointers after step 3 (D = dummy):

```
            tail
             |
   D -> 1 -> 2 -> 3          result being built (dummy.next is the answer)
        ^         ^
        |         '-- 3 came from list2
        '-- 1 came from list1

   list1:  4 -> 6 -> None     (next candidate: 4)
   list2:  7 -> None          (next candidate: 7)
```

## Complexity

- **Time:** O(m + n). Every node is attached exactly once.
- **Space:** O(1). Only the dummy node and a few pointers; existing nodes are reused.

The brute force (dump values, sort, rebuild) is O((m + n) log(m + n)) time and O(m + n) space.

## Common mistakes

- Forgetting to advance `tail` after attaching, so every node overwrites the same `next`.
- Looping until *both* lists are empty and then dereferencing `None`.
- Returning `dummy` instead of `dummy.next`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [merge-two-sorted-lists](https://leetcode.com/problems/merge-two-sorted-lists/)
