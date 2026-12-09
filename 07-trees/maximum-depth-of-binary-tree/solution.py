"""
Maximum Depth of Binary Tree | NeetCode 150 | Trees | Easy | LeetCode #104
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the depth of a tree is 1 (for the root) plus the depth of its deeper subtree.
An empty tree has depth 0. Recursive DFS computes this bottom-up.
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
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Step 1: base case, an empty tree has no levels
        if root is None:
            return 0
        # Step 2: ask each subtree for its own depth
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)
        # Step 3: this node adds one level on top of the deeper side
        return 1 + max(left, right)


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
    assert s.maxDepth(build_tree([5, 2, 8, None, None, 6, 9, None, 7])) == 4  # 5 -> 8 -> 6 -> 7
    assert s.maxDepth(build_tree([1, 2, None, 3, None, 4])) == 4              # left-leaning chain
    assert s.maxDepth(build_tree([4, 2, 6, 1, 3, 5, 7])) == 3                 # full tree
    assert s.maxDepth(build_tree([1])) == 1                                   # single node
    assert s.maxDepth(build_tree([])) == 0                                    # empty tree
    print("all tests passed")
