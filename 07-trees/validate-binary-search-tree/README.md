# Validate Binary Search Tree

**NeetCode 150** · Trees · Medium · LeetCode #98

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Check whether a binary tree follows the search tree rule: for every node, **all** values in its
left subtree are strictly smaller than it, and **all** values in its right subtree are strictly
larger. Duplicates break the rule.

```python
def isValidBST(self, root: Optional[TreeNode]) -> bool
```

**Example:** `[8, 4, 12, 2, 9, 10, 14]` → `False`. Every parent–child pair looks right (9 > 4),
but 9 sits in the left subtree of 8, where everything must be below 8.

```
            8
          /   \
         4     12
        / \   /  \
       2   9 10   14
           ^
           9 is not less than 8
```

## Key idea

Checking only a node against its direct children misses violations like the 9 above. Instead,
pass down the **interval** a node is allowed to live in. The root may be anything; a left child
inherits the parent's lower bound and gets the parent's value as its new upper bound; a right
child is the mirror. Comparing every node with every ancestor directly would be O(n · h); the
interval sums up all ancestors in two numbers.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **DFS with an interval:** `valid(node, low, high)`, starting with `(-inf, inf)`; `None` is valid.
2. **Check the value:** it must satisfy `low < node.val < high` (strict).
3. **Tighten for children:** left gets `(low, node.val)`, right gets `(node.val, high)`; both must be valid.

## Visual

The example tree; labels show the preorder visit number and the interval each node must fit in:

```mermaid
flowchart TD
    A["8, visit 1, range -inf to inf: ok"] --> B["4, visit 2, range -inf to 8: ok"]
    A --> C["12: never checked"]
    B --> D["2, visit 3, range -inf to 4: ok"]
    B --> E["9, visit 4, range 4 to 8: FAIL"]
```

Trace:

| Visit | Node | low | high | `low < val < high`? | Interval for its left / right |
|---|---|---|---|---|---|
| 1 | 8 | -inf | inf | yes | (-inf, 8) / (8, inf) |
| 2 | 4 | -inf | 8 | yes | (-inf, 4) / (4, 8) |
| 3 | 2 | -inf | 4 | yes | leaf |
| 4 | 9 | 4 | 8 | **no** → `False` | — |

The `and` short-circuits, so the right subtree (12, 10, 14) is never visited.

## Complexity

- **Time:** O(n). Each node is checked once.
- **Space:** O(h) for the recursion stack.

Alternative: an inorder traversal of a valid BST is strictly increasing, so you can also compare
each visited value with the previous one, also O(n). The brute force (for each node, scan its whole
left and right subtrees for max / min) is O(n²) on a chain.

## Common mistakes

- Comparing only with the direct children (passes the example above, wrongly).
- Using `<=` so that duplicates are accepted.
- Using `0` or the int limits as starting bounds; node values can be any int, so use infinities.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [validate-binary-search-tree](https://leetcode.com/problems/validate-binary-search-tree/)
