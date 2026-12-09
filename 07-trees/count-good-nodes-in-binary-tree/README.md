# Count Good Nodes In Binary Tree

**NeetCode 150** · Trees · Medium · LeetCode #1448

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Call a node "good" if, walking from the root down to it, you never pass a value strictly larger
than the node's own value. The root is always good. Count the good nodes in the tree.

```python
def goodNodes(self, root: TreeNode) -> int
```

**Example:** `[5, 3, 7, 6, 8, None, 2]` → `4`. The good nodes are 5, 6, 8 and 7. The 3 is beaten
by the 5 above it, and the 2 is beaten by the 7 above it.

```
          5*           * = good
        /   \
       3     7*
      / \     \
     6*  8*    2
```

## Key idea

Whether a node is good only depends on **one number**: the largest value on the path above it.
So do a DFS that passes that maximum down to the children (it's state that flows top-down). For
each node, comparing against a running max is O(1); re-walking the path from the root for every
node would be O(n · h).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **DFS with the path max:** `dfs(node, max_so_far)`; an empty node contributes 0. Start with the root's own value.
2. **Is this node good?** good if `node.val >= max_so_far` (ties count).
3. **Update the max for the children:** `max_so_far = max(max_so_far, node.val)`.
4. **Add up:** return `good + dfs(left, max_so_far) + dfs(right, max_so_far)`.

## Visual

The example tree; each label shows the preorder visit number, the max passed in, and the verdict:

```mermaid
flowchart TD
    A["5, visit 1, max in 5: good"] --> B["3, visit 2, max in 5: not good"]
    A --> C["7, visit 5, max in 5: good"]
    B --> D["6, visit 3, max in 5: good"]
    B --> E["8, visit 4, max in 5: good"]
    C -->|"right"| F["2, visit 6, max in 7: not good"]
```

Trace:

| Visit | Node | `max_so_far` passed in | Good? | Max passed to children | Count so far |
|---|---|---|---|---|---|
| 1 | 5 | 5 | yes | 5 | 1 |
| 2 | 3 | 5 | no | 5 | 1 |
| 3 | 6 | 5 | yes | 6 | 2 |
| 4 | 8 | 5 | yes | 8 | 3 |
| 5 | 7 | 5 | yes | 7 | 4 |
| 6 | 2 | 7 | no | 7 | **4** |

Note that 8's max does not leak into 7: each call has its own `max_so_far`.

## Complexity

- **Time:** O(n). Each node is visited once.
- **Space:** O(h) for the recursion stack.

The brute force (for each node, walk its whole root path again) is O(n · h), O(n²) for a chain.

## Common mistakes

- Using `>` instead of `>=`: a node equal to the path max is still good.
- Keeping the max in one shared variable, so a big value from one branch wrongly affects the other branch.
- Starting with `max_so_far = 0`, which breaks for trees with negative values; start with the root's value
  (or negative infinity).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [count-good-nodes-in-binary-tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/)
