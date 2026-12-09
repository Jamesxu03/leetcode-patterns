"""
Kth Smallest Element In a Bst | NeetCode 150 | Trees | Medium | LeetCode #230
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: an inorder traversal (left, node, right) of a BST visits values in increasing
order. Do it iteratively with a stack and stop as soon as the k-th node is popped.
Time O(h + k), space O(h) for the stack.
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Step 1: an explicit stack replaces the recursion; count how many we've visited
        stack: List[TreeNode] = []
        cur = root
        count = 0
        while cur or stack:
            # Step 2: go as far left as possible, saving the path on the stack
            while cur:
                stack.append(cur)
                cur = cur.left
            # Step 3: the top of the stack is the next smallest value
            cur = stack.pop()
            count += 1
            if count == k:
                return cur.val
            # Step 4: everything in the right subtree comes next in sorted order
            cur = cur.right
        return -1  # k is always valid on LeetCode, so we never get here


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
    bst = [9, 4, 13, 2, 6, None, 15]   # sorted: 2, 4, 6, 9, 13, 15
    assert s.kthSmallest(build_tree(bst), 3) == 6
    assert s.kthSmallest(build_tree(bst), 1) == 2    # smallest
    assert s.kthSmallest(build_tree(bst), 4) == 9    # the root
    assert s.kthSmallest(build_tree(bst), 6) == 15   # largest
    assert s.kthSmallest(build_tree([1]), 1) == 1    # single node
    assert s.kthSmallest(build_tree([3, 2, None, 1]), 2) == 2  # left chain
    print("all tests passed")
