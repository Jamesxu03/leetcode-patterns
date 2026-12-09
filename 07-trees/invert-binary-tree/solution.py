"""
Invert Binary Tree | NeetCode 150 | Trees | Easy | LeetCode #226
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a mirrored tree is a tree where every node has its left and right children
swapped. So swap the two children of the current node, then do the same thing
recursively in both subtrees.
Time O(n), space O(h) for the recursion stack (h = tree height).
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # Step 1: base case, an empty tree is already its own mirror
        if root is None:
            return None
        # Step 2: swap the two children of this node
        root.left, root.right = root.right, root.left
        # Step 3: mirror both subtrees the same way
        self.invertTree(root.left)
        self.invertTree(root.right)
        # Step 4: hand back the same root, now mirrored
        return root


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
    assert tree_to_list(s.invertTree(build_tree([7, 3, 9, 1, 5]))) == [7, 9, 3, None, None, 5, 1]
    assert tree_to_list(s.invertTree(build_tree([4, 2, 6, 1, 3, 5, 8]))) == [4, 6, 2, 8, 5, 3, 1]
    assert tree_to_list(s.invertTree(build_tree([2, 1]))) == [2, None, 1]  # left child moves right
    assert tree_to_list(s.invertTree(build_tree([1]))) == [1]               # single node
    assert s.invertTree(build_tree([])) is None                             # empty tree
    print("all tests passed")
