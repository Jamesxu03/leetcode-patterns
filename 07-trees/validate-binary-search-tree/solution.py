"""
Validate Binary Search Tree | NeetCode 150 | Trees | Medium | LeetCode #98
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: every node must fit inside an open interval (low, high) set by its ancestors.
Going left tightens the upper bound to the parent's value; going right tightens the
lower bound. One DFS checks each node against its interval.
Time O(n), space O(h) for the recursion stack.
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node: Optional[TreeNode], low: float, high: float) -> bool:
            # Step 1: DFS with an allowed interval; an empty subtree is always fine
            if node is None:
                return True
            # Step 2: the value must lie strictly inside (low, high)
            if not (low < node.val < high):
                return False
            # Step 3: left children must stay below this value, right children above it
            return valid(node.left, low, node.val) and valid(node.right, node.val, high)

        return valid(root, float("-inf"), float("inf"))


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
    assert s.isValidBST(build_tree([8, 4, 12, 2, 6, 10, 14])) is True
    assert s.isValidBST(build_tree([8, 4, 12, 2, 9, 10, 14])) is False  # 9 is right of 4 but also left of 8
    assert s.isValidBST(build_tree([2, 2])) is False                    # duplicates are not allowed
    assert s.isValidBST(build_tree([5, 3, 9])) is True
    assert s.isValidBST(build_tree([-5])) is True                       # single node
    assert s.isValidBST(build_tree([5, None, 7, 4])) is False           # 4 is under 7 but must exceed 5
    print("all tests passed")
