# Add Two Numbers

**NeetCode 150** · Linked List · Medium · LeetCode #2

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Two non-negative whole numbers are each stored as a linked list of single digits, **ones digit
first** (so `3 → 2 → 1` means 123). Neither has extra leading zeros, except the number 0 itself.
Return their sum as a linked list in the same reversed-digit format.

```python
def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]
```

**Example:** `5 → 9` (95) plus `7 → 8` (87) → `2 → 8 → 1` (182).

## Key idea

Reversed order is a gift: the lists start at the ones place, which is where column addition starts
too. So walk both lists in step, add the two digits plus the **carry**, write `total % 10` and
carry `total // 10` into the next column. A missing digit (one list is shorter) counts as 0, and a
final carry becomes one extra node. Converting to Python integers and back works here, but defeats
the point (and overflows in languages with fixed-size integers).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Dummy head and carry:** `dummy`, `tail = dummy`, `carry = 0`.
2. **Loop condition:** continue while `l1` or `l2` has digits, **or** `carry` is non-zero.
3. **Add the column:** `total = d1 + d2 + carry`; `carry, digit = divmod(total, 10)`; append `digit`.
4. **Advance:** move `l1` and `l2` forward if they still exist. Return `dummy.next`.

## Visual

```mermaid
flowchart TD
    A["dummy, tail = dummy, carry = 0"] --> B{"l1 or l2 or carry left?"}
    B -->|"no"| C["Return dummy.next"]
    B -->|"yes"| D["d1 = l1 digit or 0, d2 = l2 digit or 0"]
    D --> E["total = d1 + d2 + carry"]
    E --> F["carry = total // 10, append node total mod 10"]
    F --> G["Advance l1 and l2 if they exist"]
    G --> B
```

Trace for `5 → 9` + `7 → 8` (95 + 87):

| Step | d1 | d2 | carry in | total | digit written | carry out | Result so far |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 7 | 0 | 12 | 2 | 1 | `2` |
| 2 | 9 | 8 | 1 | 18 | 8 | 1 | `2 → 8` |
| 3 | 0 | 0 | 1 | 1 | 1 | 0 | `2 → 8 → 1` |

The same sum as column addition (read the lists right to left to see the normal numbers):

```
   l1:      5 -> 9            95
   l2:      7 -> 8          + 87
                            ----
 carry:     0    1    1
 sum:       2 -> 8 -> 1      182
           ones tens  hundreds   (the hundreds node exists only because of the final carry)
```

## Complexity

- **Time:** O(max(m, n)). One step per digit of the longer number (plus one for a final carry).
- **Space:** O(1) extra; the output list has max(m, n) + 1 nodes at most.

Converting both lists to integers, adding and converting back is also O(m + n) in Python, but relies
on big integers and doesn't practise the linked-list carry logic the problem is testing.

## Common mistakes

- Stopping when both lists end and **dropping the final carry**: 999 + 1 would give 000.
- Reading `l1.val` after `l1` has become `None` when the lists have different lengths.
- Reversing the lists first: the reversed order is already the convenient one.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [add-two-numbers](https://leetcode.com/problems/add-two-numbers/)
