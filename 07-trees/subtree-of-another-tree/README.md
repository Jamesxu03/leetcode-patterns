# Subtree of Another Tree

**NeetCode 150** · Trees · Easy · LeetCode #572

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a big tree `root` and a smaller tree `subRoot`. Decide whether some node of the big tree,
together with **everything** below it, is an exact copy of `subRoot`. A matching top part is not
enough: the copy has to go all the way down to the leaves.

```python
def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool
```

**Example:** `root = [6, 3, 8, 1, 4, None, None, None, None, 2]`, `subRoot = [4, 2]` → `True`.
But `subRoot = [3, 1, 4]` → `False`, because the 3 in the big tree also has a 2 under its 4.

```
  root:       6             subRoot:   4
             / \                      /
            3   8                    2
           / \
          1   4
             /
            2
```

## Key idea

This is Same Tree used as a building block. Walk every node of `root`; at each one, run the full
equality check against `subRoot`. Only comparing values (e.g. "is there a node with value 4?") is
not enough, because the shapes below must match too.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Empty cases:** an empty `subRoot` is always found; an empty `root` can't contain a non-empty one.
2. **Check here:** if `sameTree(root, subRoot)`, return `True`.
3. **Look further down:** otherwise return `isSubtree(root.left, subRoot) or isSubtree(root.right, subRoot)`.

## Visual

The big tree with the order `isSubtree` visits nodes (preorder) and the Same Tree result at each:

```mermaid
flowchart TD
    A["6, visit 1: same as 4-2? no"] --> B["3, visit 2: same? no"]
    A --> C["8: never visited, already found"]
    B --> D["1, visit 3: same? no, leaf"]
    B --> E["4, visit 4: same? YES, return True"]
    E -->|"left"| F["2: checked inside sameTree"]
```

Trace for `subRoot = [4, 2]`:

| Visit | Node | `sameTree(node, subRoot)` | Why |
|---|---|---|---|
| 1 | 6 | no | 6 ≠ 4 |
| 2 | 3 | no | 3 ≠ 4 |
| 3 | 1 | no | 1 ≠ 4; both children `None`, so nothing below to try |
| 4 | 4 | **yes** | 4 = 4, left 2 = 2, all remaining children `None` |

## Complexity

- **Time:** O(n · m) worst case: up to n starting nodes, each Same Tree check up to m nodes.
  In practice most checks fail at the first value.
- **Space:** O(h) recursion stack (height of `root` plus height of `subRoot`).

A faster O(n + m) method serialises both trees with null markers and does a substring search
(e.g. KMP), but the simple version is what interviews expect for an Easy.

## Common mistakes

- Returning `False` as soon as a node's value matches but the shapes don't; there may be another
  matching node further down (test `[1, 1]` vs `[1]`).
- Calling Same Tree on `root.left` with `subRoot` instead of recursing with `isSubtree`, which only
  checks one level down.
- Serialising without null markers or without separators, so `[12]` looks like it contains `[2]`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [subtree-of-another-tree](https://leetcode.com/problems/subtree-of-another-tree/)
