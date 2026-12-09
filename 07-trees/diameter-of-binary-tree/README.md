# Diameter of Binary Tree

**NeetCode 150** · Trees · Easy · LeetCode #543

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a binary tree, find the longest path between any two nodes, measured in **edges**. The path
can start and end anywhere; it does not have to pass through the root.

```python
def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int
```

**Example:** `[10, 4, 12, 2, 6, None, None, None, None, 5]` → `4`, the path 5 – 6 – 4 – 10 – 12.

```
          10
         /  \
        4    12
       / \
      2   6
         /
        5
```

## Key idea

Any path goes up to one highest node and then down again. If it bends at `node`, the longest
such path has `height(left) + height(right)` edges. So compute heights bottom-up (like Maximum
Depth) and, while doing it, update a global `best` with `left + right` at every node. Calling a
separate height function from every node would cost O(n²) on a chain; doing both in one pass is O(n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Track the best:** `best = 0`, updated from inside the DFS (`nonlocal`).
2. **Empty height is 0:** `height(None) = 0`.
3. **Path bending here:** after getting `left` and `right` heights, set `best = max(best, left + right)`.
4. **Report height upward:** return `1 + max(left, right)` to the parent.

The answer is `best`, not what `height(root)` returns.

## Visual

The example tree. Labels show the post-order finish number, the heights `L` and `R`, and the
path bending there:

```mermaid
flowchart TD
    A["10, 6th: L=3 R=1, path 4, best 4"] --> B["4, 4th: L=1 R=2, path 3"]
    A --> C["12, 5th: L=0 R=0, path 0"]
    B --> D["2, 1st: L=0 R=0, path 0"]
    B --> E["6, 3rd: L=1 R=0, path 1"]
    E -->|"left"| F["5, 2nd: L=0 R=0, path 0"]
```

Trace:

| Finish | Node | L | R | L + R | best after | returns height |
|---|---|---|---|---|---|---|
| 1 | 2 | 0 | 0 | 0 | 0 | 1 |
| 2 | 5 | 0 | 0 | 0 | 0 | 1 |
| 3 | 6 | 1 | 0 | 1 | 1 | 2 |
| 4 | 4 | 1 | 2 | 3 | 3 | 3 |
| 5 | 12 | 0 | 0 | 0 | 3 | 1 |
| 6 | 10 | 3 | 1 | 4 | **4** | 4 |

## Complexity

- **Time:** O(n). One post-order pass.
- **Space:** O(h) recursion stack.

The brute force (for each node, compute both subtree heights from scratch) is O(n²) on a skewed tree.

## Common mistakes

- Returning `height(root)` or `left + right` at the root only; the widest bend may be deeper
  (second test in `solution.py`).
- Mixing up nodes and edges: the answer counts edges, so a single node gives 0.
- Updating `best` with `1 + left + right` (that counts nodes on the path, not edges).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [diameter-of-binary-tree](https://leetcode.com/problems/diameter-of-binary-tree/)
