# Reorder List

**NeetCode 150** · Linked List · Medium · LeetCode #143

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Rearrange a singly linked list in place so it goes: first node, last node, second node, second-to-last
node, third node, and so on, alternating from the front and the back until they meet in the middle.
You must re-link the nodes themselves (no changing values), and the function returns nothing.

```python
def reorderList(self, head: Optional[ListNode]) -> None
```

**Example:** `10 → 20 → 30 → 40 → 50` becomes `10 → 50 → 20 → 40 → 30`.

## Key idea

The trouble is that a singly linked list can't walk backwards. So make the back half walk
forwards: **split** the list in the middle, **reverse** the second half, and now "next from the
back" is simply "next in the reversed half". Then **weave** the two halves together. Each part is a
basic linked-list move. Copying the nodes into an array to get random access works but uses O(n) space.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Find the middle:** `slow = head`, `fast = head.next`; move slow by 1 and fast by 2. When fast
   stops, `slow` is the last node of the first half (the first half gets the extra node if odd).
2. **Cut and reverse:** `second = slow.next`, set `slow.next = None`, then reverse `second`
   (see [Reverse Linked List](../reverse-linked-list/README.md)).
3. **Weave:** take one node from the front half, then one from the reversed half, repeating until
   the reversed half runs out.

## Visual

```mermaid
flowchart TD
    A["Find middle with slow and fast"] --> B["second = slow.next, cut: slow.next = None"]
    B --> C["Reverse the second half"]
    C --> D["first = head, second = reversed head"]
    D --> E{"second not None?"}
    E -->|"yes"| F["Save t1 = first.next, t2 = second.next"]
    F --> G["first.next = second, second.next = t1"]
    G --> H["first = t1, second = t2"]
    H --> E
    E -->|"no"| I["Done: list reordered in place"]
```

Trace of the weave for `10 → 20 → 30 → 40 → 50`, after splitting into `10 → 20 → 30` and the
reversed back half `50 → 40`:

| Step | first | second | Links made | List from head so far |
|---|---|---|---|---|
| 1 | 10 | 50 | `10 → 50`, `50 → 20` | `10 → 50 → 20 → 30` |
| 2 | 20 | 40 | `20 → 40`, `40 → 30` | `10 → 50 → 20 → 40 → 30` |
| end | 30 | None | | done |

The list through the three phases:

```
start:          10 -> 20 -> 30 -> 40 -> 50 -> None
                            slow                      (fast ran off the end)

split:          10 -> 20 -> 30 -> None                first half
                40 -> 50 -> None                      second half

reverse 2nd:    50 -> 40 -> None

weave:          10 -> 50 -> 20 -> 40 -> 30
                 A     B     A     B     A           A = first half, B = reversed back half

result:         10 -> 50 -> 20 -> 40 -> 30 -> None
```

## Complexity

- **Time:** O(n). Finding the middle, reversing and weaving are each one pass.
- **Space:** O(1). Only pointers; the nodes are re-linked in place.

The array approach (store all nodes, then link `a[0], a[n-1], a[1], a[n-2], ...`) is O(n) time and
O(n) space.

## Common mistakes

- Forgetting `slow.next = None`: the first half still points into the second half and creates a cycle.
- Starting `fast` at `head` instead of `head.next` and then splitting at the wrong node for even lengths.
- Losing nodes during the weave by overwriting `first.next` before saving it in `t1`.
- Returning a new head: the function must modify the list in place and return `None`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [reorder-list](https://leetcode.com/problems/reorder-list/)
