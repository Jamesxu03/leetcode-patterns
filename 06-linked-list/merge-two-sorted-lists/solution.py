"""
Merge Two Sorted Lists | NeetCode 150 | Linked List | Easy | LeetCode #21
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: build the result behind a dummy node. Repeatedly attach the smaller of the
two current heads to the tail and advance in that list. When one list runs out,
attach the other one whole: it's already sorted.
Time O(m + n), space O(1) (nodes are reused, not copied).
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
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Step 1: a dummy node so the first attach is no special case
        dummy = ListNode()
        tail = dummy
        # Step 2: attach the smaller head and advance in that list
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        # Step 3: one list is empty; the other is already sorted, attach it whole
        tail.next = list1 if list1 else list2
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.mergeTwoLists(build([1, 4, 6]), build([2, 3, 7]))) == [1, 2, 3, 4, 6, 7]
    assert to_list(s.mergeTwoLists(build([]), build([5, 8]))) == [5, 8]      # one empty
    assert to_list(s.mergeTwoLists(build([]), build([]))) == []              # both empty
    assert to_list(s.mergeTwoLists(build([2, 2]), build([2]))) == [2, 2, 2]  # ties
    assert to_list(s.mergeTwoLists(build([10, 11]), build([1, 2, 3]))) == [1, 2, 3, 10, 11]
    print("all tests passed")
