"""
Reverse Linked List | NeetCode 150 | Linked List | Easy | LeetCode #206
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: walk the list once with two pointers, prev and curr, and flip each node's
next pointer to point backwards. Save curr.next first, or the rest of the list
is lost. When curr falls off the end, prev is the new head.
Time O(n), space O(1).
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
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head
        while curr:
            # Step 1: remember the rest of the list before breaking the link
            nxt = curr.next
            # Step 2: flip the pointer so curr points back to prev
            curr.next = prev
            # Step 3: move both pointers one node forward
            prev, curr = curr, nxt
        # Step 4: prev is the old tail, which is the new head
        return prev


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.reverseList(build([4, 7, 9]))) == [9, 7, 4]
    assert to_list(s.reverseList(build([1, 2, 3, 4, 5, 6]))) == [6, 5, 4, 3, 2, 1]
    assert to_list(s.reverseList(build([8]))) == [8]          # single node
    assert to_list(s.reverseList(build([]))) == []            # empty list
    assert to_list(s.reverseList(build([2, 2, 1]))) == [1, 2, 2]
    print("all tests passed")
