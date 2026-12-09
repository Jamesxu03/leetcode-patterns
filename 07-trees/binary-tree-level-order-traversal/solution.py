"""
Binary Tree Level Order Traversal | NeetCode 150 | Trees | Medium | LeetCode #102
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: BFS with a queue. At the start of each round the queue holds exactly one level,
so pop len(queue) nodes, record their values as one list, and push their children,
which become the next level.
Time O(n), space O(w) where w is the widest level (up to n/2).
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # Step 1: empty tree has no levels; otherwise the first level is just the root
        if root is None:
            return []
        result: List[List[int]] = []
        queue = deque([root])
        while queue:
            # Step 2: the queue holds exactly one level right now; remember its size
            level: List[int] = []
            for _ in range(len(queue)):
                node = queue.popleft()
                # Step 3: record the value and queue the children for the next level
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            # Step 4: this level is finished
            result.append(level)
        return result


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
    assert s.levelOrder(build_tree([8, 4, 11, None, 6, 9, 14])) == [[8], [4, 11], [6, 9, 14]]
    assert s.levelOrder(build_tree([1, 2, None, 3, None, 4])) == [[1], [2], [3], [4]]  # chain
    assert s.levelOrder(build_tree([1, 2, 3, 4, 5, 6, 7])) == [[1], [2, 3], [4, 5, 6, 7]]
    assert s.levelOrder(build_tree([5])) == [[5]]
    assert s.levelOrder(build_tree([])) == []
    print("all tests passed")
