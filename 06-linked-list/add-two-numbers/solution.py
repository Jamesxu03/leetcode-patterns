"""
Add Two Numbers | NeetCode 150 | Linked List | Medium | LeetCode #2
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the digits are stored ones-place first, which is exactly the order of
grade-school addition. Walk both lists together, add digit + digit + carry, write
the ones digit to a new node and carry the tens. Keep going while either list or
a carry remains.
Time O(max(m, n)), space O(1) besides the output list.
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build(values: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head: Optional[ListNode]) -> List[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # Step 1: dummy head for the answer, and a carry of 0
        dummy = ListNode()
        tail = dummy
        carry = 0
        # Step 2: keep going while there are digits left or a carry to write
        while l1 or l2 or carry:
            d1 = l1.val if l1 else 0
            d2 = l2.val if l2 else 0
            # Step 3: add the column; keep the ones digit, carry the tens
            total = d1 + d2 + carry
            carry, digit = divmod(total, 10)
            tail.next = ListNode(digit)
            tail = tail.next
            # Step 4: advance in whichever lists still have digits
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.addTwoNumbers(build([5, 9]), build([7, 8]))) == [2, 8, 1]        # 95 + 87 = 182
    assert to_list(s.addTwoNumbers(build([0]), build([0]))) == [0]                    # 0 + 0
    assert to_list(s.addTwoNumbers(build([9, 9, 9]), build([1]))) == [0, 0, 0, 1]     # 999 + 1
    assert to_list(s.addTwoNumbers(build([1, 2]), build([3]))) == [4, 2]              # 21 + 3
    assert to_list(s.addTwoNumbers(build([6]), build([4, 5, 1]))) == [0, 6, 1]        # 6 + 154
    print("all tests passed")
