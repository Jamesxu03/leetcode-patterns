"""
Same Tree | NeetCode 150 | Trees | Easy | LeetCode #100
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: walk both trees in lockstep. Two positions match if both are empty, or both have
a node with the same value and their left subtrees match and their right subtrees match.
Time O(n) where n is the size of the smaller tree, space O(h) for the recursion stack.
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Step 1: both positions empty, so they match
        if p is None and q is None:
            return True
        # Step 2: only one is empty, or the values differ, so they don't match
        if p is None or q is None or p.val != q.val:
            return False
        # Step 3: this pair matches; both pairs of subtrees must match too
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


# ---- test helpers ----
def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Build a tree from a level-order list where None marks a missing child."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    """Level-order list with None gaps (trailing Nones dropped), the way LeetCode prints trees."""
    out: List[Optional[int]] = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    s = Solution()
    assert s.isSameTree(build_tree([4, 2, 6]), build_tree([4, 2, 6])) is True
    assert s.isSameTree(build_tree([4, 2, 6]), build_tree([4, 6, 2])) is False       # children swapped
    assert s.isSameTree(build_tree([8, 3, 5]), build_tree([8, 3, None, 5])) is False  # same values, other shape
    assert s.isSameTree(build_tree([7, None, 3]), build_tree([7, 3])) is False       # right vs left
    assert s.isSameTree(build_tree([]), build_tree([])) is True                      # both empty
    assert s.isSameTree(build_tree([1]), build_tree([])) is False                    # one empty
    print("all tests passed")
