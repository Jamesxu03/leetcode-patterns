"""
Balanced Binary Tree | NeetCode 150 | Trees | Easy | LeetCode #110
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: compute heights bottom-up, and check the balance rule at the same time. A helper
returns the height of a balanced subtree, or -1 as soon as any subtree is unbalanced,
so the check never recomputes a height.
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
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(node: Optional[TreeNode]) -> int:
            # Step 1: an empty subtree is balanced with height 0
            if node is None:
                return 0
            # Step 2: get both heights, and pass a -1 (unbalanced) straight up
            left = height(node.left)
            if left == -1:
                return -1
            right = height(node.right)
            if right == -1:
                return -1
            # Step 3: this node breaks the rule if the heights differ by more than 1
            if abs(left - right) > 1:
                return -1
            # Step 4: balanced here, so report the real height
            return 1 + max(left, right)

        return height(root) != -1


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
    assert s.isBalanced(build_tree([3, 1, 6, None, None, 5, 8, 4])) is False  # root: 1 vs 3
    assert s.isBalanced(build_tree([3, 1, 6, 0, None, 5, 8, None, None, 4])) is True
    assert s.isBalanced(build_tree([1, 2, None, 3])) is False                 # chain of 3
    assert s.isBalanced(build_tree([1, 2, 3])) is True
    assert s.isBalanced(build_tree([])) is True                               # empty tree
    print("all tests passed")
