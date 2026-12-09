"""
Lowest Common Ancestor of a Binary Search Tree | NeetCode 150 | Trees | Medium | LeetCode #235
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: in a BST, smaller values live to the left and larger to the right. Walk down from
the root: if p and q are both smaller, go left; both larger, go right. The first node
where they split (or that equals one of them) is the lowest common ancestor.
Time O(h), space O(1) (iterative walk).
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # Step 1: start at the root, which is a common ancestor of everything
        cur = root
        while cur:
            # Step 2: both targets are bigger, so the answer is in the right subtree
            if p.val > cur.val and q.val > cur.val:
                cur = cur.right
            # Step 3: both targets are smaller, so the answer is in the left subtree
            elif p.val < cur.val and q.val < cur.val:
                cur = cur.left
            # Step 4: they split here (or cur is p or q), so cur is the lowest common ancestor
            else:
                return cur
        return root  # not reached when p and q are in the tree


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


def find(root: Optional[TreeNode], val: int) -> TreeNode:
    """Return the node holding val in a BST (test helper)."""
    cur = root
    while cur and cur.val != val:
        cur = cur.left if val < cur.val else cur.right
    assert cur is not None
    return cur


if __name__ == "__main__":
    s = Solution()
    t = build_tree([20, 10, 30, 5, 15, 25, 35, None, None, 12, 18])

    def lca(a: int, b: int) -> int:
        return s.lowestCommonAncestor(t, find(t, a), find(t, b)).val

    assert lca(12, 18) == 15   # split two levels down
    assert lca(5, 18) == 10
    assert lca(25, 35) == 30
    assert lca(10, 12) == 10   # a node is its own ancestor
    assert lca(5, 35) == 20    # split at the root
    assert lca(18, 18) == 18   # same node twice
    print("all tests passed")
