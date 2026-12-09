# Balanced Binary Tree

**NeetCode 150** · Trees · Easy · LeetCode #110

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A binary tree counts as height-balanced when, at **every** node, the heights of the left and right
subtrees differ by at most 1. Given a root, say whether the tree is balanced.

```python
def isBalanced(self, root: Optional[TreeNode]) -> bool
```

**Example:** `[3, 1, 6, None, None, 5, 8, 4]` → `False`. Every node is fine except the root, whose
left subtree has height 1 and right subtree has height 3.

```
        3
       / \
      1   6
         / \
        5   8
       /
      4
```

## Key idea

The balance check at a node needs the heights of its two subtrees, and heights are computed
bottom-up anyway. So let one post-order helper return the height **and** use `-1` as a flag that
means "something below me is already unbalanced". The obvious version calls a separate `height()`
from every node, which recomputes the same heights again and again: O(n²) on a skewed tree.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Empty subtree:** `None` is balanced with height 0.
2. **Get both heights:** recurse left and right; if either returns `-1`, return `-1` straight away.
3. **Check this node:** if `abs(left - right) > 1`, return `-1`.
4. **Report the height:** otherwise return `1 + max(left, right)`.

The tree is balanced if the call on the root does not return `-1`.

## Visual

The example tree with post-order finish number and the `(left, right)` heights at each node:

```mermaid
flowchart TD
    A["3, 6th: heights 1 and 3, diff 2, return -1"] --> B["1, 1st: 0 and 0, return 1"]
    A --> C["6, 5th: 2 and 1, ok, return 3"]
    C --> D["5, 3rd: 1 and 0, ok, return 2"]
    C --> E["8, 4th: 0 and 0, return 1"]
    D -->|"left"| F["4, 2nd: 0 and 0, return 1"]
```

Trace:

| Finish | Node | left | right | diff | returns |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 | 1 |
| 2 | 4 | 0 | 0 | 0 | 1 |
| 3 | 5 | 1 | 0 | 1 | 2 |
| 4 | 8 | 0 | 0 | 0 | 1 |
| 5 | 6 | 2 | 1 | 1 | 3 |
| 6 | 3 | 1 | 3 | **2** | **-1** → `False` |

## Complexity

- **Time:** O(n). Each node is visited once, and the `-1` flag stops early once a problem is found.
- **Space:** O(h) recursion stack.

The brute force (at each node call a fresh `height()` on both children) is O(n²) for a chain-like tree.

## Common mistakes

- Only checking the root: a tree can have equal heights at the root but be unbalanced deeper down.
- Confusing "balanced" with "complete" or "full"; only the height difference matters.
- Forgetting to propagate the `-1`, so an unbalanced subtree's `-1` gets used as a height.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [balanced-binary-tree](https://leetcode.com/problems/balanced-binary-tree/)
