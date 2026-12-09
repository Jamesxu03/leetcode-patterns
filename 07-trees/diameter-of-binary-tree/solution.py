"""
Diameter of Binary Tree | NeetCode 150 | Trees | Easy | LeetCode #543
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: every path has one highest node where it bends. The longest path bending at a
node is (height of left subtree) + (height of right subtree) edges. One post-order DFS
returns heights and updates the best bend seen so far.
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
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Step 1: keep the best path length (in edges) seen anywhere in the tree
        best = 0

        def height(node: Optional[TreeNode]) -> int:
            nonlocal best
            # Step 2: height of an empty subtree is 0
            if node is None:
                return 0
            left = height(node.left)
            right = height(node.right)
            # Step 3: the longest path that bends at this node uses both heights
            best = max(best, left + right)
            # Step 4: report this subtree's height to the parent
            return 1 + max(left, right)

        height(root)
        return best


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
    assert s.diameterOfBinaryTree(build_tree([10, 4, 12, 2, 6, None, None, None, None, 5])) == 4  # 5-6-4-10-12
    # the longest path does not go through the root here: 5-3-2-4-6
    assert s.diameterOfBinaryTree(build_tree([1, 2, None, 3, 4, 5, None, None, 6])) == 4
    assert s.diameterOfBinaryTree(build_tree([3, 7])) == 1
    assert s.diameterOfBinaryTree(build_tree([1])) == 0   # single node, no edges
    assert s.diameterOfBinaryTree(build_tree([])) == 0    # empty tree
    print("all tests passed")
