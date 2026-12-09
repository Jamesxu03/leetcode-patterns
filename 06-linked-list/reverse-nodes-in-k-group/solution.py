"""
Reverse Nodes In K Group | NeetCode 150 | Linked List | Hard | LeetCode #25
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: handle the list one block of k nodes at a time. From the node before the
block (group_prev), find the block's k-th node; if there isn't one, stop. Reverse
the block in place, then reconnect: group_prev points to the old k-th node, and
the old first node (now last) becomes group_prev for the next block.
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
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy
        while True:
            # Step 1: find the k-th node after group_prev; fewer than k left -> done
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            group_next = kth.next

            # Step 2: reverse the block; its first node will point to group_next
            prev, curr = group_next, group_prev.next
            while curr is not group_next:
                nxt = curr.next
                curr.next = prev
                prev, curr = curr, nxt

            # Step 3: reconnect: group_prev -> old k-th node; old first node is the new group_prev
            first = group_prev.next
            group_prev.next = kth
            group_prev = first


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.reverseKGroup(build([1, 2, 3, 4, 5, 6, 7]), 3)) == [3, 2, 1, 6, 5, 4, 7]
    assert to_list(s.reverseKGroup(build([1, 2, 3, 4]), 2)) == [2, 1, 4, 3]       # exact fit
    assert to_list(s.reverseKGroup(build([1, 2, 3]), 1)) == [1, 2, 3]             # k = 1: unchanged
    assert to_list(s.reverseKGroup(build([1, 2, 3]), 3)) == [3, 2, 1]             # k = length
    assert to_list(s.reverseKGroup(build([1, 2]), 3)) == [1, 2]                   # k > length
    print("all tests passed")
