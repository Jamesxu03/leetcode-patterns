# Remove Nth Node From End of List

**NeetCode 150** · Linked List · Medium · LeetCode #19

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a singly linked list and a number `n` (between 1 and the list's length), delete the node that
is `n` places from the end (`n = 1` is the last node) and return the head of the resulting list.
Try to do it in a single pass.

```python
def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]
```

**Example:** `5 → 6 → 7 → 8 → 9`, `n = 2` → `5 → 6 → 7 → 9` (8 is second from the end).

## Key idea

To delete a node you need the node **just before it**. Put two pointers `n` nodes apart; when the
front one runs off the end, the back one is exactly `n` nodes behind the end, i.e. right before the
target. A **dummy node** before `head` makes deleting the head itself work like any other deletion.
The two-pass way (count the length, then walk to position `length - n`) is also O(n), but needs
two traversals.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Dummy node:** `dummy.next = head`; `left = dummy`, `right = head`.
2. **Open the gap:** move `right` forward `n` times.
3. **Slide together:** move both one node at a time until `right` is `None`.
4. **Unlink:** `left.next = left.next.next`; return `dummy.next`.

## Visual

```mermaid
flowchart TD
    A["dummy before head, left = dummy, right = head"] --> B["Move right forward n times"]
    B --> C{"right is None?"}
    C -->|"no"| D["left = left.next, right = right.next"]
    D --> C
    C -->|"yes"| E["left.next = left.next.next"]
    E --> F["Return dummy.next"]
```

Trace for `5 → 6 → 7 → 8 → 9`, `n = 2` (D = dummy):

| Step | Action | left | right |
|---|---|---|---|
| 1 | start | D | 5 |
| 2 | gap move 1 | D | 6 |
| 2 | gap move 2 | D | 7 |
| 3 | slide | 5 | 8 |
| 3 | slide | 6 | 9 |
| 3 | slide | 7 | None → stop |
| 4 | `7.next = 9` | | |

Before and after the unlink:

```
after sliding:
   D -> 5 -> 6 -> 7 -> 8 -> 9 -> None
                  ^                ^
                left             right (fell off)

   left stays n + 1 = 3 links behind right, so it stops just before 8

unlink (left.next = left.next.next):
   D -> 5 -> 6 -> 7 ------> 9 -> None
                       8  (no longer reachable)
```

## Complexity

- **Time:** O(n). `right` walks the list once; `left` walks part of it alongside.
- **Space:** O(1).

The two-pass version (find the length first) is also O(n) time and O(1) space, but reads the list twice.
Copying the nodes into an array is O(n) space.

## Common mistakes

- Starting `left` at `head` instead of a dummy: removing the head (`n` = length) then fails.
- Off-by-one in the gap: `left` must end **before** the target, not on it.
- Returning `head` instead of `dummy.next`: wrong when the head was the node removed.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [remove-nth-node-from-end-of-list](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
