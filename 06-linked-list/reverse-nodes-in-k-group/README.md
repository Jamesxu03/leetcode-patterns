# Reverse Nodes In K Group

**NeetCode 150** · Linked List · Hard · LeetCode #25

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Cut a linked list into consecutive blocks of `k` nodes, starting from the head, and reverse the order
of the nodes inside each full block. A final block with fewer than `k` nodes stays as it is. Re-link
the nodes (don't just swap values) and return the new head. Aim for O(1) extra memory.

```python
def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]
```

**Example:** `1 → 2 → 3 → 4 → 5 → 6 → 7`, `k = 3` → `3 → 2 → 1 → 6 → 5 → 4 → 7`
(the leftover `7` is a block of only one node, so it isn't reversed).

## Key idea

It's [Reverse Linked List](../reverse-linked-list/README.md) applied to one block at a time, plus
careful **reconnecting**. Keep `group_prev`, the node just before the current block (a dummy at the
start). Before touching a block, check it really has `k` nodes by walking to its k-th node. Reverse
the block with `prev` starting at `group_next` (the node after the block), so the block's old first
node automatically links to the rest of the list. Copying values into an array and writing them back
is simpler but uses O(n) space.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Find the k-th node:** walk `k` steps from `group_prev`. If you hit `None`, fewer than `k` nodes
   remain: return `dummy.next`. Otherwise remember `group_next = kth.next`.
2. **Reverse the block:** standard reversal, but with `prev = group_next` so the new last node
   (old first) points to the next block.
3. **Reconnect:** the old first node is `first = group_prev.next`. Set `group_prev.next = kth`
   (the new first node), then `group_prev = first` for the next block.

## Visual

```mermaid
flowchart TD
    A["dummy before head, group_prev = dummy"] --> B["Walk k steps from group_prev to find kth"]
    B --> C{"Reached None before k steps?"}
    C -->|"yes"| D["Return dummy.next"]
    C -->|"no"| E["group_next = kth.next"]
    E --> F["Reverse the block with prev starting at group_next"]
    F --> G["first = group_prev.next"]
    G --> H["group_prev.next = kth"]
    H --> I["group_prev = first"]
    I --> B
```

Trace for `1 → ... → 7`, `k = 3` (D = dummy):

| Block | group_prev | kth | group_next | After reversing and reconnecting | New group_prev |
|---|---|---|---|---|---|
| 1 | D | 3 | 4 | `D → 3 → 2 → 1 → 4 → 5 → 6 → 7` | 1 |
| 2 | 1 | 6 | 7 | `D → 3 → 2 → 1 → 6 → 5 → 4 → 7` | 4 |
| 3 | 4 | None (only 7 is left) | | unchanged | return `D.next` = 3 |

The pointers around block 1, before and after:

```
before:
   D -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7
   ^    ^         ^    ^
   gp   first     kth  group_next        (gp = group_prev)

after reversing, before reconnecting (prev started at group_next = 4):
   D -> 1 -> 4 -> 5 -> 6 -> 7      D still points at 1, which now points at 4
   3 -> 2 -> 1                     kth (3) is the new front of the block

after reconnecting (group_prev.next = kth):
   D -> 3 -> 2 -> 1 -> 4 -> 5 -> 6 -> 7
                  ^
                  group_prev = first (1) for the next block
```

## Complexity

- **Time:** O(n). Each node is visited about twice: once to find `kth`, once to reverse.
- **Space:** O(1). A handful of pointers (the recursive version uses O(n / k) stack).

The value-copy brute force (read k values, write them back reversed) is O(n) time but O(k) or O(n) space.

## Common mistakes

- Reversing a block before checking it has `k` nodes, then having to undo the last partial block.
- Starting the reversal with `prev = None`: the block's tail then points to `None` and the rest of
  the list is lost.
- Forgetting to move `group_prev` to the old first node: the next block gets attached to the wrong place.
- Returning `head`: after the first block, the old head is no longer first. Return `dummy.next`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [reverse-nodes-in-k-group](https://leetcode.com/problems/reverse-nodes-in-k-group/)
