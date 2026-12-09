# Maximum Depth of Binary Tree

**NeetCode 150** · Trees · Easy · LeetCode #104

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given the root of a binary tree, count how many nodes sit on the longest path going from the root
straight down to some leaf. An empty tree has depth 0, a single node has depth 1.

```python
def maxDepth(self, root: Optional[TreeNode]) -> int
```

**Example:** `[5, 2, 8, None, None, 6, 9, None, 7]` → `4`, because the path 5 → 8 → 6 → 7 has 4 nodes.

```
        5
       / \
      2   8
         / \
        6   9
         \
          7
```

## Key idea

A tree's depth is defined in terms of its subtrees: `depth(node) = 1 + max(depth(left), depth(right))`,
and `depth(None) = 0`. Writing exactly that as a recursive function gives the answer in one
post-order pass. Listing every root-to-leaf path and measuring each would repeat work on shared
prefixes; the recursion visits each node once.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Base case:** `None` has depth 0.
2. **Ask each subtree:** recursively get `left = maxDepth(root.left)` and `right = maxDepth(root.right)`.
3. **Add this level:** return `1 + max(left, right)`.

## Visual

The example tree. Each label shows the order the call *finishes* (post-order) and the depth it returns:

```mermaid
flowchart TD
    A["5, finishes 6th: 1 + max(1, 3) = 4"] --> B["2, finishes 1st: returns 1"]
    A --> C["8, finishes 5th: 1 + max(2, 1) = 3"]
    C --> D["6, finishes 3rd: 1 + max(0, 1) = 2"]
    C --> E["9, finishes 4th: returns 1"]
    D -->|"right"| F["7, finishes 2nd: returns 1"]
```

Trace (calls in the order they return):

| Order | Node | left depth | right depth | returns |
|---|---|---|---|---|
| 1 | 2 | 0 | 0 | 1 |
| 2 | 7 | 0 | 0 | 1 |
| 3 | 6 | 0 | 1 | 2 |
| 4 | 9 | 0 | 0 | 1 |
| 5 | 8 | 2 | 1 | 3 |
| 6 | 5 | 1 | 3 | **4** |

## Complexity

- **Time:** O(n). Each node is visited once.
- **Space:** O(h) recursion stack: O(log n) for a balanced tree, O(n) for a chain.

A BFS that counts levels is also O(n) time, O(width) space; there is no faster way since every
node might be on the deepest path.

## Common mistakes

- Returning 1 for `None` instead of 0, which makes every answer one too large.
- Counting edges instead of nodes (that's the convention in Diameter, not here).
- Using `min` by accident, or only following the left child.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [maximum-depth-of-binary-tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)
