# Linked List Cycle

**NeetCode 150** · Linked List · Easy · LeetCode #141

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given the head of a singly linked list, decide whether following `next` pointers ever brings you
back to a node you've already visited (a loop), instead of eventually reaching `None`. Ideally use
only O(1) extra memory.

```python
def hasCycle(self, head: Optional[ListNode]) -> bool
```

**Example:** nodes `3 → 8 → 5 → 1`, where `1.next` points back to the node `8` → `True`.
The same nodes with `1.next = None` → `False`.

## Key idea

Use two runners: `slow` moves one node per step, `fast` moves two. If the list ends, `fast` finds the
end first. If there is a loop, both eventually go round it, and each step `fast` gains exactly one
node on `slow`, so the gap shrinks to 0 and **they land on the same node**. A hash set of visited
nodes also works but costs O(n) memory.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start together:** `slow = fast = head`.
2. **Move at different speeds:** while `fast` and `fast.next` exist, `slow` moves 1, `fast` moves 2.
3. **Meeting means a loop:** if `slow is fast`, return `True`.
4. **End means no loop:** if the loop exits, `fast` hit `None`; return `False`.

## Visual

```mermaid
flowchart TD
    A["slow = head, fast = head"] --> B{"fast and fast.next exist?"}
    B -->|"no"| C["Return False: the list ends"]
    B -->|"yes"| D["slow moves 1, fast moves 2"]
    D --> E{"slow and fast on the same node?"}
    E -->|"yes"| F["Return True: cycle"]
    E -->|"no"| B
```

Trace for `3 → 8 → 5 → 1 → (back to 8)`:

| Step | slow | fast | Same node? |
|---|---|---|---|
| start | 3 | 3 | (not checked) |
| 1 | 8 | 5 | no |
| 2 | 5 | 8 (5 → 1 → 8) | no |
| 3 | 1 | 1 (8 → 5 → 1) | **yes** → `True` |

The list with its loop:

```
   3 --> 8 --> 5 --> 1
         ^           |
         '-----------'

step 2:  slow at 5, fast at 8   both in the loop; fast is 1 node behind slow (8 -> 5)
step 3:  slow at 1, fast at 1   fast gained 1 node, gap is 0 -> they meet
```

## Complexity

- **Time:** O(n). Before the loop `slow` takes at most n steps; inside the loop `fast` catches up
  within one lap.
- **Space:** O(1). Two pointers.

The hash-set approach (remember every visited node) is O(n) time and O(n) space.

## Common mistakes

- Checking only `fast.next` (or only `fast`) in the loop condition: `fast.next.next` then crashes on
  a list without a cycle.
- Comparing values (`slow.val == fast.val`) instead of node identity: different nodes can share a value.
- Checking `slow is fast` **before** moving: they start equal, so it returns `True` immediately.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [linked-list-cycle](https://leetcode.com/problems/linked-list-cycle/)
