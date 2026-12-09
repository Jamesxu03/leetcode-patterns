# Binary Tree Maximum Path Sum

**NeetCode 150** · Trees · Hard · LeetCode #124

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

A path is a chain of nodes connected by edges where no node is used twice; it can start and end
anywhere and doesn't have to touch the root, but it must contain at least one node. Node values can
be negative. Return the largest possible sum of values along such a path.

```python
def maxPathSum(self, root: Optional[TreeNode]) -> int
```

**Example:** `[-3, 9, 4, None, None, -2, 6]` → `16`, from the path 9 → -3 → 4 → 6. Adding the -2
would only make it worse.

```
         -3
        /  \
       9    4
           / \
         -2   6
```

## Key idea

Every path has one highest node where it bends: it comes up from the left side and goes down the
right side (either side may be empty). So at each node, the best path bending there is
`node + best downward chain on the left + best downward chain on the right`, where a negative chain
is replaced by 0 (just don't take it). The DFS **returns** only a one-sided chain, because a parent
can't use a path that already bends below it. This is the Diameter pattern with sums instead of
heights. Trying every pair of endpoints would be O(n²) or worse.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Best so far:** `best = root.val` (a path needs at least one node, so 0 is not a safe start).
2. **Empty adds nothing:** `gain(None) = 0`.
3. **Drop negative branches:** `left = max(gain(node.left), 0)`, same for `right`.
4. **Path bending here:** `best = max(best, node.val + left + right)`.
5. **Return one side:** `node.val + max(left, right)`, the best chain a parent can extend.

## Visual

The example tree with post-order finish number, the clamped gains, and the bent path at each node:

```mermaid
flowchart TD
    A["-3, 5th: L 9, R 10, bend 16, best 16"] --> B["9, 1st: L 0, R 0, bend 9, returns 9"]
    A --> C["4, 4th: L 0, R 6, bend 10, returns 10"]
    C --> D["-2, 2nd: bend -2, returns -2, parent clamps to 0"]
    C --> E["6, 3rd: bend 6, returns 6"]
```

Trace:

| Finish | Node | left (clamped) | right (clamped) | bend = val + L + R | best after | returns val + max(L, R) |
|---|---|---|---|---|---|---|
| 1 | 9 | 0 | 0 | 9 | 9 | 9 |
| 2 | -2 | 0 | 0 | -2 | 9 | -2 |
| 3 | 6 | 0 | 0 | 6 | 9 | 6 |
| 4 | 4 | max(-2, 0) = 0 | 6 | 10 | 10 | 10 |
| 5 | -3 | 9 | 10 | **16** | **16** | 7 |

## Complexity

- **Time:** O(n). One post-order pass.
- **Space:** O(h) for the recursion stack.

Brute force: treat every node as a bend point and recompute its best downward chains from scratch,
O(n²) on a chain-shaped tree.

## Common mistakes

- Returning `node.val + left + right` to the parent; a path can't fork, so only one side goes up.
- Starting `best` at 0: an all-negative tree must return its largest (least negative) value.
- Forgetting to clamp at 0, so a negative branch drags the sum down.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [binary-tree-maximum-path-sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/)
