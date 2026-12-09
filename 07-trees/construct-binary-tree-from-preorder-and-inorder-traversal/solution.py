"""
Construct Binary Tree From Preorder And Inorder Traversal | NeetCode 150 | Trees | Medium | LeetCode #105
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: preorder lists each root before its subtrees, so reading preorder left to right
gives the next root to create. Its position in inorder splits the remaining values
into the left subtree (before it) and the right subtree (after it). A value -> index
map makes that split O(1).
Time O(n), space O(n) for the map plus O(h) recursion.
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Step 1: remember where each value sits in inorder (values are unique)
        index = {val: i for i, val in enumerate(inorder)}
        next_pre = 0  # position of the next root in preorder

        def build(lo: int, hi: int) -> Optional[TreeNode]:
            nonlocal next_pre
            if lo > hi:
                return None
            # Step 2: the next preorder value is the root of inorder[lo..hi]
            val = preorder[next_pre]
            next_pre += 1
            root = TreeNode(val)
            # Step 3: split inorder at the root: left part and right part
            mid = index[val]
            # Step 4: build left first, because preorder lists the left subtree before the right
            root.left = build(lo, mid - 1)
            root.right = build(mid + 1, hi)
            return root

        return build(0, len(inorder) - 1)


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
    assert tree_to_list(s.buildTree([5, 2, 1, 3, 8, 9], [1, 2, 3, 5, 8, 9])) == [5, 2, 8, 1, 3, None, 9]
    assert tree_to_list(s.buildTree([3, 2, 1], [1, 2, 3])) == [3, 2, None, 1]           # left chain
    assert tree_to_list(s.buildTree([1, 2, 3], [1, 2, 3])) == [1, None, 2, None, 3]     # right chain
    assert tree_to_list(s.buildTree([7], [7])) == [7]                                   # single node
    assert tree_to_list(s.buildTree([-1, 4, -6], [4, -1, -6])) == [-1, 4, -6]           # negatives
    print("all tests passed")
