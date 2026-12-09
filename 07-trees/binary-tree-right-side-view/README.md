# Binary Tree Right Side View

**NeetCode 150** · Trees · Medium · LeetCode #199

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Imagine standing to the right of a binary tree and looking at it. In every row you only see the
node furthest to the right; the others are hidden behind it. List the values you see, from the top
row to the bottom row.

```python
def rightSideView(self, root: Optional[TreeNode]) -> List[int]
```

**Example:** `[6, 2, 9, None, 4, None, None, 3]` → `[6, 9, 4, 3]`. The 4 and 3 are on the left
side of the tree, but nothing stands to their right in their rows, so they are visible.

```
        6        <- see 6
       / \
      2   9      <- see 9
       \
        4        <- see 4
       /
      3          <- see 3
```

## Key idea

"One value per row" means level order traversal. Run BFS one level at a time and keep only the
**last** node popped in each level. The tempting shortcut, following `.right` pointers from the
root, is wrong: it misses rows where the right branch has ended but the left branch continues.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start BFS:** return `[]` for an empty tree, otherwise `queue = deque([root])`.
2. **One level at a time:** fix `size = len(queue)` and pop that many nodes, pushing children left
   then right.
3. **Keep the last one:** when `i == size - 1`, that node is the rightmost of its level: append it.

## Visual

The example tree. Labels give the level and whether the node is the last one popped in its level:

```mermaid
flowchart TD
    A["6, level 0, last in level: SEEN"] --> B["2, level 1, hidden by 9"]
    A --> C["9, level 1, last in level: SEEN"]
    B -->|"right"| D["4, level 2, only one: SEEN"]
    D -->|"left"| E["3, level 3, only one: SEEN"]
```

Trace:

| Level | Queue at start | Pop order | Last popped → `view` | `view` after |
|---|---|---|---|---|
| 0 | [6] | 6 | 6 | [6] |
| 1 | [2, 9] | 2, 9 | 9 | [6, 9] |
| 2 | [4] | 4 | 4 | [6, 9, 4] |
| 3 | [3] | 3 | 3 | [6, 9, 4, 3] |

## Complexity

- **Time:** O(n). Each node is visited once.
- **Space:** O(w) for the queue (widest level).

A DFS that visits right children first and records the first node seen at each new depth is also
O(n) and uses O(h) stack instead of O(w) queue.

## Common mistakes

- Only walking down `root.right`: fails on the example above (would return `[6, 9]`).
- Pushing the right child before the left and then still taking the *last* node, which gives the
  left side view instead.
- Comparing `i == len(queue) - 1` inside the loop: the queue length changes as children are pushed,
  so save `size` before the loop.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [binary-tree-right-side-view](https://leetcode.com/problems/binary-tree-right-side-view/)
