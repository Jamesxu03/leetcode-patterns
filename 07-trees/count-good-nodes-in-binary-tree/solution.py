"""
Count Good Nodes In Binary Tree | NeetCode 150 | Trees | Medium | LeetCode #1448
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a node is good when nothing on the path from the root down to it is bigger
than it. DFS from the root, carrying the largest value seen on the current path;
a node is good if its value is >= that maximum.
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
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node: Optional[TreeNode], max_so_far: int) -> int:
            # Step 1: DFS carrying the largest value on the path; empty adds nothing
            if node is None:
                return 0
            # Step 2: good if no ancestor on the path is bigger
            good = 1 if node.val >= max_so_far else 0
            # Step 3: the children see this node on their path too
            max_so_far = max(max_so_far, node.val)
            # Step 4: add up the good nodes found in both subtrees
            return good + dfs(node.left, max_so_far) + dfs(node.right, max_so_far)

        return dfs(root, root.val if root else 0)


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
    assert s.goodNodes(build_tree([5, 3, 7, 6, 8, None, 2])) == 4   # 5, 6, 8, 7
    assert s.goodNodes(build_tree([6, 6, None, 8, 1])) == 3          # equal values count as good
    assert s.goodNodes(build_tree([5, 4, 3, 2, 1])) == 1             # only the root
    assert s.goodNodes(build_tree([-1, -2, 0])) == 2                 # negatives
    assert s.goodNodes(build_tree([9])) == 1                         # single node
    print("all tests passed")
