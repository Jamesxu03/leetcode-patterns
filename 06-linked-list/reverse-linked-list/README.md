# Reverse Linked List

**NeetCode 150** · Linked List · Easy · LeetCode #206

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get the first node of a singly linked list (possibly empty). Rearrange the `next` pointers so the
list runs in the opposite direction, and return the node that is now first (the old last node).

```python
def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]
```

**Example:** `4 → 7 → 9` becomes `9 → 7 → 4`, and the function returns the node holding 9.

## Key idea

You don't need to move any values or build a new list: just **turn every arrow around**. Walking
forward with `curr`, keep a pointer `prev` to the node behind it, and point `curr.next` at `prev`.
The only trap is that flipping `curr.next` destroys your way forward, so save it in `nxt` first.
Copying values into an array and writing them back works but uses O(n) extra space.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Save the rest:** `nxt = curr.next`.
2. **Flip the pointer:** `curr.next = prev`.
3. **Step forward:** `prev = curr`, `curr = nxt`.
4. **New head:** when `curr` is `None`, `prev` is the old tail; return it.

## Visual

```mermaid
flowchart TD
    A["prev = None, curr = head"] --> B{"curr is not None?"}
    B -->|"yes"| C["nxt = curr.next"]
    C --> D["curr.next = prev"]
    D --> E["prev = curr"]
    E --> F["curr = nxt"]
    F --> B
    B -->|"no"| G["Return prev"]
```

Trace for `4 → 7 → 9`:

| Step | prev | curr | nxt | Pointer flipped | Reversed part (from prev) | Rest (from nxt) |
|---|---|---|---|---|---|---|
| start | None | 4 | | | (empty) | `4 → 7 → 9` |
| 1 | 4 | 7 | 7 | `4.next = None` | `4` | `7 → 9` |
| 2 | 7 | 9 | 9 | `7.next = 4` | `7 → 4` | `9` |
| 3 | 9 | None | None | `9.next = 7` | `9 → 7 → 4` | (empty) |
| end | | | | | return 9 | |

The pointers before and after, and the middle of iteration 2:

```
before:
   head
    |
    4 --> 7 --> 9 --> None

iteration 2, right after "curr.next = prev":

   None <-- 4 <-- 7     9 --> None
            ^     ^     ^
          prev  curr   nxt   (saved, so 9 is still reachable)

after the loop:
                    returned head
                        |
   None <-- 4 <-- 7 <-- 9
```

## Complexity

- **Time:** O(n). Each node is visited once.
- **Space:** O(1). Three pointers, no matter how long the list is.

The array-copy approach is O(n) time but O(n) space; the recursive version is O(n) stack space.

## Common mistakes

- Flipping `curr.next` **before** saving it: the rest of the list is lost.
- Returning `curr` (which is `None` at the end) or `head` (now the tail) instead of `prev`.
- Forgetting the empty list: the loop simply doesn't run and `prev = None` is correct.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [reverse-linked-list](https://leetcode.com/problems/reverse-linked-list/)
