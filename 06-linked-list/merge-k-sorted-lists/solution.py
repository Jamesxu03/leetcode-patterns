"""
Merge K Sorted Lists | NeetCode 150 | Linked List | Hard | LeetCode #23
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: divide and conquer. Merge the lists in pairs (using the two-list merge),
which halves the number of lists each round. After about log k rounds one list
is left. Every node takes part in one merge per round.
Time O(N log k) for N total nodes, space O(k) for the list of lists per round.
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
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Step 1: nothing to merge
        if not lists:
            return None
        # Step 2: merge neighbours in pairs; each round halves the number of lists
        while len(lists) > 1:
            merged = []
            for i in range(0, len(lists), 2):
                a = lists[i]
                b = lists[i + 1] if i + 1 < len(lists) else None
                merged.append(self.mergeTwo(a, b))
            lists = merged
        # Step 3: one list is left
        return lists[0]

    def mergeTwo(self, a: Optional[ListNode], b: Optional[ListNode]) -> Optional[ListNode]:
        # the standard two-list merge behind a dummy node
        dummy = ListNode()
        tail = dummy
        while a and b:
            if a.val <= b.val:
                tail.next, a = a, a.next
            else:
                tail.next, b = b, b.next
            tail = tail.next
        tail.next = a if a else b
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    lists = [build([1, 5, 9]), build([2, 6]), build([3, 4, 10]), build([7])]
    assert to_list(s.mergeKLists(lists)) == [1, 2, 3, 4, 5, 6, 7, 9, 10]
    assert to_list(s.mergeKLists([])) == []                       # no lists
    assert to_list(s.mergeKLists([None])) == []                   # one empty list
    assert to_list(s.mergeKLists([build([1]), build([1]), build([1])])) == [1, 1, 1]  # odd count
    assert to_list(s.mergeKLists([None, build([0, 8])])) == [0, 8]
    print("all tests passed")
