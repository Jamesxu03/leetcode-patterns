# Invert Binary Tree

**NeetCode 150** · Trees · Easy · LeetCode #226

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given the root of a binary tree, turn it into its mirror image: what was on the left of every node
should end up on the right, and the other way round. Return the root of the mirrored tree.

```python
def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]
```

**Example:** the tree `[7, 3, 9, 1, 5]` becomes `[7, 9, 3, None, None, 5, 1]`.

```
before:        7            after:        7
             /   \                      /   \
            3     9                    9     3
           / \                              / \
          1   5                            5   1
```

## Key idea

Mirroring the whole tree is the same as swapping the two children of **every** node. Each node
only needs to do one local swap and then trust recursion to mirror the subtrees. There is no
"slower obvious approach" here; the trap is trying to rebuild a new tree by hand, level by level,
which is more code for the same O(n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Base case:** an empty tree (`None`) is already mirrored, so return `None`.
2. **Swap the children:** `root.left, root.right = root.right, root.left`.
3. **Mirror both subtrees:** call `invertTree` on the new left and the new right child.
4. **Return the root:** the root node itself doesn't change, only what hangs under it.

## Visual

The example tree, already swapped, with the order the recursion visits each node:

```mermaid
flowchart TD
    A["7, visit 1: swap 3 and 9"] -->|"new left"| B["9, visit 2: no children"]
    A -->|"new right"| C["3, visit 3: swap 1 and 5"]
    C -->|"new left"| D["5, visit 4: leaf"]
    C -->|"new right"| E["1, visit 5: leaf"]
```

Trace for `[7, 3, 9, 1, 5]`:

| Visit | Node | Children before swap (L, R) | Children after swap (L, R) |
|---|---|---|---|
| 1 | 7 | 3, 9 | 9, 3 |
| 2 | 9 | None, None | None, None |
| 3 | 3 | 1, 5 | 5, 1 |
| 4 | 5 | None, None | None, None |
| 5 | 1 | None, None | None, None |

## Complexity

- **Time:** O(n). Every node is visited once and does one swap.
- **Space:** O(h) for the recursion stack, where h is the height: O(log n) if balanced, O(n) for a chain.

A BFS with a queue (swap children of each node as you pop it) is also O(n) time and O(n) space;
there is no faster method since every node has to be touched.

## Common mistakes

- Swapping with two separate assignments (`root.left = root.right; root.right = root.left`), which
  loses the original left child. Use tuple assignment or a temp variable.
- Forgetting to `return root` at the end, so the caller gets `None`.
- Recursing *before* the swap and then also after it, which swaps subtrees twice and undoes the work.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [invert-binary-tree](https://leetcode.com/problems/invert-binary-tree/)
