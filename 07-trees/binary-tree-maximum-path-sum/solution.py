"""
Binary Tree Maximum Path Sum | NeetCode 150 | Trees | Hard | LeetCode #124
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: every path has a single top node where it bends. Post-order DFS returns the best
sum of a path going straight DOWN from a node (one side only), and at each node also
tries the bent path left + node + right as a candidate answer. Negative branches are
dropped by clamping them to 0.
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
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # Step 1: best answer so far; a path needs at least one node, so start with the root
        best = root.val if root else 0

        def gain(node: Optional[TreeNode]) -> int:
            nonlocal best
            # Step 2: an empty subtree adds nothing to a downward path
            if node is None:
                return 0
            # Step 3: best downward sums from each child; a negative branch is better skipped
            left = max(gain(node.left), 0)
            right = max(gain(node.right), 0)
            # Step 4: try the path that bends here, using both sides
            best = max(best, node.val + left + right)
            # Step 5: a parent can only continue the path down ONE side
            return node.val + max(left, right)

        gain(root)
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
    assert s.maxPathSum(build_tree([-3, 9, 4, None, None, -2, 6])) == 16   # 9 -> -3 -> 4 -> 6
    assert s.maxPathSum(build_tree([1, -6, 7, 8, 3, None, -1, None, None, None, None, 5])) == 14  # 8,-6,1,7,-1,5
    assert s.maxPathSum(build_tree([4, 1, 5])) == 10
    assert s.maxPathSum(build_tree([2, -1])) == 2                          # skip the negative child
    assert s.maxPathSum(build_tree([-2, -1])) == -1                        # all negative: best single node
    assert s.maxPathSum(build_tree([-5])) == -5
    print("all tests passed")
