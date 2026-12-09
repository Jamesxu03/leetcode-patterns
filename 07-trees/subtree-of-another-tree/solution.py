"""
Subtree of Another Tree | NeetCode 150 | Trees | Easy | LeetCode #572
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: visit every node of the big tree; at each one, ask "is the tree hanging from here
identical to subRoot?" using the Same Tree check. Stop at the first yes.
Time O(n * m) in the worst case (n, m = sizes of the two trees), space O(h) recursion.
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Step 1: an empty pattern is always found; an empty tree can't contain a real one
        if subRoot is None:
            return True
        if root is None:
            return False
        # Step 2: does the whole tree starting at this node equal subRoot?
        if self.sameTree(root, subRoot):
            return True
        # Step 3: otherwise look for it further down, left first, then right
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def sameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True
        if p is None or q is None or p.val != q.val:
            return False
        return self.sameTree(p.left, q.left) and self.sameTree(p.right, q.right)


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
    big = [6, 3, 8, 1, 4, None, None, None, None, 2]
    assert s.isSubtree(build_tree(big), build_tree([4, 2])) is True
    assert s.isSubtree(build_tree(big), build_tree([3, 1, 4])) is False  # the real 3-subtree has an extra 2
    assert s.isSubtree(build_tree(big), build_tree([8])) is True         # a leaf counts
    assert s.isSubtree(build_tree(big), build_tree(big)) is True         # whole tree equals itself
    assert s.isSubtree(build_tree([1, 1]), build_tree([1])) is True      # first 1 fails, second matches
    assert s.isSubtree(build_tree([1]), build_tree([2])) is False
    print("all tests passed")
