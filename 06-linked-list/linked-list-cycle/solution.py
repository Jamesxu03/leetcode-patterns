"""
Linked List Cycle | NeetCode 150 | Linked List | Easy | LeetCode #141
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: Floyd's tortoise and hare. A slow pointer moves 1 step, a fast pointer 2.
Without a cycle the fast pointer reaches the end. With a cycle both end up going
round it, and the fast one closes the gap by 1 node per step, so they must meet.
Time O(n), space O(1).
"""
from typing import List, Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


def build_with_cycle(values: List[int], pos: int) -> Optional[ListNode]:
    """Build a list; if pos >= 0 the tail links back to the node at index pos."""
    nodes = [ListNode(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Step 1: both pointers start at the head
        slow = fast = head
        # Step 2: move slow by 1 and fast by 2 until fast hits the end
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            # Step 3: if they ever land on the same node, there is a loop
            if slow is fast:
                return True
        # Step 4: fast reached the end, so the list ends: no cycle
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.hasCycle(build_with_cycle([3, 8, 5, 1], 1)) is True    # tail -> node 1
    assert s.hasCycle(build_with_cycle([3, 8, 5, 1], -1)) is False  # no cycle
    assert s.hasCycle(build_with_cycle([7], 0)) is True             # node points to itself
    assert s.hasCycle(build_with_cycle([7], -1)) is False
    assert s.hasCycle(build_with_cycle([], -1)) is False            # empty list
    assert s.hasCycle(build_with_cycle([1, 2], 0)) is True
    print("all tests passed")
