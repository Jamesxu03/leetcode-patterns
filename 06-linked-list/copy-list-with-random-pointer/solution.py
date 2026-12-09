"""
Copy List With Random Pointer | NeetCode 150 | Linked List | Medium | LeetCode #138
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: two passes with a map from each original node to its copy. Pass 1 creates
every copy (values only). Pass 2 wires each copy's next and random by looking up
the copies of the original's next and random. Mapping None -> None avoids checks.
Time O(n), space O(n).
"""
from typing import List, Optional


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


def build(pairs: List[List[Optional[int]]]) -> Optional[Node]:
    """pairs[i] = [value, index that node i's random points to, or None]."""
    nodes = [Node(v) for v, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        nodes[i].random = nodes[r] if r is not None else None
    return nodes[0] if nodes else None


def describe(head: Optional[Node]) -> List[List[Optional[int]]]:
    """Turn a list back into [value, random index] pairs."""
    nodes = []
    cur = head
    while cur:
        nodes.append(cur)
        cur = cur.next
    index = {id(node): i for i, node in enumerate(nodes)}
    return [[n.val, index[id(n.random)] if n.random else None] for n in nodes]


def all_nodes(head: Optional[Node]) -> List[Node]:
    out = []
    while head:
        out.append(head)
        head = head.next
    return out


class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        # Step 1: map every original node to a fresh copy (None maps to None)
        old_to_new = {None: None}
        cur = head
        while cur:
            old_to_new[cur] = Node(cur.val)
            cur = cur.next
        # Step 2: wire each copy's next and random to the matching copies
        cur = head
        while cur:
            copy = old_to_new[cur]
            copy.next = old_to_new[cur.next]
            copy.random = old_to_new[cur.random]
            cur = cur.next
        # Step 3: the copy of the head is the new list
        return old_to_new[head]


if __name__ == "__main__":
    s = Solution()

    def copies_correctly(pairs):
        original = build(pairs)
        copy = s.copyRandomList(original)
        old_ids = {id(n) for n in all_nodes(original)}
        same_shape = describe(copy) == pairs
        no_shared_nodes = all(id(n) not in old_ids for n in all_nodes(copy))   # a real deep copy
        return same_shape and no_shared_nodes

    assert copies_correctly([[4, 2], [9, 0], [6, None]])       # random forward, backward, nowhere
    assert copies_correctly([[1, 0]])                          # random points to itself
    assert copies_correctly([[3, None], [3, None]])            # duplicate values, no randoms
    assert copies_correctly([])                                # empty list
    assert copies_correctly([[5, 3], [6, 3], [7, 1], [8, 0]])
    print("all tests passed")
