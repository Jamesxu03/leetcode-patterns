"""
Reorder List | NeetCode 150 | Linked List | Medium | LeetCode #143
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the target order alternates front, back, front, back... So: find the middle
with slow/fast pointers, cut the list there, reverse the second half, then weave
the two halves together node by node. All in place.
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
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        # Step 1: find the end of the first half (slow) with slow/fast pointers
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: cut after slow and reverse the second half
        second = slow.next
        slow.next = None
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev, second = second, nxt

        # Step 3: weave: one node from the front half, one from the reversed back half
        first, second = head, prev
        while second:
            t1, t2 = first.next, second.next
            first.next = second
            second.next = t1
            first, second = t1, t2


if __name__ == "__main__":
    s = Solution()

    def run(values):
        head = build(values)
        s.reorderList(head)      # modifies in place, returns nothing
        return to_list(head)

    assert run([10, 20, 30, 40, 50]) == [10, 50, 20, 40, 30]     # odd length
    assert run([1, 2, 3, 4, 5, 6]) == [1, 6, 2, 5, 3, 4]         # even length
    assert run([7]) == [7]                                       # single node
    assert run([7, 8]) == [7, 8]                                 # two nodes: unchanged
    assert run([1, 2, 3]) == [1, 3, 2]
    print("all tests passed")
