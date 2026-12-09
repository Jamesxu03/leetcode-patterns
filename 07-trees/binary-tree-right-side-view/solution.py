"""
Binary Tree Right Side View | NeetCode 150 | Trees | Medium | LeetCode #199
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: standing to the right of the tree you see exactly one node per level: the
rightmost one. Do a level-by-level BFS and keep the last node popped in each level.
Time O(n), space O(w) where w is the widest level.
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # Step 1: empty tree shows nothing; otherwise BFS starts from the root
        if root is None:
            return []
        view: List[int] = []
        queue = deque([root])
        while queue:
            # Step 2: process exactly one level, children go left to right
            size = len(queue)
            for i in range(size):
                node = queue.popleft()
                # Step 3: the last node of the level is the one visible from the right
                if i == size - 1:
                    view.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return view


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
    assert s.rightSideView(build_tree([6, 2, 9, None, 4, None, None, 3])) == [6, 9, 4, 3]  # left nodes peek out
    assert s.rightSideView(build_tree([1, 2, 3, 4, 5, 6, 7])) == [1, 3, 7]
    assert s.rightSideView(build_tree([1, 2])) == [1, 2]   # only a left child
    assert s.rightSideView(build_tree([1])) == [1]
    assert s.rightSideView(build_tree([])) == []
    print("all tests passed")
