"""
Serialize And Deserialize Binary Tree | NeetCode 150 | Trees | Hard | LeetCode #297
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: write the tree in preorder, putting an "N" marker for every missing child.
With the markers, preorder alone is enough to rebuild the exact shape: read the
tokens back in the same order, and each "N" tells the reader that a branch ends.
Time O(n) for both directions, space O(n) for the string.
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """Encodes a tree to a single string."""
        tokens: List[str] = []

        def write(node: Optional[TreeNode]) -> None:
            # Step 1: preorder walk; an empty spot is written as N
            if node is None:
                tokens.append("N")
                return
            tokens.append(str(node.val))
            write(node.left)
            write(node.right)

        write(root)
        # Step 2: join the tokens with commas (values can be negative or multi-digit)
        return ",".join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Decodes your encoded data to tree."""
        # Step 3: split back into tokens and read them in the same preorder
        tokens = data.split(",")
        pos = 0

        def read() -> Optional[TreeNode]:
            nonlocal pos
            token = tokens[pos]
            pos += 1
            # Step 4: N ends this branch; otherwise make the node, then its left and right subtrees
            if token == "N":
                return None
            node = TreeNode(int(token))
            node.left = read()
            node.right = read()
            return node

        return read()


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
    codec = Codec()
    assert codec.serialize(build_tree([7, -3, 2, None, None, 11])) == "7,-3,N,N,2,11,N,N,N"
    for values in (
        [7, -3, 2, None, None, 11],
        [1, None, 2, None, 3],          # right chain
        [40, 20, 60, 10, 30, 50, 70],   # full tree, multi-digit values
        [-1000],                        # single negative node
        [],                             # empty tree
    ):
        rebuilt = codec.deserialize(codec.serialize(build_tree(values)))
        assert tree_to_list(rebuilt) == values, values
    assert codec.serialize(None) == "N"
    assert codec.deserialize("N") is None
    assert tree_to_list(codec.deserialize("5,N,-2,N,N")) == [5, None, -2]   # read a hand-written string
    print("all tests passed")
