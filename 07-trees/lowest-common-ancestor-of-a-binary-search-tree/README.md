# Lowest Common Ancestor of a Binary Search Tree

**NeetCode 150** · Trees · Medium · LeetCode #235

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a **binary search tree** and two nodes `p` and `q` that are in it. Find the deepest node
that has both of them somewhere below it (a node counts as being below itself). Return that node.

```python
def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode'
```

**Example:** in the BST below, with `p = 12` and `q = 18`, the answer is the node `15`.
With `p = 10` and `q = 12` the answer is `10` itself.

```
              20
            /    \
          10      30
         /  \    /  \
        5   15  25   35
           /  \
          12   18
```

## Key idea

The BST order tells us where `p` and `q` are without searching. If both are smaller than the
current node they are both in the left subtree, so the current node is an ancestor but not the
lowest one: move left. Same for both larger: move right. The first node where they **don't** go
the same way is where their paths split, which is the lowest common ancestor. The general binary
tree method (search both subtrees everywhere) is O(n); this one only walks one path, O(h).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start at the root:** `cur = root`.
2. **Both bigger → go right:** if `p.val > cur.val and q.val > cur.val`, `cur = cur.right`.
3. **Both smaller → go left:** if both are less than `cur.val`, `cur = cur.left`.
4. **Split → answer:** otherwise one is on each side, or one of them *is* `cur`. Return `cur`.

## Visual

The example tree; labels show the decision at each node on the walk for `p = 12`, `q = 18`:

```mermaid
flowchart TD
    A["20, visit 1: 12 and 18 both smaller, go left"] --> B["10, visit 2: both bigger, go right"]
    A --> C["30: not visited"]
    B --> D["5: not visited"]
    B --> E["15, visit 3: 12 smaller, 18 bigger, split, answer"]
    E --> F["12 = p"]
    E --> G["18 = q"]
```

Trace for `p = 12`, `q = 18`:

| Visit | cur | p vs cur | q vs cur | Move |
|---|---|---|---|---|
| 1 | 20 | smaller | smaller | go left |
| 2 | 10 | bigger | bigger | go right |
| 3 | 15 | smaller | bigger | **return 15** |

## Complexity

- **Time:** O(h), one root-to-node walk: O(log n) for a balanced BST, O(n) for a skewed one.
- **Space:** O(1) for the loop (a recursive version uses O(h) stack).

The brute force (ignore BST order, search both subtrees from every node) is O(n).

## Common mistakes

- Using `<=` / `>=` in the move conditions: when `cur` equals `p` or `q`, `cur` is the answer and
  you must stop, not move on.
- Only comparing `p` and forgetting `q` (or the other way round).
- Using the general binary tree solution: correct, but it ignores the BST property the interviewer
  is testing for.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [lowest-common-ancestor-of-a-binary-search-tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)
