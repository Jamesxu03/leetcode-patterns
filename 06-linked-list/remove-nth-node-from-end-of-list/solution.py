"""
Remove Nth Node From End of List | NeetCode 150 | Linked List | Medium | LeetCode #19
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: two pointers with a fixed gap. Start left at a dummy node before head and
move right n nodes ahead. Then move both until right falls off the end: left now
sits just before the node to delete, so skip over it.
Time O(n) in one pass, space O(1).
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
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Step 1: a dummy before head, so removing the head is not a special case
        dummy = ListNode(0, head)
        left, right = dummy, head
        # Step 2: open a gap of n nodes between left and right
        for _ in range(n):
            right = right.next
        # Step 3: slide both until right falls off the end
        while right:
            left = left.next
            right = right.next
        # Step 4: left is just before the target; unlink it
        left.next = left.next.next
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.removeNthFromEnd(build([5, 6, 7, 8, 9]), 2)) == [5, 6, 7, 9]
    assert to_list(s.removeNthFromEnd(build([5, 6, 7, 8, 9]), 5)) == [6, 7, 8, 9]  # remove head
    assert to_list(s.removeNthFromEnd(build([5, 6, 7, 8, 9]), 1)) == [5, 6, 7, 8]  # remove tail
    assert to_list(s.removeNthFromEnd(build([4]), 1)) == []                        # only node
    assert to_list(s.removeNthFromEnd(build([1, 2]), 2)) == [2]
    print("all tests passed")
