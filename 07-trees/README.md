# Trees

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it

- The input is a `TreeNode` root (binary tree or binary search tree).
- The question is about a property of every node or every root-to-leaf path: depth, balance,
  matching shapes, path sums, "good" nodes.
- The answer is grouped by rows ("level by level", "what you see from the side"): that's BFS.
- The tree is a **BST** and the question involves order (k-th smallest, validate, ancestor):
  use "smaller goes left, bigger goes right" to skip half the tree.

## Core idea

A tree is recursive: every node is the root of a smaller tree. So most answers come from one
function that handles `None`, asks its two children for their answers, and combines them. Decide
which way information flows: **top-down** (pass something into the children, like the max on the
path or a valid range) or **bottom-up** (children return something, like a height, and the parent
combines). Many medium/hard problems do both at once: the function *returns* one value to the parent
(e.g. a height) and *updates a global* best answer on the side (e.g. a diameter). When the question
is about rows, switch to BFS with a queue and process `len(queue)` nodes per round.

## How it runs

How to pick and run the traversal:

```mermaid
flowchart TD
    A["Read the question"] --> B{"Answer grouped by level?"}
    B -->|"yes"| C["BFS: queue, pop len of queue nodes per round"]
    B -->|"no"| D{"BST and order matters?"}
    D -->|"yes"| E["Walk left or right, or use inorder for sorted order"]
    D -->|"no"| F["DFS: handle None first"]
    F --> G{"Need info from ancestors?"}
    G -->|"yes"| H["Pass it down as a parameter"]
    G -->|"no"| I["Return it up from the children"]
    H --> J["Combine at each node, maybe update a global best"]
    I --> J
```

## Code template

```python
from collections import deque


# DFS, bottom-up with a global best (Diameter, Max Path Sum, Balanced)
def solve(root):
    best = 0

    def dfs(node):
        nonlocal best
        # Step 1: base case for the empty tree
        if node is None:
            return 0
        # Step 2: get the answers of both children
        left = dfs(node.left)
        right = dfs(node.right)
        # Step 3: combine at this node and update the global answer
        best = max(best, left + right)
        # Step 4: return what the parent needs (often just one side)
        return 1 + max(left, right)

    dfs(root)
    return best


# BFS, one level per round (Level Order, Right Side View)
def levels(root):
    if root is None:
        return []
    out, queue = [], deque([root])
    while queue:
        row = []
        for _ in range(len(queue)):      # exactly one level
            node = queue.popleft()
            row.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        out.append(row)
    return out
```

## Example walkthrough

[Diameter of Binary Tree](diameter-of-binary-tree/README.md) is the DFS template almost verbatim.
For the tree below, `dfs` returns each subtree's height, and at each node `left + right` is the
longest path that bends there:

```
          10            dfs(2) = 1, dfs(5) = 1, dfs(6) = 2 (bend 1)
         /  \           dfs(4): left 1, right 2, bend 3, returns 3
        4    12         dfs(12) = 1
       / \              dfs(10): left 3, right 1, bend 4, returns 4
      2   6
         /              best = 4 (path 5 - 6 - 4 - 10 - 12)
        5
```

The function returns heights to the parent, but the answer lives in `best`. The same split
appears in Balanced Binary Tree (return height or -1) and Binary Tree Maximum Path Sum (return
one-sided gain, update best with both sides).

## Common mistakes

- Forgetting the `None` base case, or returning the wrong value for it (0 vs 1, `True` vs `False`).
- Returning the combined answer (both sides) to the parent when the parent can only extend one side.
- Checking a BST only against direct children instead of the full allowed range.
- Using `list.pop(0)` for BFS (O(n) per pop) instead of `collections.deque`.
- Very deep trees can hit Python's recursion limit (about 1000); an explicit stack avoids that.

## Watch it

- VisuAlgo, binary search trees (insert, search, inorder traversal): <https://visualgo.net/en/bst>

## Problems in this category

| Problem | Difficulty | Key trick |
|---|---|---|
| [Invert Binary Tree](invert-binary-tree/README.md) | Easy | Swap the two children at every node, recurse |
| [Maximum Depth of Binary Tree](maximum-depth-of-binary-tree/README.md) | Easy | `1 + max(depth(left), depth(right))`, `None` is 0 |
| [Diameter of Binary Tree](diameter-of-binary-tree/README.md) | Easy | Return height, update global best with `left + right` |
| [Balanced Binary Tree](balanced-binary-tree/README.md) | Easy | Return height, or -1 as an "already unbalanced" flag |
| [Same Tree](same-tree/README.md) | Easy | Both `None` → True; one `None` or values differ → False |
| [Subtree of Another Tree](subtree-of-another-tree/README.md) | Easy | Run Same Tree from every node of the big tree |
| [Lowest Common Ancestor of a Binary Search Tree](lowest-common-ancestor-of-a-binary-search-tree/README.md) | Medium | Walk down until p and q go different ways |
| [Binary Tree Level Order Traversal](binary-tree-level-order-traversal/README.md) | Medium | BFS, pop `len(queue)` nodes per level |
| [Binary Tree Right Side View](binary-tree-right-side-view/README.md) | Medium | BFS, keep the last node of each level |
| [Count Good Nodes In Binary Tree](count-good-nodes-in-binary-tree/README.md) | Medium | Pass the path maximum down; good if `val >= max` |
| [Validate Binary Search Tree](validate-binary-search-tree/README.md) | Medium | Pass an open interval `(low, high)` down |
| [Kth Smallest Element In a Bst](kth-smallest-element-in-a-bst/README.md) | Medium | Iterative inorder is sorted; stop at the k-th pop |
| [Construct Binary Tree From Preorder And Inorder Traversal](construct-binary-tree-from-preorder-and-inorder-traversal/README.md) | Medium | Preorder gives the root, inorder index map splits left/right |
| [Binary Tree Maximum Path Sum](binary-tree-maximum-path-sum/README.md) | Hard | Clamp negative gains to 0; bend = val + L + R, return val + max(L, R) |
| [Serialize And Deserialize Binary Tree](serialize-and-deserialize-binary-tree/README.md) | Hard | Preorder with `N` markers, read back in the same order |
