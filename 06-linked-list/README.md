# Linked List

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it

- The input **is** a linked list and you must re-link nodes in place (reverse, reorder, merge, remove).
- You need something "from the end" or "the middle" in one pass: **two pointers** with a gap, or
  **slow/fast** pointers.
- You must detect a **cycle** or its entrance, even in disguise (Find The Duplicate Number treats an
  array as `i → nums[i]` links).
- A design problem needs O(1) "move this item to the front/back" (LRU Cache: hash map + doubly
  linked list).

## Core idea

A linked list gives you no random access, only `node.next`, so every trick is about managing a few
pointers carefully. Three building blocks cover almost every problem: a **dummy node** in front of the
head (so inserting or deleting the first node is not a special case), **reversal** with
`prev / curr / nxt` (save the next node before you overwrite the pointer), and **slow/fast pointers**
(fast moves 2, slow moves 1: when fast ends, slow is in the middle; if there's a loop, they meet).
Draw the boxes and arrows before coding: most bugs are a pointer overwritten one line too early.

## How it runs

Choosing the building block:

```mermaid
flowchart TD
    A["Linked list problem"] --> B{"Might the head change?"}
    B -->|"yes"| C["Put a dummy node before head, return dummy.next"]
    B -->|"no"| D{"Need the middle, the end, or a cycle?"}
    C --> D
    D -->|"yes"| E["Slow and fast pointers, or two pointers n apart"]
    D -->|"no"| F{"Need to change direction?"}
    F -->|"yes"| G["Reverse with prev, curr, nxt"]
    F -->|"no"| H["Walk with one pointer, re-link as you go"]
```

## Code template

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse(head):
    prev, curr = None, head
    while curr:
        # Step 1: save the rest of the list
        nxt = curr.next
        # Step 2: flip this node's pointer
        curr.next = prev
        # Step 3: move forward
        prev, curr = curr, nxt
    return prev


def middle(head):
    # slow ends on the middle (the second middle for even lengths)
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def with_dummy(head):
    dummy = ListNode(0, head)   # so the head can be removed or replaced like any node
    # ... walk from dummy, re-link nodes ...
    return dummy.next
```

## Example walkthrough

[Reorder List](reorder-list/README.md) combines all three building blocks. For `10 → 20 → 30 → 40 → 50`:

| Phase | Building block | List state |
|---|---|---|
| 1. Find middle | slow/fast | slow stops at 30 |
| 2. Split | cut `30.next = None` | `10 → 20 → 30` and `40 → 50` |
| 3. Reverse back half | `prev / curr / nxt` | `50 → 40` |
| 4. Weave | alternate front and back | `10 → 50 → 20 → 40 → 30` |

```
10 -> 20 -> 30 -> 40 -> 50          split at slow (30)
10 -> 20 -> 30      50 -> 40        reverse the back half
10 -> 50 -> 20 -> 40 -> 30          weave one from each
```

## Common mistakes

- Overwriting `curr.next` before saving it, which loses the rest of the list.
- Dereferencing `None`: check `fast and fast.next` before `fast.next.next`.
- Returning `head` after the head node changed (use a dummy and return `dummy.next`).
- Forgetting to cut a list (`node.next = None`) when splitting, which leaves an accidental cycle.
- Comparing node values instead of node identity (`is`) when checking "same node".

## Watch it

- VisuAlgo: [Linked List (singly, doubly, stack, queue)](https://visualgo.net/en/list)

## Problems in this category

| Problem | Difficulty | Key trick |
|---|---|---|
| [Reverse Linked List](reverse-linked-list/README.md) | Easy | `prev / curr / nxt`: save next, flip, advance |
| [Merge Two Sorted Lists](merge-two-sorted-lists/README.md) | Easy | Dummy node; attach the smaller head each step |
| [Linked List Cycle](linked-list-cycle/README.md) | Easy | Slow and fast pointers meet only if there's a loop |
| [Reorder List](reorder-list/README.md) | Medium | Find middle, reverse the back half, weave |
| [Remove Nth Node From End of List](remove-nth-node-from-end-of-list/README.md) | Medium | Two pointers n apart, starting from a dummy |
| [Copy List With Random Pointer](copy-list-with-random-pointer/README.md) | Medium | Map original to copy in pass 1, wire pointers in pass 2 |
| [Add Two Numbers](add-two-numbers/README.md) | Medium | Column addition with a carry; continue while carry is left |
| [Find The Duplicate Number](find-the-duplicate-number/README.md) | Medium | Array as `i → nums[i]` links; Floyd finds the cycle entrance |
| [LRU Cache](lru-cache/README.md) | Medium | Hash map to nodes plus a doubly linked list with two dummies |
| [Merge K Sorted Lists](merge-k-sorted-lists/README.md) | Hard | Merge in pairs, log k rounds |
| [Reverse Nodes In K Group](reverse-nodes-in-k-group/README.md) | Hard | Check k nodes exist, reverse the block, reconnect via group_prev |
